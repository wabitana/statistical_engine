import random

def simulate_crashes(days: int, failure_rate: float = 0.045) -> int:
    """Simulates server crashes over a given number of days."""
    crashes = 0
    for _ in range(days):
        # random.random() returns a float between 0.0 and 1.0
        if random.random() < failure_rate:
            crashes += 1
    return crashes

def run_simulation_scenarios():
    scenarios = [30, 365, 10000]
    results = {}
    
    print("\n--- Monte Carlo Server Crash Simulation (Theoretical Prob: 4.5%) ---")
    for days in scenarios:
        crashes = simulate_crashes(days)
        simulated_prob = crashes / days
        results[days] = simulated_prob
        print(f"Days: {days:5d} | Crashes: {crashes:4d} | Simulated Probability: {simulated_prob:.4f} ({(simulated_prob*100):.2f}%)")
        
    return results