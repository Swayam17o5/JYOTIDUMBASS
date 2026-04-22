import pandas as pd
import numpy as np

def main():
    print("--- 04B SIMPLE REGRESSION ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    # We want to model salary_in_usd using work_year or remote_ratio
    target = 'salary_in_usd'
    predictor = 'work_year'

    if target not in df.columns or predictor not in df.columns:
        print(f"Make sure '{target}' and '{predictor}' exist in your data.")
        return

    # Prepare data
    clean_df = df[[predictor, target]].dropna()
    X = clean_df[predictor].values
    y = clean_df[target].values

    print(f"Fitting Simple Linear Regression: {target} ~ {predictor}")
    
    # Calculate simple OLS manually or with numpy
    n = len(X)
    X_mean = np.mean(X)
    y_mean = np.mean(y)
    
    # Beta 1 (slope) = Sum((X - X_mean) * (y - y_mean)) / Sum((X - X_mean)^2)
    numerator = np.sum((X - X_mean) * (y - y_mean))
    denominator = np.sum((X - X_mean)**2)
    
    if denominator == 0:
        print("Cannot fit regression: Variance of predictor is zero.")
        return
        
    beta_1 = numerator / denominator
    beta_0 = y_mean - beta_1 * X_mean
    
    print("\nRegression Summary (Manual OLS):")
    print(f"Intercept (Beta 0): {beta_0:,.2f}")
    print(f"Slope (Beta 1): {beta_1:,.2f}")
    
    # Calculate R-squared
    y_pred = beta_0 + beta_1 * X
    ss_tot = np.sum((y - y_mean)**2)
    ss_res = np.sum((y - y_pred)**2)
    r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
    print(f"R-squared: {r_squared:.4f}")

if __name__ == '__main__':
    main()
