#include "chat.h"

#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <string>
#include <utility>

int main(int argc, char ** argv) {
    if (argc != 2) {
        return 2;
    }
    try {
        std::ifstream file(argv[1], std::ios::binary);
        if (!file) {
            throw std::runtime_error("Cannot read the pinned Inkling template");
        }
        const std::string text {std::istreambuf_iterator<char>(file), std::istreambuf_iterator<char>()};
        auto jinja = common_chat_templates_init(nullptr, text);
        common_chat_templates_inputs input;
        common_chat_msg user;
        user.role = "user";
        user.content = "Hi. Reply with exactly READY.";
        input.messages.push_back(user);

        const std::pair<const char *, const char *> settings[] = {
            {"default", nullptr}, {"none", "\"none\""}, {"minimal", "\"minimal\""},
            {"low", "\"low\""}, {"medium", "\"medium\""}, {"high", "\"high\""},
            {"xhigh", "\"xhigh\""}, {"max", "\"max\""}, {"numeric-0.55", "0.55"},
            {"numeric-1.0", "1.0"}, {"ultra", "\"ultra\""},
        };
        common_json evidence = common_json::object();
        for (const auto & setting : settings) {
            input.chat_template_kwargs.erase("reasoning_effort");
            if (setting.second) {
                input.chat_template_kwargs["reasoning_effort"] = setting.second;
            }
            try {
                common_chat_session native(jinja.get(), nullptr, input);
                evidence[setting.first] = {{"rendered", true}, {"prompt", native.prompt().str()}};
            } catch (const std::exception &) {
                evidence[setting.first] = {{"rendered", false}};
            }
        }
        std::cout << evidence.dump() << '\n';
        return 0;
    } catch (const std::exception & error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
