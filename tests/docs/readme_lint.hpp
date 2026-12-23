#pragma once

// The names around lint_block() in the Brainfuck example, for the
// comparison in README.md.

#include "../../examples/brainfuck/bf_ptn.hpp"

namespace snippet {
  using namespace bf;
  using namespace bf::ptn_impl;

  inline Node prev;
  inline Node cur;

  bool guarantees_zero(const Node &node);

  inline constexpr auto is_empty =
      [](const std::unique_ptr<Block> &body) {
        return body->ops.empty();
      };
  inline constexpr auto cancels = [](int a, int b) {
    return a + b == 0;
  };
} // namespace snippet
