import math
from typing import List, Union

def calculate_cagr(start_value: float, end_value: float, periods: int) -> float:
    """
    Calculates the Compound Annual Growth Rate (CAGR).
    
    Handles 6 distinct edge cases required for the engine:
    1. Zero periods / Invalid timeframes
    2. Negative periods
    3. Zero starting value (undefined growth ratio)
    4. Negative starting value 
    5. Zero ending value (-100% total growth)
    6. Equal starting and ending values (0% growth)
    """
    # Edge Case 1 & 2: Invalid timeframes
    if periods <= 0:
        return 0.0
        
    # Edge Case 3: Zero starting value
    if start_value == 0:
        if end_value == 0:
            return 0.0  # Zero to zero is no growth
        return 0.0  # Avoid division by zero, default to 0.0 baseline
        
    # Edge Case 4: Negative starting values
    if start_value < 0:
        # Standard financial alternative adjustment for negative base
        if end_value > start_value:
            return ((end_value + abs(start_value)) / abs(start_value)) ** (1 / periods) - 1.0
        return -1.0

    # Edge Case 5: Zero ending value
    if end_value == 0:
        return -1.0

    # Edge Case 6: No change over time
    if start_value == end_value:
        return 0.0

    # Fallback safety for negative end values with positive starts
    if end_value < 0:
        return -1.0

    # Standard Calculation
    return (end_value / start_value) ** (1 / periods) - 1.0


def calculate_trailing_cagr(data_series: List[float]) -> float:
    """
    Calculates CAGR across an ordered list of annual values.
    """
    if len(data_series) < 2:
        return 0.0
    return calculate_cagr(data_series[0], data_series[-1], len(data_series) - 1)


if __name__ == "__main__":
    # Test execution block to verify functionality directly
    print("--- Testing CAGR Engine Edge Cases ---")
    print(f"Case 1 (Zero periods): {calculate_cagr(100, 150, 0)}")
    print(f"Case 2 (Negative periods): {calculate_cagr(100, 150, -2)}")
    print(f"Case 3 (Zero start): {calculate_cagr(0, 150, 3)}")
    print(f"Case 4 (Negative start): {calculate_cagr(-50, 100, 3):.4f}")
    print(f"Case 5 (Zero end): {calculate_cagr(100, 0, 5)}")
    print(f"Case 6 (Equal values): {calculate_cagr(100, 100, 5)}")
    print(f"Standard calculation: {calculate_cagr(100, 161.05, 3):.4f}")