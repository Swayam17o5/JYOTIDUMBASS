import pandas as pd
import math

def main():
    print("--- 09 ONE-SAMPLE Z-TEST ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    if 'salary_in_usd' not in df.columns:
        print("Required column 'salary_in_usd' not found.")
        return

    salaries = df['salary_in_usd'].dropna()

    if len(salaries) < 30:
        print("Sample size < 30. A t-test is more appropriate than a z-test.")
        return

    # Assume we hypothesize the true average salary of data professionals is $130,000
    hypothesized_mean = 130000
    
    print(f"Sample size: {len(salaries)}")
    print(f"Sample Mean: ${salaries.mean():.2f}")
    print(f"Null Hypothesis (H0): Population mean = ${hypothesized_mean}")
    print(f"Alternative (H1): Population mean != ${hypothesized_mean}\n")

    # Perform a 1-sample z-test mathematically
    n = len(salaries)
    sample_mean = salaries.mean()
    sample_std = salaries.std(ddof=1)
    
    se = sample_std / math.sqrt(n)
    z_stat = (sample_mean - hypothesized_mean) / se
    
    # Two-tailed p-value using the standard normal distribution CDF
    p_value = 1.0 - math.erf(abs(z_stat) / math.sqrt(2.0))

    print(f"Z-statistic: {z_stat:.4f}")
    print(f"P-value: {p_value:.4g}")

    alpha = 0.05
    if p_value < alpha:
        print(f"\nResult: Reject the null hypothesis at alpha={alpha}.")
        print(f"The population mean is significantly different from ${hypothesized_mean}.")
    else:
        print(f"\nResult: Fail to reject the null hypothesis at alpha={alpha}.")
        print(f"There is not enough evidence to say the population mean differs from ${hypothesized_mean}.")

if __name__ == "__main__":
    main()
