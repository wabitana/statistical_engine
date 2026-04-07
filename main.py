import json
from src.stat_engine import StatEngine
from src.monte_carlo import run_simulation_scenarios

def main():
    print("--- Part 1: Statistical Engine ---")
    
    # Load Mock Data
    with open('data/sample_salaries.json', 'r') as f:
        salaries = json.load(f)
        
    # Initialize Engine
    engine = StatEngine(salaries)
    
    print(f"Mean Salary: ${engine.get_mean():,.2f}")
    print(f"Median Salary: ${engine.get_median():,.2f}")
    print(f"Mode Salary: {engine.get_mode()}")
    print(f"Population Std Dev: ${engine.get_standard_deviation(is_sample=False):,.2f}")
    print(f"Sample Std Dev: ${engine.get_standard_deviation(is_sample=True):,.2f}")
    
    outliers = engine.get_outliers(threshold=2.0)
    print(f"\nOutliers (>2 Std Devs from Mean):")
    for out in outliers:
        print(f" - ${out:,.2f}")

    print("\n" + "="*50)
    
    # Part 2
    run_simulation_scenarios()

if __name__ == "__main__":
    main()