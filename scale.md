# Patternia Benchmark Report

- Source: `bench_results/ptn_bench_scale.json`
- Scenarios: `4`
- Patternia fastest: `2/4`
- Average Patternia gap vs fastest: `+1.41%`
- Largest Patternia gap: `ScaleN4` `+4.22%` vs `SwitchIndex`

## Patternia Focus

| Scenario | Patternia impl | Rank | Patternia mean (ns) | Fastest | Fastest mean (ns) | Gap vs fastest | Patternia CV % | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ScaleN4 | PatterniaPipe | 2/3 | 0.936 | SwitchIndex | 0.898 | +4.22% | 0.30 | close |
| ScaleN16 | PatterniaPipe | 2/3 | 0.947 | SwitchIndex | 0.934 | +1.41% | 1.53 | close |
| ScaleN32 | PatterniaPipe | 1/3 | 0.902 | PatterniaPipe | 0.902 | +0.00% | 0.17 | fastest |
| ScaleN8 | PatterniaPipe | 1/3 | 0.817 | PatterniaPipe | 0.817 | +0.00% | 0.23 | fastest |

---

## Per-Scenario Details
### ScaleN4

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.898 | fastest | -4.05% | 0.57 |
| **PatterniaPipe** | 0.936 | +4.22% | - | 0.30 |
| StdVisit | 0.953 | +6.14% | +1.84% | 0.17 |

### ScaleN16

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| SwitchIndex | 0.934 | fastest | -1.39% | 2.40 |
| **PatterniaPipe** | 0.947 | +1.41% | - | 1.53 |
| StdVisit | 6.283 | +572.78% | +563.46% | 9.72 |

### ScaleN32

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 0.902 | fastest | - | 0.17 |
| SwitchIndex | 0.903 | +0.11% | +0.11% | 0.17 |
| StdVisit | 9.057 | +904.32% | +904.32% | 0.37 |

### ScaleN8

| Impl | Mean (ns) | vs fastest | vs Patternia | CV % |
|---|---:|---:|---:|---:|
| **PatterniaPipe** | 0.817 | fastest | - | 0.23 |
| StdVisit | 0.849 | +3.99% | +3.99% | 0.18 |
| SwitchIndex | 0.934 | +14.40% | +14.40% | 0.32 |

