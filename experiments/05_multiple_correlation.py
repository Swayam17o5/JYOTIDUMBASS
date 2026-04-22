import pandas as pd
import numpy as np
import math

def main():
    print("--- 05 MULTIPLE CORRELATION ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    print("Extracting all numerical columns to build a correlation matrix...\n")
    
    num_df = df.select_dtypes(include=['int64', 'float64'])
    if num_df.shape[1] < 2:
        print("Not enough numerical columns to form a matrix.")
        return

    print("Pearson Correlation Matrix:")
    corr_matrix = num_df.corr(method='pearson')
    print(corr_matrix)

    print("\nSpearman Correlation Matrix:")
    spearman_matrix = num_df.corr(method='spearman')
    print(spearman_matrix)

    cols = num_df.columns.tolist()
    if len(cols) >= 3:
        x1_col = cols[0]
        x2_col = cols[1]
        x3_col = cols[2]
        
        print(f"\n--- Partial Correlation (r12.3) ---")
        print(f"X1 = '{x1_col}', X2 = '{x2_col}', X3 = '{x3_col}' (control variable)")
        
        r12 = corr_matrix.loc[x1_col, x2_col]
        r13 = corr_matrix.loc[x1_col, x3_col]
        r23 = corr_matrix.loc[x2_col, x3_col]
        
        numerator = r12 - (r13 * r23)
        denominator_sq = (1 - r13**2) * (1 - r23**2)
        
        if denominator_sq <= 0:
            print("Partial Correlation: Undefined")
        else:
            r12_3 = numerator / math.sqrt(denominator_sq)
            print(f"Partial Correlation (r12.3): {r12_3:.4f}")
            print("Calculated with formula: r12.3 = (r12 − r13·r23) / √[(1−r13²)(1−r23²)]")
            
        print(f"\n--- Multiple Correlation (R) ---")
        Y_col = cols[1]
        X_cols = [cols[0], cols[2]]
        print(f"Target Y = '{Y_col}', Predictors X = {X_cols}")
        
        clean_df = num_df[[Y_col] + X_cols].dropna()
        Y = clean_df[Y_col].values
        X_design = np.column_stack([np.ones(len(clean_df)), clean_df[X_cols].values])
        
        beta, residuals, rank, s = np.linalg.lstsq(X_design, Y, rcond=None)
        Y_pred = X_design @ beta
        
        Y_mean = np.mean(Y)
        SS_res = np.sum((Y - Y_pred)**2)
        SS_tot = np.sum((Y - Y_mean)**2)
        
        if SS_tot == 0:
            print("Multiple Correlation (R): Undefined (SS_tot is zero)")
        else:
            R_sq = 1 - (SS_res / SS_tot)
            R = math.sqrt(max(0, R_sq))
            print(f"Multiple Correlation Coefficient (R): {R:.4f}")
            print("Calculated with formula: R = √R²  (where R² = 1 − SS_res / SS_tot)")

if __name__ == '__main__':
    main()
