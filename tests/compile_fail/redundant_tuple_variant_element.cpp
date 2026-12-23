#include <ptn/patternia.hpp>

#include <variant>

struct Idle {};
struct Running {};
struct Start {};
struct Stop {};

// The first case matches every event of an Idle state; the states it
// leaves open are none that the second case could match (#230).
// EXPECT_ERROR: [Patternia.on]: redundant case
int main() {
  using namespace ptn::unqualified;
  std::variant<Idle, Running> s;
  std::variant<Start, Stop>   e;
  return ptn::match(s, e)
         | on(ptn::tup(ptn::is<Idle>, _) >> 1,
              ptn::tup(ptn::is<Idle>, ptn::is<Start>) >> 2,
              _ >> 3);
}
