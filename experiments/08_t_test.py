import pandas as pd
from scipy.stats import ttest_ind

def main():
    print("--- 08 INDEPENDENT 2-SAMPLE T-TEST ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    if 'salary_in_usd' not in df.columns or 'experience_level' not in df.columns:
        print("Required columns 'salary_in_usd' or 'experience_level' not found.")
        return

    print("Hypothesis: Remote level/Experience level affects salary.")
    print("Comparing salaries between MI (Mid-level) and SE (Senior-level)...\n")

    mi_salaries = df[df['experience_level'] == 'MI']['salary_in_usd'].dropna()
    se_salaries = df[df['experience_level'] == 'SE']['salary_in_usd'].dropna()

    if len(mi_salaries) == 0 or len(se_salaries) == 0:
        print("Not enough data to perform t-test between MI and SE levels.")
        return

    print(f"MI sample size: {len(mi_salaries)}, Mean: ${mi_salaries.mean():.2f}")
    print(f"SE sample size: {len(se_salaries)}, Mean: ${se_salaries.mean():.2f}\n")

    # Perform t-test assuming unequal variances (Welch's t-test)
    t_stat, p_value = ttest_ind(mi_salaries, se_salaries, equal_var=False)

    print(f"T-statistic: {t_stat:.4f}")
    print(f"P-value: {p_value:.4g}")

    alpha = 0.05
    if p_value < alpha:
        print(f"\nResult: Reject the null hypothesis at alpha={alpha}.")
        print("There is a statistically significant difference in salaries between MI and SE levels.")
    else:
        print(f"\nResult: Fail to reject the null hypothesis at alpha={alpha}.")
        print("There is no statistically significant difference in salaries between MI and SE levels.")

if __name__ == "__main__":
    main()
