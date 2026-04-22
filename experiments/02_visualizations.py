import pandas as pd
import matplotlib.pyplot as plt

def main():
    print("--- 02 VISUALIZATIONS ---")
    data_path = '../data/ds_salaries.csv'
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data file at {data_path}")
        return

    if 'salary_in_usd' not in df.columns:
        print("Required column 'salary_in_usd' not found.")
        return

    # 1. Histogram of salaries
    plt.figure(figsize=(10, 6))
    plt.hist(df['salary_in_usd'].dropna(), bins=30, color='skyblue', edgecolor='black')
    plt.title('Distribution of Salaries (in USD)')
    plt.xlabel('Salary (USD)')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)
    plt.tight_layout()
    plt.savefig('salary_distribution.png')
    print("Saved 'salary_distribution.png'.")

    # 2. Bar chart of remote_ratio
    if 'remote_ratio' in df.columns:
        plt.figure(figsize=(8, 5))
        df['remote_ratio'].value_counts().sort_index().plot(kind='bar', color='coral')
        plt.title('Distribution of Remote Work Ratio')
        plt.xlabel('Remote Ratio (%)')
        plt.ylabel('Count')
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig('remote_ratio_bar.png')
        print("Saved 'remote_ratio_bar.png'.")

    # 3. Pie chart of experience level
    if 'experience_level' in df.columns:
        plt.figure(figsize=(8, 8))
        df['experience_level'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
        plt.title('Distribution of Experience Levels')
        plt.ylabel('')
        plt.tight_layout()
        plt.savefig('experience_level_pie.png')
        print("Saved 'experience_level_pie.png'.")

    # 4. Scatter plot (Salary vs Remote Ratio)
    if 'salary_in_usd' in df.columns and 'remote_ratio' in df.columns:
        plt.figure(figsize=(10, 6))
        plt.scatter(df['remote_ratio'], df['salary_in_usd'], alpha=0.5, color='purple')
        plt.title('Salary vs Remote Ratio')
        plt.xlabel('Remote Ratio (%)')
        plt.ylabel('Salary (USD)')
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.savefig('salary_vs_remote_scatter.png')
        print("Saved 'salary_vs_remote_scatter.png'.")

    # 5. Box chart of Salary
    if 'salary_in_usd' in df.columns:
        plt.figure(figsize=(8, 6))
        plt.boxplot(df['salary_in_usd'].dropna(), vert=False, patch_artist=True, boxprops=dict(facecolor='lightgreen', color='green'))
        plt.title('Box Plot of Salaries (in USD)')
        plt.xlabel('Salary (USD)')
        plt.tight_layout()
        plt.savefig('salary_boxplot.png')
        print("Saved 'salary_boxplot.png'.")
        
    print("Visualization generation complete.")

if __name__ == '__main__':
    main()
