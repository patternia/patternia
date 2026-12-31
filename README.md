<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
            srcset="docs/assets/patternia-dark.svg">
    <source media="(prefers-color-scheme: light)"
            srcset="docs/assets/patternia-light.svg">
    <img alt="Patternia"
         src="docs/assets/patternia-light.svg"
         width="220">
  </picture>
</div>

<br>

<div align="center">

[![C++17+](https://img.shields.io/badge/C%2B%2B-17%2B-blue.svg?style=flat-square&logo=c%2B%2B&logoColor=white)](https://isocpp.org/)
[![Build](https://github.com/patternia/patternia/actions/workflows/ci.yml/badge.svg?branch=main&style=flat-square)](https://github.com/patternia/patternia/actions)
[![License](https://img.shields.io/github/license/patternia/patternia?style=flat-square)](LICENSE)
[![Version](https://img.shields.io/github/v/release/patternia/patternia?style=flat-square&color=orange)](https://github.com/patternia/patternia/releases)
[![Coverage](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/patternia/patternia/coverage-data/badge.json&style=flat-square)](https://github.com/patternia/patternia/blob/coverage-data/README.md)
[![Docs](https://img.shields.io/badge/docs-online-blue?style=flat-square)](https://patternia.cc)

</div>

<br>

**Patternia** is a zero-overhead, header-only pattern matching library for C++17 and later — compile-time exhaustiveness, nested destructuring, move-aware ownership, and `switch`-grade codegen with no RTTI, no virtual dispatch, and no heap allocations.

```cpp
#include <ptn/patternia.hpp>
#include <optional>
#include <string>
#include <variant>

struct Request { int status; std::optional<std::string> body; };
struct Retry   { int attempt; };
struct Closed  {};
using Event = std::variant<Request, Retry, Closed>;

constexpr auto req = ptn::has<&Request::status, &Request::body>;

std::string handle(const Event &e) {
  using namespace ptn::unqualified;

  return ptn::match<std::string>(e) | on(
    ptn::is<Request>(req(200, ptn::some($)))           >> [](const std::string &b) { return "ok: " + b; },
    ptn::is<Request>(req(200, ptn::none))              >> "ok (empty)",
    ptn::is<Request>(req(ptn::range<500, 600>, _))     >> "server error",
    ptn::is<Request>                                   >> "client error",
    ptn::is<Retry>(ptn::has<&Retry::attempt>($[_ < 3]))
                                                       >> [](int n) { return "retry #" + std::to_string(n + 1); },
    ptn::is<Retry>                                     >> "give up",
    ptn::is<Closed>                                    >> "closed"
  );   // exhaustive at compile time — add an Event alternative and this refuses to compile
}
```

Match `std::variant`, `std::optional`, pointers, structs, tuples, enums, and integer intervals in one expression — lowered at compile time to a `switch` on `index()` or a dense jump/lookup table.

---

## The compiler finds the case you forgot

A state machine over two enums, one row per transition:

<!-- snippet: error "non-exhaustive match" -->
```cpp
enum class State : std::uint8_t { Idle, Running, Paused };
enum class Event : std::uint8_t { Start, Pause, Stop };

State next(State s, Event e) {
  return ptn::match(s, e) | on(
    ptn::tup(_,                       ptn::eq<Event::Stop>)  >> State::Idle,
    ptn::tup(ptn::eq<State::Idle>,    ptn::eq<Event::Start>) >> State::Running,
    ptn::tup(ptn::eq<State::Running>, ptn::eq<Event::Pause>) >> State::Paused,
    ptn::tup(ptn::eq<State::Paused>,  ptn::eq<Event::Start>) >> State::Running
  );
}
```

This does not compile, and the error names the three pairs without a row (namespaces shortened):

```text
error: [Patternia.on]: non-exhaustive match.
missing_case<
  tup<value<State::Idle>,    value<Event::Pause>>,
  tup<value<State::Running>, value<Event::Start>>,
  tup<value<State::Paused>,  value<Event::Pause>>>
```

Handle them, or end the list with `ptn::tup($, _) >> _` to stay in the current state. A row that can never match is an error too. The same checks work for `std::variant`, `std::optional`, `bool` and integer ranges.

For a larger program, see the [Brainfuck compiler](examples/brainfuck/), written with Patternia throughout.

---

## Highlights

- **Compile-time exhaustiveness & redundancy**: catches missing and unreachable cases across `std::variant`, `bool`, one-byte `enum class`, `std::optional`/pointers, tuples, nested patterns, and checked domains (`on<E>`, `on<ptn::within<L, H>>`).
- **Composable patterns**: `ptn::eq<V>` / `ptn::eq<>(v)` (C++20 strings & floats included), `ptn::range<L, H>`, `ptn::is<T>` / `ptn::alt<I>`, `ptn::some` / `ptn::none`, `ptn::has<&T::m...>(p...)`, `ptn::tup(p...)`, `ptn::match(a, b, ...)`, and combinators (`||`, `&&`, `!`).
- **Move-aware ownership**: lvalues are borrowed (`const &`); rvalues (`ptn::match(std::move(x))`) are owned so rejected guards leave them intact and only the winning handler consumes move-only types like `std::unique_ptr`.
- **Ergonomic & strict-C++ friendly**: `ptn::match<R>`, `ptn::to<T>`, `case | f`, narrowed non-binding handlers, expression handlers (`$ >> _ * 2`), and `ptn::bnd` (`PTN_NO_DOLLAR`) for `-pedantic-errors` builds.
- **`switch`-grade performance**: no RTTI, no virtual dispatch, no heap allocation, verified by automated codegen probes (`scripts/check_codegen.py`) in CI.

## Performance

Patternia compiles a match to the dispatch you would write by hand:
dense literals and `std::variant` alternatives become jump tables, and
CI checks the generated code for these shapes.

Time of Patternia relative to other ways to write the same match, in the
CI benchmark (GCC, `-O3`, median of 12 runs on GitHub-hosted
`ubuntu-24.04`). Below 1 means Patternia is faster. "Hand-written" is the
fastest of the `switch` and `if` versions:

| Scenario | vs. hand-written | vs. `std::visit` |
|---|---:|---:|
| 32-alternative variant | 1.00 | 0.34 |
| Variant, mixed handlers | 0.94 | 0.99 |
| Variant with guards | 1.09 | 1.00 |
| Protocol router (variant with guards) | 1.13 | 1.19 |
| Command parser | 1.09 | 1.33 |
| Packet classification (struct members) | 1.23 | — |

Matches that test many guards in sequence can still be slower. The
[v1.0.0 performance note](https://patternia.cc/performance/v1.0.0/) lists
the known gaps.

See the live [CI benchmark report](https://github.com/patternia/patternia/blob/bench-charts/latest.md),
the [Performance Notes](https://patternia.cc/performance/) and the
[Performance Tuning Guide](https://patternia.cc/guide/performance-tuning/).

## Quick Install

### Single Header

```bash
curl -LO https://raw.githubusercontent.com/patternia/patternia/v1.0.0/single_include/ptn/patternia.hpp
```

### CMake `FetchContent`

```cmake
include(FetchContent)
FetchContent_Declare(patternia
  GIT_REPOSITORY https://github.com/patternia/patternia.git
  GIT_TAG v1.0.0
)
FetchContent_MakeAvailable(patternia)

target_link_libraries(your_target PRIVATE patternia::patternia)
```

### vcpkg

```bash
vcpkg install patternia
```

See the [Installation Guide](https://patternia.cc/guide/installation/) for CPM.cmake, `find_package()`, Git submodules, and CMake build options (`PTN_BUILD_TESTS`, `PTN_BUILD_EXAMPLES`, `PTN_TEST_SINGLE_HEADER`).

## Requirements

C++17 or later (C++20 for string/float `ptn::eq<V>`). Minimum compilers: GCC 11, Clang 12, AppleClang 14, MSVC 19.30 (VS 2022), `clang-cl` 18. Tested continuously in CI across Linux GCC 11/13/14 & Clang 14/16/18 (C++17–26), macOS Apple Clang (C++17–26), and Windows MSVC & `clang-cl` (C++17–23).

## Documentation & Examples

- **Guide**: [Getting Started](https://patternia.cc/guide/getting-started/) · [Patterns Cookbook](https://patternia.cc/guide/patterns-cookbook/) · [Common Mistakes](https://patternia.cc/guide/common-mistakes/) · [Performance Tuning](https://patternia.cc/guide/performance-tuning/)
- **Reference**: [API Reference](https://patternia.cc/api/) · [Design Overview](https://patternia.cc/design-overview/) · [Release Notes](https://patternia.cc/changelog/releases/) · [Roadmap](https://patternia.cc/roadmap/)
- **Examples**: [`examples/`](examples/) — including the multi-pass [Brainfuck compiler](examples/brainfuck/)
- **AI Agents**: [`AGENTS.md`](AGENTS.md) and [`ai/skills/`](ai/skills/) provide ready-to-load Patternia v1.0 skills for coding agents

## Contributing & License

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Released under the [MIT License](LICENSE).

---

<div align="center">
  <a href="https://patternia.cc">
    <img src="docs/assets/patternia-icon.svg" alt="Patternia" width="40">
  </a>
  <br>
  <sub><a href="LICENSE">MIT License</a> · <a href="https://patternia.cc">patternia.cc</a></sub>
</div>
