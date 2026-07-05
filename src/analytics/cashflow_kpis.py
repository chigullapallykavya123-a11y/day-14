def check_zero(value: float) -> bool:
    return value is None or value == 0

def cfo_quality_ratio(cfo: float, ebitda: float) -> float:
    """Measures quality of earnings by comparing cash from operations to EBITDA."""
    if check_zero(ebitda): return 0.0
    return cfo / ebitda

def capex_intensity(capex: float, revenue: float) -> float:
    """Capital Expenditure / Revenue."""
    if check_zero(revenue): return 0.0
    return abs(capex) / revenue

def fcf_conversion(fcf: float, net_income: float) -> float:
    """Free Cash Flow / Net Income conversion efficiency."""
    if check_zero(net_income): return 0.0
    return fcf / net_income

def fcf_margin(fcf: float, revenue: float) -> float:
    """Free Cash Flow / Revenue."""
    if check_zero(revenue): return 0.0
    return fcf / revenue


# --- Verification & Demo Block ---
if __name__ == "__main__":
    print("--- Testing Cash Flow KPIs Engine ---")
    
    # 1. CFO Quality Verification
    print(f"CFO Quality (CFO 80k, EBITDA 100k): {cfo_quality_ratio(80000, 100000):.4f}")
    print(f"CFO Quality Edge Case (EBITDA 0): {cfo_quality_ratio(80000, 0)}")
    
    # 2. CapEx Intensity Verification
    print(f"CapEx Intensity (CapEx -15k, Revenue 300k): {capex_intensity(-15000, 300000):.4f}")
    
    # 3. FCF Conversion & Margin Verification
    print(f"FCF Conversion (FCF 45k, Net Income 50k): {fcf_conversion(45000, 50000):.4f}")
    print(f"FCF Margin (FCF 45k, Revenue 300k): {fcf_margin(45000, 300000):.4f}")
    print(f"FCF Margin Edge Case (Revenue 0): {fcf_margin(45000, 0)}")