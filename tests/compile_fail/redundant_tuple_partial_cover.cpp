#include <ptn/patternia.hpp>

// The second case is covered although (false, _) is still open
// (#230). The int element counts as one value, which `_` covers.
// EXPECT_ERROR: [Patternia.on]: redundant case
int main() {
  using namespace ptn::unqualified;
  bool a = false;
  int  n = 0;
  return ptn::match(a, n)
         | on(ptn::tup(ptn::eq<true>, _) >> 1,
              ptn::tup(ptn::eq<true>, 0) >> 2,
              _ >> 3);
}
