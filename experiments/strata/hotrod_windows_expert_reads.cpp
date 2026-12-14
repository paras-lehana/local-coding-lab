// Measure the Windows read pattern used for already-coalesced expert windows.
#define NOMINMAX
#include <windows.h>

#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <string_view>

namespace {

constexpr size_t window_count = 48;
constexpr DWORD window_size = 512 * 1024;
constexpr uint64_t sector = 4096;
using Clock = std::chrono::steady_clock;
using Milliseconds = std::chrono::duration<double, std::milli>;

struct FileHandle {
    HANDLE handle;
    ~FileHandle() {
        if (handle && handle != INVALID_HANDLE_VALUE) CloseHandle(handle);
    }
    explicit operator bool() const { return handle && handle != INVALID_HANDLE_VALUE; }
    FileHandle(const FileHandle&) = delete;
    FileHandle& operator=(const FileHandle&) = delete;
    explicit FileHandle(HANDLE handle) : handle(handle) {}
};

struct View {
    const void* address;
    ~View() { if (address) UnmapViewOfFile(address); }
};

struct ReadBuffer {
    char* bytes = static_cast<char*>(
        VirtualAlloc(nullptr, window_count * window_size, MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE));
    ~ReadBuffer() { if (bytes) VirtualFree(bytes, 0, MEM_RELEASE); }
};

struct OverlappedSlots {
    std::array<OVERLAPPED, window_count> requests{};
    ~OverlappedSlots() {
        for (auto& request : requests) {
            if (request.hEvent) CloseHandle(request.hEvent);
        }
    }
};

std::array<uint64_t, window_count> offsets(const wchar_t* path) {
    std::ifstream file{std::filesystem::path(path)};
    std::array<uint64_t, window_count> result{};
    for (auto& value : result) {
        if (!(file >> value) || value == 0 || value % sector != 0) {
            throw std::runtime_error("Expected 48 nonzero, aligned offsets");
        }
    }
    std::string extra;
    if (file >> extra || !std::is_sorted(result.begin(), result.end()) ||
        std::adjacent_find(result.begin(), result.end(), [](uint64_t a, uint64_t b) {
            return b - a < window_size;
        }) != result.end()) {
        throw std::runtime_error("Expected exact, sorted, disjoint windows");
    }
    return result;
}

double read_direct(HANDLE disk, const std::array<uint64_t, window_count>& windows, size_t depth, char* bytes) {
    OverlappedSlots slots;
    for (auto& request : slots.requests) {
        request.hEvent = CreateEventW(nullptr, TRUE, FALSE, nullptr);
        if (!request.hEvent) throw std::runtime_error("Direct I/O event creation failed");
    }
    const auto start_time = Clock::now();
    for (size_t start = 0; start < windows.size(); start += depth) {
        const size_t end = std::min(start + depth, windows.size());
        size_t queued = start;
        for (; queued < end; ++queued) {
            auto& request = slots.requests[queued];
            request.Offset = static_cast<DWORD>(windows[queued]);
            request.OffsetHigh = static_cast<DWORD>(windows[queued] >> 32);
            if (!ReadFile(disk, bytes + queued * window_size, window_size, nullptr, &request) &&
                GetLastError() != ERROR_IO_PENDING) {
                break;
            }
        }
        bool good = queued == end;
        for (size_t n = start; n < queued; ++n) {
            DWORD count = 0;
            if (!GetOverlappedResult(disk, &slots.requests[n], &count, TRUE) || count != window_size) {
                good = false;
            }
        }
        if (!good) throw std::runtime_error("A direct expert-window read failed");
    }
    return Milliseconds(Clock::now() - start_time).count();
}

uint64_t fingerprint(const char* bytes) {
    uint64_t value = 14695981039346656037ull;
    for (size_t i = 0; i < window_count * window_size; ++i) {
        value = (value ^ static_cast<uint8_t>(bytes[i])) * 1099511628211ull;
    }
    return value;
}

}  // namespace

int wmain(int argc, wchar_t** argv) {
    if (argc != 5) {
        std::cerr << "usage: hotrod_windows_expert_reads SHARD WINDOWS reference|1|48 MAP_FILE|none\n";
        return 2;
    }
    try {
        const std::wstring_view depth_arg(argv[3]), map_arg(argv[4]);
        const bool reference = depth_arg == L"reference";
        const bool mapped = map_arg != L"none";
        if ((!reference && depth_arg != L"1" && depth_arg != L"48") || (reference && mapped)) {
            throw std::runtime_error("Invalid depth or mapped reference");
        }
        const auto windows = offsets(argv[2]);
        const auto size = std::filesystem::file_size(argv[1]);
        if (windows.back() > size || size - windows.back() < window_size) {
            throw std::runtime_error("Expert windows exceed the shard");
        }
        ReadBuffer buffer;
        if (!buffer.bytes) throw std::runtime_error("Aligned read allocation failed");
        const FileHandle mapped_file(mapped ? CreateFileW(argv[4], GENERIC_READ, FILE_SHARE_READ, nullptr,
                                                          OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, nullptr) : nullptr);
        if (mapped && !mapped_file) throw std::runtime_error("Mapped shard open failed");
        const FileHandle mapping(mapped ? CreateFileMappingW(mapped_file.handle, nullptr, PAGE_READONLY,
                                                              0, 0, nullptr) : nullptr);
        if (mapped && !mapping) throw std::runtime_error("Mapped section creation failed");
        const View view{mapped ? MapViewOfFile(mapping.handle, FILE_MAP_READ, 0, 0, sector) : nullptr};
        if (mapped && !view.address) throw std::runtime_error("Mapped view creation failed");
        const auto open_start = Clock::now();
        double open_ms, read_ms;
        if (reference) {
            std::ifstream file{std::filesystem::path(argv[1]), std::ios::binary};
            const auto start = Clock::now();
            open_ms = Milliseconds(start - open_start).count();
            for (size_t i = 0; i < windows.size(); ++i) {
                file.seekg(static_cast<std::streamoff>(windows[i]));
                if (!file.read(buffer.bytes + i * window_size, window_size)) {
                    throw std::runtime_error("Independent buffered reference failed");
                }
            }
            read_ms = Milliseconds(Clock::now() - start).count();
        } else {
            const FileHandle disk(CreateFileW(argv[1], GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING,
                                              FILE_FLAG_NO_BUFFERING | FILE_FLAG_OVERLAPPED, nullptr));
            if (!disk) throw std::runtime_error("Unbuffered shard open failed");
            open_ms = Milliseconds(Clock::now() - open_start).count();
            read_ms = read_direct(disk.handle, windows, depth_arg == L"1" ? 1 : window_count, buffer.bytes);
        }
        std::cout << "windows=" << windows.size() << " bytes=" << windows.size() * window_size
                  << " mapped=" << mapped << " open_ms=" << open_ms << " read_ms=" << read_ms
                  << " fingerprint=" << std::hex << fingerprint(buffer.bytes) << std::endl;
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
