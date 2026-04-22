import pandas as pd
import numpy as np
import math

def main():
    print("--- 07 MOM & MLE ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    if 'salary_in_usd' not in df.columns:
        print("Required column 'salary_in_usd' not found.")
        return

    salaries = df['salary_in_usd'].dropna().values
    n = len(salaries)
    print(f"Analyzing {n} salary records.\n")

    # Method of Moments (MOM) for a Normal Distribution
    print("Method of Moments (MOM): Equate sample moments to population moments and solve.")
    print("Formulas: μ̂_MOM = X̄ = (1/n)Σxᵢ    σ̂²_MOM = (1/n)Σ(xᵢ−X̄)²\n")
    
    mom_mean = np.sum(salaries) / n
    mom_var = np.sum((salaries - mom_mean)**2) / n
    
    print(f"MOM Estimates:")
    print(f"  Mean (μ̂): {mom_mean:.2f}")
    print(f"  Variance (σ̂²): {mom_var:.2f}\n")

    # Maximum Likelihood Estimation (MLE) for a Normal Distribution
    print("Maximum Likelihood Estimation (MLE): Find θ that maximises L(θ|data).")
    print("Formulas: μ̂_MLE = X̄    σ̂_MLE = √[(1/n)Σ(xᵢ−X̄)²]\n")
    
    mle_mean = np.mean(salaries)
    mle_std = math.sqrt(np.sum((salaries - mle_mean)**2) / n)
    
    print(f"MLE Estimates (Normal distribution):")
    print(f"  Mean (μ̂): {mle_mean:.2f}")
    print(f"  Standard Deviation (σ̂): {mle_std:.2f}\n")

    print("Properties: Unbiasedness (E[θ̂] = θ) · Consistency (θ̂ → θ as n → ∞) · Efficiency (minimum variance)")

if __name__ == '__main__':
    main()
