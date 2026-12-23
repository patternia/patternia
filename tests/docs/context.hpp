#pragma once

// Names the documentation's examples use without declaring them. See
// scripts/check_docs.py.

#include <algorithm>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <functional>
#include <memory>
#include <optional>
#include <string>
#include <string_view>
#include <tuple>
#include <utility>
#include <variant>

#include <ptn/patternia.hpp>

// --- Subjects and schematic names
inline int              subject = 0;
inline int              x       = 0;
inline int              n       = 0;
inline int              code    = 0;
inline int              port    = 0;
inline int              score   = 0;
inline int              id      = 0;
inline int              target  = 0;
inline int              value   = 0;
inline bool             flag    = false;
inline std::string_view s       = "";
inline int              text    = 0;

inline std::variant<int, std::string> v;
inline std::pair<int, std::string>    entry;

inline constexpr auto pattern_1  = ptn::eq<1>;
inline constexpr auto pattern_2  = ptn::eq<2>;
inline constexpr int  handler_1  = 1;
inline constexpr int  handler_2  = 2;
inline constexpr auto subpattern = ptn::eq<1>;
inline constexpr auto case_1     = ptn::eq<1> >> 1;
inline constexpr auto case_2     = ptn::eq<2> >> 2;
inline constexpr int  fallback   = 0;

int                compute();
int                get_target();
std::optional<int> find(int id);
int                parse(int n);
struct Celsius {
  int value;
};
Celsius validate(int n);
bool    is_prime(int n);

template <typename T>
void process(const T &) {
}

// --- Structures
struct Point {
  int x;
  int y;
};
inline Point          p{};
inline constexpr auto pt = ptn::has<&Point::x, &Point::y>;

struct Line {
  Point a;
  Point b;
};
inline Line line{};

struct User {
  int  age;
  bool active;
};
inline User user{};

struct Vec3 {
  double x;
  double y;
  double z;
};
inline constexpr auto inside_unit_sphere =
    [](double x, double y, double z) {
      return x * x + y * y + z * z < 1.0;
    };

// --- Alternatives
struct Circle {
  double r;
  double area() const;
};
struct Square {
  double side;
  double area() const;
};
struct Triangle {
  double area() const;
};

struct Order {
  std::string sku;
  int         qty;
  int         unit;
};
struct Refund {};
inline std::variant<Order, Refund> e;
void                               log_bulk(const std::string &sku);

struct Accepted {};
struct Ignored {};
using Outcome = std::variant<Accepted, Ignored>;
Outcome accept(const Order &order);

struct Started {};
struct Stopped {};
enum class Action : std::uint8_t {
  Start,
  Stop
};
inline Action action = Action::Start;

// --- Enumerations
enum class Light : std::uint8_t {
  Red,
  Green
};
enum class Command {
  Start,
  Stop
};
inline Command command   = Command::Start;
inline Command stop_code = Command::Stop;
void           start();
void           stop();
void           ignore();
void           handle_ok();
void           retry();
void           handle_failure();

// --- Owned subjects
struct Task {
  bool ready() const;
};
void run(std::unique_ptr<Task> task);
void defer(std::unique_ptr<Task> task);

struct Job {};
struct Rejected {
  explicit Rejected(std::unique_ptr<Job> job);
};
Rejected                    schedule(std::unique_ptr<Job> job);
inline std::unique_ptr<Job> job;

// --- C++20 constants
#if __cplusplus >= 202002L
struct Rgb {
  int  r, g, b;
  bool operator==(const Rgb &) const = default;
};
inline Rgb         color{};
inline std::string command_name;
void               quit();
void               help();
void               unknown();
#endif

// --- Policy tutorial
enum class Role {
  Guest,
  User,
  Admin
};
struct Request {
  Role role;
  int  resource_id;
  bool read_only;
};
inline constexpr auto is_public_resource = [](int id) {
  return id >= 0 && id < 1000;
};
