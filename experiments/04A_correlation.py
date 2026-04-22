import pandas as pd
import math

def main():
    print("--- 04A CORRELATION ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    # Check for numerical columns
    num_cols = df.select_dtypes(include=['number']).columns.tolist()
    if len(num_cols) < 2:
        print("Not enough numerical columns to calculate correlation.")
        return

    col1 = 'work_year'
    col2 = 'salary_in_usd'
    
    # We will just try using our assumed columns, falling back to the first two numeric if not found.
    if col1 not in df.columns or col2 not in df.columns:
        col1, col2 = num_cols[0], num_cols[1]
        
    print(f"Calculating Correlation between '{col1}' and '{col2}'...\n")

    # Drop NaNs just in case
    clean_df = df[[col1, col2]].dropna()
    
    # Karl Pearson's Correlation using manual formula
    # r = Σ(Xᵢ−X̄)(Yᵢ−Ȳ) / √[ Σ(Xᵢ−X̄)² · Σ(Yᵢ−Ȳ)² ]
    X = clean_df[col1]
    Y = clean_df[col2]
    
    X_mean = X.mean()
    Y_mean = Y.mean()
    
    numerator = ((X - X_mean) * (Y - Y_mean)).sum()
    denominator = math.sqrt(((X - X_mean)**2).sum() * ((Y - Y_mean)**2).sum())
    
    if denominator == 0:
        print("Karl Pearsons Correlation: Undefined (denominator is zero)")
    else:
        r = numerator / denominator
        print(f"Karl Pearsons Correlation (Formula): {r:.4f}")

if __name__ == "__main__":
    main()
