# Financial Metrics & Analytics Engine — Day 14 Sprint Review

This repository contains the completed foundational analytics engine for calculating corporate financial ratios, compound growth rates, and cash flow KPIs. It features an automated validation suite handling specialized edge cases and strict division-by-zero boundary safety checks.

---

## 📂 Project Architecture

```text
day 14/
│
├── src/
│   └── analytics/
│       ├── __init__.py
│       ├── cagr.py            # CAGR engine with 6 specialized edge-case handlers
│       ├── ratios.py          # Profitability, Leverage, and Efficiency ratios
│       └── cashflow_kpis.py   # CFO Quality, CapEx Intensity, and FCF metrics
│
├── tests/
│   ├── __init__.py
│   └── kpi/
│       ├── __init__.py
│       └── test_formulas.py   # 20 automated KPI formula unit tests
│
├── output/
│   ├── capital_allocation.csv # Generated 8-pattern profile classification labels
│   └── ratio_edge_cases.log   # Production anomaly and edge-case log stream
│
└── README.md                  # System operation documentation