def check_zero(value: float) -> bool:
    return value is None or value == 0

# --- Profitability Ratios ---
def return_on_equity(net_income: float, total_equity: float) -> float:
    if check_zero(total_equity): return 0.0
    return net_income / total_equity

def return_on_assets(net_income: float, total_assets: float) -> float:
    if check_zero(total_assets): return 0.0
    return net_income / total_assets

def net_profit_margin(net_income: float, revenue: float) -> float:
    if check_zero(revenue): return 0.0
    return net_income / revenue

def gross_profit_margin(gross_profit: float, revenue: float) -> float:
    if check_zero(revenue): return 0.0
    return gross_profit / revenue

# --- Leverage Ratios ---
def debt_to_equity(total_debt: float, total_equity: float) -> float:
    if check_zero(total_equity): return 0.0
    return total_debt / total_equity

def debt_to_assets(total_debt: float, total_assets: float) -> float:
    if check_zero(total_assets): return 0.0
    return total_debt / total_assets

def interest_coverage_ratio(ebit: float, interest_expense: float) -> float:
    if check_zero(interest_expense): return 999.0  # High safety fallback
    return ebit / interest_expense

# --- Efficiency Ratios ---
def asset_turnover(revenue: float, total_assets: float) -> float:
    if check_zero(total_assets): return 0.0
    return revenue / total_assets

def inventory_turnover(cogs: float, average_inventory: float) -> float:
    if check_zero(average_inventory): return 0.0
    return cogs / average_inventory

def receivables_turnover(revenue: float, average_receivables: float) -> float:
    if check_zero(average_receivables): return 0.0
    return revenue / average_receivables


# --- Verification & Demo Block ---
if __name__ == "__main__":
    print("--- Testing Financial Ratios Engine ---")
    
    # 1. Profitability Verification
    print(f"ROE (Net Income 15k, Equity 100k): {return_on_equity(15000, 100000):.4f}")
    print(f"ROE Edge Case (Equity 0): {return_on_equity(15000, 0)}")
    
    # 2. Leverage Verification
    print(f"Debt-to-Equity (Debt 40k, Equity 100k): {debt_to_equity(40000, 100000):.4f}")
    print(f"Interest Coverage (EBIT 5k, Interest 0): {interest_coverage_ratio(5000, 0)}")
    
    # 3. Efficiency Verification
    print(f"Receivables Turnover (Rev 120k, AR 20k): {receivables_turnover(120000, 20000):.4f}")
    print(f"Receivables Turnover Edge Case (AR 0): {receivables_turnover(120000, 0)}")