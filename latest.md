# Patternia Benchmark Report

- Source: `bench_results/ptn_bench.json`
- Scenarios: `8`
- Patternia fastest: `2/8`
- Average Patternia gap vs fastest: `+13.17%`
- Largest Patternia gap: `CommandParser` `+38.80%` vs `StdVisit`

## Patternia Focus

| Scenario | Patternia impl | Rank | Patternia mean (ns) | Fastest | Fastest mean (ns) | Gap vs fastest | Patternia CV % | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CommandParser | PatterniaPipe | 4/4 | 1.713 | StdVisit | 1.234 | +38.80% | 0.67 | slow |
| PacketMixedHeavyBind | PatterniaPipe | 2/2 | 1.610 | Switch | 1.263 | +27.50% | 0.15 | slow |
| VariantAltHotGuarded | PatterniaPipe | 2/4 | 0.659 | Sequential | 0.547 | +20.55% | 4.99 | slow |
| ProtocolRouter | PatterniaPipe | 4/4 | 1.422 | StdVisit | 1.297 | +9.66% | 1.36 | watch |
| VariantAltHot | PatterniaPipe | 3/4 | 0.547 | SwitchIndex | 0.516 | +5.95% | 0.13 | watch |
| VariantMixedGuarded | PatterniaPipe | 2/4 | 1.020 | SwitchIndex | 0.991 | +2.88% | 3.23 | close |
| PacketMixed | PatterniaPipe | 1/2 | 1.189 | PatterniaPipe | 1.189 | +0.00% | 0.46 | fastest |
| VariantMixed | PatterniaPipe | 1/4 | 0.792 | PatterniaPipe | 0.792 | +0.00% | 0.58 | fastest |

---

## Per-Scenario Details
### CommandParser

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| StdVisit | 1.234 | fastest | -27.96% | 0.53 |
| IfElse | 1.460 | +18.34% | -14.74% | 2.56 |
| Switch | 1.693 | +37.19% | -1.16% | 0.39 |
| **PatterniaPipe** | 1.713 | +38.80% | - | 0.67 |

### PacketMixedHeavyBind

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| Switch | 1.263 | fastest | -21.57% | 0.77 |
| **PatterniaPipe** | 1.610 | +27.50% | - | 0.15 |

### VariantAltHotGuarded

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| Sequential | 0.547 | fastest | -17.05% | 0.16 |
| **PatterniaPipe** | 0.659 | +20.55% | - | 4.99 |
| SwitchIndex | 0.684 | +25.12% | +3.79% | 0.17 |
| StdVisit | 0.870 | +59.13% | +32.00% | 0.09 |

### ProtocolRouter

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| StdVisit | 1.297 | fastest | -8.81% | 0.79 |
| Switch | 1.305 | +0.64% | -8.22% | 3.04 |
| IfElse | 1.410 | +8.73% | -0.85% | 1.31 |
| **PatterniaPipe** | 1.422 | +9.66% | - | 1.36 |

### VariantAltHot

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.516 | fastest | -5.62% | 0.45 |
| Sequential | 0.547 | +5.94% | -0.01% | 0.41 |
| **PatterniaPipe** | 0.547 | +5.95% | - | 0.13 |
| StdVisit | 0.576 | +11.64% | +5.37% | 0.97 |

### VariantMixedGuarded

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.991 | fastest | -2.80% | 3.53 |
| **PatterniaPipe** | 1.020 | +2.88% | - | 3.23 |
| Sequential | 1.053 | +6.25% | +3.28% | 1.04 |
| StdVisit | 1.159 | +16.88% | +13.61% | 0.14 |

### PacketMixed

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 1.189 | fastest | - | 0.46 |
| Switch | 1.201 | +1.04% | +1.04% | 2.01 |

### VariantMixed

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 0.792 | fastest | - | 0.58 |
| SwitchIndex | 0.830 | +4.84% | +4.84% | 0.27 |
| StdVisit | 0.838 | +5.87% | +5.87% | 0.13 |
| Sequential | 0.929 | +17.26% | +17.26% | 0.38 |

