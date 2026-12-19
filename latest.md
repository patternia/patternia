# Patternia Benchmark Report

- Source: `bench_results/ptn_bench.json`
- Scenarios: `8`
- Patternia fastest: `2/8`
- Average Patternia gap vs fastest: `+12.93%`
- Largest Patternia gap: `CommandParser` `+38.01%` vs `StdVisit`

## Patternia Focus

| Scenario | Patternia impl | Rank | Patternia mean (ns) | Fastest | Fastest mean (ns) | Gap vs fastest | Patternia CV % | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CommandParser | PatterniaPipe | 4/4 | 1.706 | StdVisit | 1.236 | +38.01% | 0.64 | slow |
| PacketMixedHeavyBind | PatterniaPipe | 2/2 | 1.602 | Switch | 1.257 | +27.50% | 0.41 | slow |
| VariantAltHotGuarded | PatterniaPipe | 2/4 | 0.624 | Sequential | 0.548 | +13.98% | 3.64 | watch |
| ProtocolRouter | PatterniaPipe | 4/4 | 1.422 | Switch | 1.272 | +11.74% | 0.89 | watch |
| VariantAltHot | PatterniaPipe | 3/4 | 0.548 | SwitchIndex | 0.516 | +6.16% | 0.52 | watch |
| VariantMixedGuarded | PatterniaPipe | 3/4 | 1.097 | SwitchIndex | 1.035 | +6.08% | 1.07 | watch |
| PacketMixed | PatterniaPipe | 1/2 | 1.185 | PatterniaPipe | 1.185 | +0.00% | 1.31 | fastest |
| VariantMixed | PatterniaPipe | 1/4 | 0.791 | PatterniaPipe | 0.791 | +0.00% | 0.75 | fastest |

---

## Per-Scenario Details
### CommandParser

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| StdVisit | 1.236 | fastest | -27.54% | 0.76 |
| IfElse | 1.419 | +14.81% | -16.81% | 0.76 |
| Switch | 1.690 | +36.77% | -0.90% | 0.47 |
| **PatterniaPipe** | 1.706 | +38.01% | - | 0.64 |

### PacketMixedHeavyBind

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| Switch | 1.257 | fastest | -21.57% | 0.29 |
| **PatterniaPipe** | 1.602 | +27.50% | - | 0.41 |

### VariantAltHotGuarded

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| Sequential | 0.548 | fastest | -12.27% | 0.59 |
| **PatterniaPipe** | 0.624 | +13.98% | - | 3.64 |
| SwitchIndex | 0.685 | +25.06% | +9.72% | 0.61 |
| StdVisit | 0.872 | +59.11% | +39.59% | 0.47 |

### ProtocolRouter

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| Switch | 1.272 | fastest | -10.50% | 2.58 |
| StdVisit | 1.299 | +2.06% | -8.66% | 1.12 |
| IfElse | 1.418 | +11.41% | -0.29% | 1.05 |
| **PatterniaPipe** | 1.422 | +11.74% | - | 0.89 |

### VariantAltHot

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.516 | fastest | -5.80% | 0.19 |
| Sequential | 0.547 | +5.94% | -0.21% | 0.62 |
| **PatterniaPipe** | 0.548 | +6.16% | - | 0.52 |
| StdVisit | 0.583 | +12.90% | +6.35% | 0.98 |

### VariantMixedGuarded

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 1.035 | fastest | -5.73% | 6.61 |
| Sequential | 1.048 | +1.32% | -4.49% | 1.64 |
| **PatterniaPipe** | 1.097 | +6.08% | - | 1.07 |
| StdVisit | 1.161 | +12.21% | +5.78% | 0.58 |

### PacketMixed

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 1.185 | fastest | - | 1.31 |
| Switch | 1.210 | +2.09% | +2.09% | 1.77 |

### VariantMixed

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 0.791 | fastest | - | 0.75 |
| SwitchIndex | 0.836 | +5.62% | +5.62% | 1.23 |
| StdVisit | 0.838 | +5.92% | +5.92% | 0.50 |
| Sequential | 0.932 | +17.78% | +17.78% | 0.46 |

