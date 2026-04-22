import pandas as pd

def main():
    print("--- 03A PROBABILITY SAMPLING ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    print(f"Original dataset size: {len(df)}")

    # 1. Simple Random Sampling
    print("\n[1] Simple Random Sampling (SRS)")
    # Extract 10% of the population randomly
    sample_srs = df.sample(frac=0.10, random_state=42)
    print(f"Extracted {len(sample_srs)} records using SRS.")

    # 2. Stratified Random Sampling
    print("\n[2] Stratified Random Sampling")
    if 'experience_level' in df.columns:
        # We sample 10% from each experience group
        stratified_sample = df.groupby('experience_level', group_keys=False).apply(lambda x: x.sample(frac=0.10, random_state=42))
        print(f"Extracted {len(stratified_sample)} records using Stratified Sampling by 'experience_level'.")
        print("Counts per strata in the sample:")
        print(stratified_sample['experience_level'].value_counts())
    else:
        print("Column 'experience_level' not found for Stratification.")

    # 3. Systematic Sampling
    print("\n[3] Systematic Sampling")
    # Select a step size 'k' to extract roughly 10% of the dataset
    k = 10
    systematic_sample = df.iloc[::k]
    print(f"Extracted {len(systematic_sample)} records using Systematic Sampling (every {k}th record).")

if __name__ == "__main__":
    main()
