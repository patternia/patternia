#include <ptn/patternia.hpp>

#include <cstdint>
#include <optional>

enum class Only : std::uint8_t {
  One
};

// EXPECT_ERROR: [Patternia.on]: redundant case
int main() {
  using namespace ptn::unqualified;
  std::optional<Only> x;
  return ptn::match(x)
         | on(ptn::some(ptn::eq<Only::One>) >> 1,
              ptn::some(ptn::eq<Only::One>) >> 2,
              _ >> 3);
}
