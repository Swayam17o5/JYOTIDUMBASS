import pandas as pd

def main():
    print("--- 03B NON-PROBABILITY SAMPLING ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    print(f"Original dataset size: {len(df)}")

    # 1. Convenience Sampling
    print("\n[1] Convenience Sampling")
    # For convenience sampling, we might just take the first N records
    # as they represent the data that was most readily available.
    n_convenience = 50
    convenience_sample = df.head(n_convenience)
    print(f"Extracted {len(convenience_sample)} records using Convenience Sampling (first 50 rows).")

    # 2. Quota Sampling
    print("\n[2] Quota Sampling")
    if 'experience_level' in df.columns:
        # In quota sampling, we fill a quota from each subgroup without randomization.
        quota_limits = {
            'EN': 10, # Entry-level
            'MI': 15, # Mid-level
            'SE': 20, # Senior-level
            'EX': 5   # Executive-level
        }
        
        quota_sample_list = []
        for level, limit in quota_limits.items():
            filtered_df = df[df['experience_level'] == level]
            quota_sample_list.append(filtered_df.head(limit)) # Simply taking the first occurrences
            
        quota_sample = pd.concat(quota_sample_list)
        print(f"Extracted {len(quota_sample)} records using Quota Sampling.")
        print("Counts per quota group:")
        print(quota_sample['experience_level'].value_counts())
    else:
        print("Column 'experience_level' not found for Quota Sampling.")

    # 3. Purposive Sampling
    print("\n[3] Purposive Sampling")
    # In purposive sampling, we deliberately choose cases based on specific traits or criteria.
    # For instance, we may specifically want to study highly-paid Data Scientists.
    if 'job_title' in df.columns and 'salary_in_usd' in df.columns:
        purposive_sample = df[(df['job_title'] == 'Data Scientist') & (df['salary_in_usd'] > 150000)]
        print(f"Extracted {len(purposive_sample)} records using Purposive Sampling (Data Scientists earning > $150k USD).")
    else:
        print("Required columns ('job_title' or 'salary_in_usd') not found for our specific Purposive Sampling.")

if __name__ == "__main__":
    main()
