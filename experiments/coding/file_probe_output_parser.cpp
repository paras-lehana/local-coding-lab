#include "chat.h"

#include <algorithm>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>

static std::string read_file(const char * path) {
    std::ifstream file(path, std::ios::binary);
    if (!file) {
        throw std::runtime_error("Could not read pinned input");
    }
    return {std::istreambuf_iterator<char>(file), std::istreambuf_iterator<char>()};
}

static common_chat_templates_inputs parse_request(const common_json & request) {
    common_chat_templates_inputs inputs;
    inputs.messages = common_chat_msgs_parse_oaicompat(request.at("messages"));
    inputs.tools = common_chat_tools_parse_oaicompat(request.at("tools"));
    inputs.tool_choice = common_chat_tool_choice_parse_oaicompat(request.at("tool_choice"), inputs.tools);
    inputs.parallel_tool_calls = request.at("parallel_tool_calls").get<bool>();
    inputs.reasoning_format = COMMON_REASONING_FORMAT_AUTO;
    auto kwargs = request.at("chat_template_kwargs");
    inputs.enable_thinking = kwargs.at("enable_thinking").get<bool>();
    for (const auto & option : kwargs.items()) {
        inputs.chat_template_kwargs[option.key()] = option.value().dump();
    }
    return inputs;
}

int main(int argc, char ** argv) {
    if (argc != 4) {
        return 2;
    }
    try {
        auto tmpls = common_chat_templates_init(nullptr, read_file(argv[1]));
        auto request = common_json::parse(read_file(argv[2]));
        auto samples = common_json::parse(read_file(argv[3]));
        auto inputs = parse_request(request);
        common_json results;
        for (const auto & sample : samples.items()) {
            const auto raw = sample.value().get<std::string>();
            common_json chunk_results;
            for (const std::size_t step : {std::size_t{1}, std::size_t{7}, raw.size()}) {
                common_chat_session session(tmpls.get(), nullptr, inputs);
                common_json first_text = nullptr;
                common_json first_tool = nullptr;
                for (std::size_t offset = 0; offset < raw.size(); offset += step) {
                    const auto & part = session.feed(common_chat_input(raw.substr(offset, step)));
                    const auto end = std::min(offset + step, raw.size());
                    if (first_text.is_null() && !part.content.empty()) {
                        first_text = end;
                    }
                    if (first_tool.is_null() && !part.tool_calls.empty()) {
                        first_tool = end;
                    }
                }
                const auto & parsed = session.finish();
                common_json calls = common_json::array();
                for (const auto & call : parsed.tool_calls) {
                    calls.push_back({{"name", call.name}, {"arguments", call.arguments}});
                }
                chunk_results[std::to_string(step)] = {
                    {"content", parsed.content},
                    {"reasoning", parsed.reasoning_content},
                    {"calls", calls},
                    {"grammar_bytes", session.grammar().size()},
                    {"first_content_input_byte", first_text},
                    {"first_tool_input_byte", first_tool},
                };
            }
            results[sample.key()] = chunk_results;
        }
        std::cout << results.dump() << '\n';
        return 0;
    } catch (const std::exception & error) {
        std::cerr << error.what() << '\n';
        return 3;
    }
}
