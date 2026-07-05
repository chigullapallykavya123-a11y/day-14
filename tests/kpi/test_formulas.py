import unittest
from src.analytics.cagr import calculate_cagr
from src.analytics.ratios import (
    return_on_equity, return_on_assets, net_profit_margin, gross_profit_margin,
    debt_to_equity, debt_to_assets, interest_coverage_ratio,
    asset_turnover, inventory_turnover, receivables_turnover
)
from src.analytics.cashflow_kpis import (
    cfo_quality_ratio, capex_intensity, fcf_conversion, fcf_margin
)

class TestKPIFormulas(unittest.TestCase):
    
    # --- 1-7. CAGR Engine Tests (6 Edge Cases + 1 Standard) ---
    def test_cagr_standard(self):
        self.assertAlmostEqual(calculate_cagr(100, 144, 2), 0.20)

    def test_cagr_zero_periods(self):
        self.assertEqual(calculate_cagr(100, 150, 0), 0.0)

    def test_cagr_negative_periods(self):
        self.assertEqual(calculate_cagr(100, 150, -2), 0.0)

    def test_cagr_zero_start(self):
        self.assertEqual(calculate_cagr(0, 150, 3), 0.0)

    def test_cagr_negative_start(self):
        self.assertTrue(calculate_cagr(-50, 100, 3) != -1.0)

    def test_cagr_zero_end(self):
        self.assertEqual(calculate_cagr(100, 0, 5), -1.0)

    def test_cagr_equal_values(self):
        self.assertEqual(calculate_cagr(100, 100, 5), 0.0)

    # --- 8-11. Profitability Ratios Tests ---
    def test_roe_standard(self):
        self.assertAlmostEqual(return_on_equity(15000, 100000), 0.15)

    def test_roe_zero_equity(self):
        self.assertEqual(return_on_equity(15000, 0), 0.0)

    def test_roa_standard(self):
        self.assertAlmostEqual(return_on_assets(10000, 200000), 0.05)

    def test_npm_standard(self):
        self.assertAlmostEqual(net_profit_margin(20000, 100000), 0.20)

    # --- 12-15. Leverage Ratios Tests ---
    def test_de_standard(self):
        self.assertAlmostEqual(debt_to_equity(50000, 100000), 0.5)

    def test_de_zero_equity(self):
        self.assertEqual(debt_to_equity(50000, 0), 0.0)

    def test_da_standard(self):
        self.assertAlmostEqual(debt_to_assets(40000, 200000), 0.20)

    def test_icr_zero_interest(self):
        self.assertEqual(interest_coverage_ratio(5000, 0), 999.0)

    # --- 16-18. Efficiency Ratios Tests ---
    def test_asset_turnover(self):
        self.assertAlmostEqual(asset_turnover(200000, 100000), 2.0)

    def test_inventory_turnover(self):
        self.assertAlmostEqual(inventory_turnover(60000, 15000), 4.0)

    def test_receivables_turnover(self):
        self.assertAlmostEqual(receivables_turnover(120000, 20000), 6.0)

    # --- 19-20. Cash Flow KPIs Tests ---
    def test_cfo_quality_standard(self):
        self.assertAlmostEqual(cfo_quality_ratio(80000, 100000), 0.8)

    def test_capex_intensity(self):
        self.assertAlmostEqual(capex_intensity(-15000, 300000), 0.05)


if __name__ == '__main__':
    unittest.main()