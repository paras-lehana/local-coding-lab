#include "chat.h"

#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>

static std::string read_template(const char * path) {
    std::ifstream source(path, std::ios::binary);
    if (!source) {
        throw std::runtime_error("Pinned template could not be read");
    }
    return {std::istreambuf_iterator<char>(source), std::istreambuf_iterator<char>()};
}

int main(int argc, char ** argv) {
    if (argc != 2) {
        return 2;
    }
    try {
        auto templates = common_chat_templates_init(nullptr, read_template(argv[1]));
        common_chat_templates_inputs inputs;
        inputs.reasoning_format = COMMON_REASONING_FORMAT_AUTO;
        inputs.parallel_tool_calls = false;
        common_chat_msg user;
        user.role = "user";
        user.content = "Hi. Reply with exactly READY.";
        inputs.messages.push_back(user);

        common_json result = common_json::object();
        for (const std::string level : {"default", "low", "medium", "high", "xhigh"}) {
            auto options = inputs;
            if (level != "default") {
                options.chat_template_kwargs["reasoning_effort"] = common_json(level).dump();
            }
            common_chat_session turn(templates.get(), nullptr, options);
            result["effort_prompts"][level] = turn.prompt().str();
        }

        common_chat_session parser(templates.get(), nullptr, inputs);
        std::string sample = "<|channel|>analysis<|message|>Synthetic check.<|end|>"
                             "<|start|>assistant<|channel|>final<|message|>READY";
        for (size_t offset = 0; offset < sample.size(); offset += 3) {
            parser.feed(common_chat_input(sample.substr(offset, 3)));
        }
        auto answer = parser.finish();
        result["synthetic_final"] = answer.content;
        result["synthetic_analysis"] = answer.reasoning_content;

        auto file_input = inputs;
        file_input.messages.back().content = "Read AGENTS.md before answering.";
        file_input.tools.push_back({"read_file", "Read one synthetic test file",
            R"({"type":"object","properties":{"path":{"type":"string"}},"required":["path"]})"});
        common_chat_msg assistant;
        const std::string tool_arguments = "<|message|>{\"path\":\"AGENTS.md\"}<|call|>";
        const std::pair<std::string, std::string> call_headers[] = {
            {"template_order", " to=functions.read_file<|channel|>commentary json"},
            {"channel_first", "<|channel|>commentary to=functions.read_file <|constrain|>json"},
            {"channel_first_no_space", "<|channel|>commentary to=functions.read_file<|constrain|>json"},
        };
        for (const auto & condition : call_headers) {
            auto & disposition = result["synthetic_call_conditions"][condition.first];
            try {
                common_chat_session call(templates.get(), nullptr, file_input);
                sample = condition.second + tool_arguments;
                for (size_t offset = 0; offset < sample.size(); offset += 3) {
                    call.feed(common_chat_input(sample.substr(offset, 3)));
                }
                auto parsed = call.finish();
                disposition = {{"parsed", true}, {"tool_count", parsed.tool_calls.size()}};
                for (const auto & item : parsed.tool_calls) {
                    disposition["calls"].push_back({{"name", item.name}, {"arguments", item.arguments}});
                }
                if (assistant.tool_calls.empty() && parsed.tool_calls.size() == 1) {
                    assistant = parsed;
                }
            } catch (const std::exception &) {
                disposition = {{"parsed", false}, {"tool_count", 0}};
            }
        }
        if (assistant.tool_calls.size() == 1) {
            assistant.tool_calls.front().id = "call-harmony-read";
            file_input.messages.push_back(assistant);
            common_chat_msg source;
            source.role = "tool";
            source.tool_call_id = "call-harmony-read";
            source.content = "Frozen rule HF61 needs exactly 23 retries.\nIndentation test:\n    return True\n";
            file_input.messages.push_back(source);
            common_chat_session follow(templates.get(), nullptr, file_input);
            const std::string rendered = follow.prompt().str();
            const auto encoded = common_json(source.content).dump();
            result["synthetic_file_source_preserved"] = rendered.find(source.content) != std::string::npos ||
                rendered.find(encoded) != std::string::npos;
            result["synthetic_file_history"] = rendered;
        }
        std::cout << result.dump() << '\n';
        return 0;
    } catch (const std::exception & error) {
        std::cerr << error.what() << '\n';
        return 7;
    }
}
