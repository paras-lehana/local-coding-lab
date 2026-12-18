// Offline text-only Chat Completions sizing with llama.cpp b13016.
// The input GGUF must have zero tensors. No context, sampler or server is created.
#include "chat.h"
#include "llama.h"
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
bool metadata_only(const char * path) {
    std::ifstream f(path, std::ios::binary | std::ios::ate);
    if (!f || f.tellg() < 24 || f.tellg() > 32 * 1024 * 1024) return false;
    f.seekg(0);
    char bytes[16];
    return f.read(bytes, sizeof(bytes)) && std::string(bytes, 4) == "GGUF" &&
           std::all_of(bytes + 8, bytes + 16, [](char b) { return b == 0; });
}

void quiet(enum ggml_log_level, const char *, void *) {}

common_json measure(const llama_vocab * vocab, const common_chat_templates * tmpl,
                    const common_json & caps, const common_json & body) {
    // Restrict the replay to the recorded transport. Reject hidden settings.
    for (const auto & item : body.items()) {
        const auto & key = item.key();
        if (key != "messages" && key != "tools" && key != "checks" && key != "enable_thinking" &&
            key != "parallel_tool_calls") throw std::invalid_argument("unknown input");
    }
    common_chat_templates_inputs in;
    for (const auto & msg : body.at("messages")) {
        if (msg.contains("content") && !msg.at("content").is_string() &&
            !msg.at("content").is_null()) throw std::invalid_argument("non-text");
    }
    in.messages = common_chat_msgs_parse_oaicompat(body.at("messages"));
    if (in.messages.empty() || in.messages.back().role == "assistant")
        throw std::invalid_argument("missing final user or tool turn");
    in.tools = common_chat_tools_parse_oaicompat(body.at("tools"));
    in.parallel_tool_calls = body.value("parallel_tool_calls",
        caps.at("supports_parallel_tool_calls").get<bool>());
    in.reasoning_format = COMMON_REASONING_FORMAT_AUTO;
    in.enable_thinking = body.value("enable_thinking", true);
    // Fix the date for templates that use it. Use UTC in the parent environment.
    in.now = std::chrono::system_clock::from_time_t(1797552000);
    common_chat_session session(tmpl, vocab, in);
    const auto text = session.prompt().str();
    if (text.empty() || text.size() > 4 * 1024 * 1024)
        throw std::invalid_argument("render size");
    std::vector<llama_token> ids(text.size() + 32);
    const auto n = llama_tokenize(vocab, text.data(), int32_t(text.size()),
                                  ids.data(), int32_t(ids.size()), true, true);
    if (n <= 0) throw std::runtime_error("tokenization");
    int names = 0;
    for (const auto & tool : in.tools) {
        if (!tool.name.empty() && text.find(tool.name) != std::string::npos) ++names;
    }
    common_json result = {{"tokens", n}, {"bytes", text.size()}, {"tool_names_found", names},
                          {"parallel", in.parallel_tool_calls}};
    // These checks remain outside the messages, template and token count.
    if (body.contains("checks")) {
        for (const auto & key : {"rules", "files", "schemas"}) {
            const auto expected = body.at("checks").value(key, std::vector<std::string>{});
            int seen = 0;
            for (const auto & snippet : expected) {
                if (snippet.empty()) throw std::invalid_argument("empty check");
                const auto quoted = common_json(snippet).dump();
                if (text.find(snippet) != std::string::npos ||
                    text.find(quoted.substr(1, quoted.size() - 2)) != std::string::npos) ++seen;
            }
            result[key] = seen;
        }
    }
    return result;
}
} // namespace

int main(int argc, char ** argv) {
    if (argc != 2 || !metadata_only(argv[1])) return 2;
    llama_log_set(quiet, nullptr);
    auto params = llama_model_default_params();
    params.vocab_only = true;
    params.n_gpu_layers = 0;
    try {
        std::unique_ptr<llama_model, decltype(&llama_model_free)> metadata(
            llama_model_load_from_file(argv[1], params), llama_model_free);
        if (!metadata || !llama_model_chat_template(metadata.get(), nullptr)) return 3;
        auto tmpl = common_chat_templates_init(metadata.get(), "");
        const auto caps = common_chat_templates_get_caps(tmpl.get());
        const auto * vocab = llama_model_get_vocab(metadata.get());
        std::string line;
        while (std::getline(std::cin, line)) {
            if (line.size() > 4 * 1024 * 1024) return 4;
            try {
                const auto row = measure(vocab, tmpl.get(), caps, common_json::parse(line));
                std::cout << row.dump() << std::endl;
            } catch (const std::exception &) {
                std::cout << "{\"error\":\"request-rejected\"}" << std::endl;
            }
        }
        return 0;
    } catch (const std::exception &) {
        return 5;
    }
}
