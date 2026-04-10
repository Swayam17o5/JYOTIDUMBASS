# api/api.py
from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
import os

app = Flask(__name__)
# Allow CORS so the website can fetch from this API
CORS(app)

# Path to the shared dataset
# Assumes api.py is essentially run from the root or can resolve to root/data
DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'ds_salaries.csv')

def load_data():
    if not os.path.exists(DATA_PATH):
        # Fallback empty dataframe or handle error
        return pd.DataFrame()
    return pd.read_csv(DATA_PATH)

@app.route('/api/summary', methods=['GET'])
def get_summary():
    """Returns basic summary statistics for the homepage."""
    df = load_data()
    
    if df.empty:
        return jsonify({"error": "Dataset not found"}), 404
        
    summary = {
        "total_records": len(df),
        "unique_roles": int(df['job_title'].nunique()),
        "avg_salary_usd": float(df['salary_in_usd'].mean()),
        "countries_covered": int(df['company_location'].nunique()) if 'company_location' in df.columns else 0
    }
    
    return jsonify(summary)

@app.route('/api/chart-data', methods=['GET'])
def get_chart_data():
    """Returns salary categorized by experience level."""
    df = load_data()
    
    if df.empty:
        return jsonify({"error": "Dataset not found"}), 404
        
    if 'experience_level' not in df.columns or 'salary_in_usd' not in df.columns:
        return jsonify({"error": "Missing necessary columns"}), 400
        
    # Group by experience and calculate mean salary
    exp_salary = df.groupby('experience_level')['salary_in_usd'].mean().round(2).reset_index()
    
    # Optional sorting mapping: EN, MI, SE, EX
    level_map = {'EN': 1, 'MI': 2, 'SE': 3, 'EX': 4}
    exp_salary['sort_order'] = exp_salary['experience_level'].map(level_map)
    exp_salary = exp_salary.sort_values('sort_order').drop(columns=['sort_order'])
    
    result = {
        "labels": exp_salary['experience_level'].tolist(),
        "values": exp_salary['salary_in_usd'].tolist()
    }
    
    return jsonify(result)

if __name__ == '__main__':
    # Run the Flask app on localhost:5000 in dev
    app.run(debug=True, host='0.0.0.0', port=5000)
