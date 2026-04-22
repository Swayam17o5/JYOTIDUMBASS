import pandas as pd

def main():
    print("--- 01 DATA OVERVIEW ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    print("\n[1] Shape of the dataset:")
    print(df.shape)

    print("\n[2] First 5 rows:")
    print(df.head())

    print("\n[3] Data Information (types and null counts):")
    df.info()

    print("\n[4] General Descriptive Statistics:")
    print(df.describe())

if __name__ == '__main__':
    main()
