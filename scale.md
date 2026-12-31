# Patternia Benchmark Report

- Source: `bench_results/ptn_bench_scale.json`
- Scenarios: `4`
- Patternia fastest: `2/4`
- Average Patternia gap vs fastest: `+0.04%`
- Largest Patternia gap: `ScaleN32` `+0.12%` vs `SwitchIndex`

## Patternia Focus

| Scenario | Patternia impl | Rank | Patternia mean (ns) | Fastest | Fastest mean (ns) | Gap vs fastest | Patternia CV % | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ScaleN32 | PatterniaPipe | 2/3 | 0.783 | SwitchIndex | 0.782 | +0.12% | 0.13 | close |
| ScaleN4 | PatterniaPipe | 2/3 | 0.787 | SwitchIndex | 0.787 | +0.05% | 0.67 | close |
| ScaleN16 | PatterniaPipe | 1/3 | 0.786 | PatterniaPipe | 0.786 | +0.00% | 0.19 | fastest |
| ScaleN8 | PatterniaPipe | 1/3 | 0.716 | PatterniaPipe | 0.716 | +0.00% | 0.46 | fastest |

---

## Per-Scenario Details
### ScaleN32

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.782 | fastest | -0.12% | 0.08 |
| **PatterniaPipe** | 0.783 | +0.12% | - | 0.13 |
| StdVisit | 4.981 | +536.60% | +535.82% | 0.26 |

### ScaleN4

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.787 | fastest | -0.05% | 0.43 |
| **PatterniaPipe** | 0.787 | +0.05% | - | 0.67 |
| StdVisit | 0.820 | +4.25% | +4.19% | 0.69 |

### ScaleN16

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 0.786 | fastest | - | 0.19 |
| SwitchIndex | 0.787 | +0.16% | +0.16% | 0.24 |
| StdVisit | 2.421 | +207.97% | +207.97% | 0.04 |

### ScaleN8

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 0.716 | fastest | - | 0.46 |
| SwitchIndex | 0.717 | +0.12% | +0.12% | 0.47 |
| StdVisit | 0.738 | +3.12% | +3.12% | 0.17 |

