# Statistical Engineering & Simulation

## Project Overview
This project contains a pure-Python statistical engine built entirely from scratch using only standard libraries. It calculates central tendency, dispersion, and detects outliers while robustly handling messy data. Additionally, it features a Monte Carlo simulation engine used to demonstrate probability and the Law of Large Numbers in a startup server-crash scenario.

## Mathematical Logic
*   **Variance:** Calculated by taking the sum of the squared differences between each data point and the mean. 
    *   *Population Variance* divides by $N$ (Total population).
    *   *Sample Variance* uses Bessel's Correction, dividing by $N-1$ to correct the bias in the estimation of the population variance.
*   **Median (Odd vs. Even):** The data is first sorted. If the length is odd, the middle index is returned. If even, the algorithm finds the two central indices and returns their average.

## Setup Instructions
1. Clone this repository: `git clone <your-repo-link>`
2. Ensure you have Python 3.8+ installed (no external libraries like Pandas or NumPy are required).
3. Run the main analysis: `python main.py`

## Testing
To run the standard library `unittest` suite to prove mathematical accuracy and error handling:
`python -m unittest discover tests`

## Acceptance Criteria Checklist
- [x] Processes 1D numerical data accurately.
- [x] Calculates Mean, Median, and Mode from scratch.
- [x] Mode handles multimodal distributions natively.
- [x] Mode returns "All values are unique" string if there are no repeating values.
- [x] Accurately calculates both Sample Variance ($N-1$) and Population Variance ($N$).
- [x] Outlier detection successfully filters points based on standard deviation thresholds.
- [x] Passes empty list handling (raises explicit errors, prevents `ZeroDivisionError`).
- [x] Robust mixed-data handling (cleans valid strings, drops Nulls, raises custom `TypeError` on invalid strings).
- [x] Successfully simulates Monte Carlo crash probabilities to prove LLN.