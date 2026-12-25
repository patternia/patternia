# Patternia Benchmark Report

- Source: `bench_results/ptn_bench.json`
- Scenarios: `8`
- Patternia fastest: `3/8`
- Average Patternia gap vs fastest: `+15.65%`
- Largest Patternia gap: `CommandParser` `+36.81%` vs `StdVisit`

## Patternia Focus

| Scenario | Patternia impl | Rank | Patternia mean (ns) | Fastest | Fastest mean (ns) | Gap vs fastest | Patternia CV % | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CommandParser | PatterniaPipe | 4/4 | 2.630 | StdVisit | 1.923 | +36.81% | 0.15 | slow |
| ProtocolRouter | PatterniaPipe | 4/4 | 2.001 | StdVisit | 1.475 | +35.61% | 0.63 | slow |
| PacketMixedHeavyBind | PatterniaPipe | 2/2 | 1.869 | Switch | 1.438 | +29.96% | 0.27 | slow |
| VariantAltHot | PatterniaPipe | 3/4 | 0.624 | SwitchIndex | 0.556 | +12.30% | 0.32 | watch |
| VariantAltHotGuarded | PatterniaPipe | 2/4 | 0.779 | Sequential | 0.705 | +10.51% | 0.15 | watch |
| PacketMixed | PatterniaPipe | 1/2 | 1.393 | PatterniaPipe | 1.393 | +0.00% | 1.22 | fastest |
| VariantMixed | PatterniaPipe | 1/4 | 0.979 | PatterniaPipe | 0.979 | +0.00% | 0.45 | fastest |
| VariantMixedGuarded | PatterniaPipe | 1/4 | 1.426 | PatterniaPipe | 1.426 | +0.00% | 0.54 | fastest |

---

## Per-Scenario Details
### CommandParser

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| StdVisit | 1.923 | fastest | -26.90% | 0.23 |
| IfElse | 2.139 | +11.23% | -18.69% | 1.07 |
| Switch | 2.498 | +29.94% | -5.02% | 0.57 |
| **PatterniaPipe** | 2.630 | +36.81% | - | 0.15 |

### ProtocolRouter

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| StdVisit | 1.475 | fastest | -26.26% | 0.48 |
| Switch | 1.634 | +10.76% | -18.33% | 0.79 |
| IfElse | 1.776 | +20.37% | -11.24% | 0.50 |
| **PatterniaPipe** | 2.001 | +35.61% | - | 0.63 |

### PacketMixedHeavyBind

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| Switch | 1.438 | fastest | -23.05% | 0.45 |
| **PatterniaPipe** | 1.869 | +29.96% | - | 0.27 |

### VariantAltHot

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.556 | fastest | -10.95% | 3.91 |
| Sequential | 0.624 | +12.23% | -0.06% | 0.23 |
| **PatterniaPipe** | 0.624 | +12.30% | - | 0.32 |
| StdVisit | 0.627 | +12.89% | +0.53% | 0.13 |

### VariantAltHotGuarded

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| Sequential | 0.705 | fastest | -9.51% | 0.68 |
| **PatterniaPipe** | 0.779 | +10.51% | - | 0.15 |
| SwitchIndex | 0.782 | +10.91% | +0.36% | 0.66 |
| StdVisit | 0.989 | +40.38% | +27.02% | 0.09 |

### PacketMixed

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 1.393 | fastest | - | 1.22 |
| Switch | 1.453 | +4.31% | +4.31% | 1.19 |

### VariantMixed

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 0.979 | fastest | - | 0.45 |
| SwitchIndex | 1.032 | +5.43% | +5.43% | 2.91 |
| StdVisit | 1.104 | +12.85% | +12.85% | 0.63 |
| Sequential | 1.230 | +25.63% | +25.63% | 0.39 |

### VariantMixedGuarded

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 1.426 | fastest | - | 0.54 |
| StdVisit | 1.479 | +3.71% | +3.71% | 0.79 |
| SwitchIndex | 1.492 | +4.58% | +4.58% | 0.86 |
| Sequential | 1.542 | +8.11% | +8.11% | 2.30 |

