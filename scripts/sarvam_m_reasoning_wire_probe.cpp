#include "chat.h"

#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>

static std::string read_file(const char * path) {
    std::ifstream input(path, std::ios::binary);
    if (!input) {
        throw std::runtime_error("The exact GGUF template file is missing");
    }
    return {std::istreambuf_iterator<char>(input), std::istreambuf_iterator<char>()};
}

int main(int argc, char ** argv) {
    if (argc != 2) {
        return 2;
    }
    try {
        auto templates = common_chat_templates_init(nullptr, read_file(argv[1]));
        common_chat_templates_inputs input;
        common_chat_msg user;
        user.role = "user";
        user.content = "Hi. Reply with exactly READY.";
        input.messages.push_back(user);
        input.chat_template_kwargs["enable_thinking"] = "true";
        using Format = common_reasoning_format;
        const std::pair<std::string, Format> formats[] = {
            {"auto", COMMON_REASONING_FORMAT_AUTO},
            {"none", COMMON_REASONING_FORMAT_NONE},
            {"deepseek", COMMON_REASONING_FORMAT_DEEPSEEK},
            {"deepseek-legacy", COMMON_REASONING_FORMAT_DEEPSEEK_LEGACY},
        };
        common_json report = common_json::object();
        for (const auto & format : formats) {
            input.reasoning_format = format.second;
            common_chat_session session(templates.get(), nullptr, input);
            const std::string generation = session.generation_prompt();
            const std::string text = "Synthetic reasoning.\n</think>\nREADY";
            for (size_t i = 0; i < text.size(); i += 3) {
                session.feed(common_chat_input(text.substr(i, 3)));
            }
            const auto answer = session.finish();
            report[format.first] = {
                {"prompt", session.prompt().str()},
                {"opens_thinking", generation.find("<think>") != std::string::npos},
                {"reasoning_split", answer.reasoning_content.find("Synthetic reasoning.") != std::string::npos},
                {"visible_exact", answer.content == "READY"},
                {"visible_has_thought_closer", answer.content.find("</think>") != std::string::npos}
            };
        }
        std::cout << report.dump() << '\n';
        return 0;
    } catch (const std::exception & error) {
        std::cerr << error.what() << '\n';
        return 7;
    }
}
