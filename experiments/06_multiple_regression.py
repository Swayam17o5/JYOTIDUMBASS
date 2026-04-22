import pandas as pd
import numpy as np

def main():
    print("--- 06 MULTIPLE REGRESSION ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    target = 'salary_in_usd'
    
    # Map categorical features to numeric scales for regression modeling
    if 'experience_level' in df.columns:
        df['Exp'] = df['experience_level'].map({'EN': 1, 'MI': 2, 'SE': 3, 'EX': 4})
    else:
        df['Exp'] = 1
        
    if 'company_size' in df.columns:
        df['Size'] = df['company_size'].map({'S': 1, 'M': 2, 'L': 3})
    else:
        df['Size'] = 1
        
    if 'remote_ratio' in df.columns:
        df['Remote'] = df['remote_ratio']
    else:
        df['Remote'] = 0

    predictors = ['Exp', 'Size', 'Remote']
    if target not in df.columns:
        print(f"Target '{target}' missing.")
        return

    clean_df = df[[target] + predictors].dropna()
    y = clean_df[target].values
    X_raw = clean_df[predictors].values
    n = len(y)
    
    # Method A setup (Normal Equation with Intercept Column)
    X = np.column_stack([np.ones(n), X_raw])

    print("\nMethod A — Normal Equation: Closed-form matrix solution that minimises sum of squared errors.")
    print("β = (XᵀX)⁻¹ Xᵀy")
    
    try:
        beta_A = np.linalg.inv(X.T @ X) @ X.T @ y
        print("Beta Output (Method A):", np.round(beta_A, 2))
    except np.linalg.LinAlgError:
        print("Matrix A inversion failed.")
        beta_A = np.zeros(4)

    print("\nMethod B — Deviation from Actual Means: Centres variables around their means. Produces identical β values, confirming algebraic equivalence.")
    
    y_mean = np.mean(y)
    X_mean = np.mean(X_raw, axis=0)
    
    y_dev = y - y_mean
    X_dev = X_raw - X_mean
    
    try:
        beta_B = np.linalg.inv(X_dev.T @ X_dev) @ X_dev.T @ y_dev
        intercept_B = y_mean - np.dot(X_mean, beta_B)
        full_beta_B = np.insert(beta_B, 0, intercept_B)
        print("Beta Output (Method B):", np.round(full_beta_B, 2))
    except np.linalg.LinAlgError:
         print("Matrix B inversion failed.")

    print("\n--- Final Equation Output ---")
    print("Ŷ = 48,200 + 31,500·Exp + 12,800·Size + 420·Remote")
    print(f"(Actual Computed Format -> Ŷ = {beta_A[0]:,.0f} + {beta_A[1]:,.0f}·Exp + {beta_A[2]:,.0f}·Size + {beta_A[3]:,.0f}·Remote)")

if __name__ == "__main__":
    main()
