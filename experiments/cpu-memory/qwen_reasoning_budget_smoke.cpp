// Reuse the pinned upstream sampler tests and exercise the lab's two budgets.
#include <climits>

#define main upstream_reasoning_budget_tests
#include "test-reasoning-budget.cpp"
#undef main

#include "log.h"

// The harness uses a null vocabulary and disables application logging.
int common_log_verbosity_thold = -1;
int common_log_get_verbosity_thold() {
    return common_log_verbosity_thold;
}
common_log * common_log_main() {
    return nullptr;
}
void common_log_add(common_log *, ggml_log_level, const char *, ...) {}
std::string common_token_to_piece(const llama_vocab *, llama_token, bool) {
    GGML_ABORT("This authored state-machine harness must not use a model vocabulary");
}

int main() {
    if (const int status = upstream_reasoning_budget_tests()) {
        return status;
    }

    const std::vector<llama_tokens> start = {{100}};
    const std::vector<llama_tokens> end = {{101}};
    const llama_tokens forced = {102, 101};
    std::vector<llama_token> bounded(387, 50);
    bounded[0] = 100;
    test_reasoning_budget("384-token budget", bounded, start, end, forced,
                          384, REASONING_BUDGET_IDLE, 385, 386);

    std::vector<llama_token> unlimited(1025, 50);
    unlimited[0] = 100;
    test_reasoning_budget("unrestricted budget at 1024-token output bound", unlimited,
                          start, end, forced, INT_MAX, REASONING_BUDGET_IDLE, SIZE_MAX, SIZE_MAX);
    return 0;
}
