# Patternia Benchmark Report

- Source: `bench_results/ptn_bench_scale.json`
- Scenarios: `4`
- Patternia fastest: `0/4`
- Average Patternia gap vs fastest: `+0.20%`
- Largest Patternia gap: `ScaleN16` `+0.32%` vs `SwitchIndex`

## Patternia Focus

| Scenario | Patternia impl | Rank | Patternia mean (ns) | Fastest | Fastest mean (ns) | Gap vs fastest | Patternia CV % | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ScaleN16 | PatterniaPipe | 2/3 | 0.790 | SwitchIndex | 0.787 | +0.32% | 0.98 | close |
| ScaleN8 | PatterniaPipe | 2/3 | 0.720 | SwitchIndex | 0.718 | +0.25% | 1.22 | close |
| ScaleN4 | PatterniaPipe | 2/3 | 0.789 | SwitchIndex | 0.788 | +0.12% | 0.83 | close |
| ScaleN32 | PatterniaPipe | 2/3 | 0.786 | SwitchIndex | 0.785 | +0.10% | 0.92 | close |

---

## Per-Scenario Details
### ScaleN16

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.787 | fastest | -0.31% | 0.21 |
| **PatterniaPipe** | 0.790 | +0.32% | - | 0.98 |
| StdVisit | 2.428 | +208.31% | +207.34% | 0.43 |

### ScaleN8

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.718 | fastest | -0.25% | 0.69 |
| **PatterniaPipe** | 0.720 | +0.25% | - | 1.22 |
| StdVisit | 0.740 | +3.11% | +2.86% | 0.37 |

### ScaleN4

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.788 | fastest | -0.12% | 0.57 |
| **PatterniaPipe** | 0.789 | +0.12% | - | 0.83 |
| StdVisit | 0.820 | +3.98% | +3.86% | 0.64 |

### ScaleN32

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.785 | fastest | -0.10% | 0.77 |
| **PatterniaPipe** | 0.786 | +0.10% | - | 0.92 |
| StdVisit | 5.061 | +544.52% | +543.86% | 1.11 |

