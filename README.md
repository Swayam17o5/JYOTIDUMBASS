# TalentScope — Tech Salary Intelligence Dashboard

TalentScope is a professional multi-page website and data dashboard that analyzes tech salaries over the world. It provides 9 advanced statistical analysis modules wrapped in a sleek, glassmorphic UI.

## Architecture

*   **Website:** HTML/CSS/Vanilla JS frontend acting as a landing portal.
*   **API:** Lightweight Python Flask API (`api.py`) exposing live summary stats.
*   **Dashboard:** Streamlit application covering complex statistical models (MOM/MLE, Regression, etc.).
*   **Data:** A shared `.csv` dataset (`ds_salaries.csv`) read by both the API and Streamlit.

## Folder Structure

```text
talentscope/
├── website/
│   ├── index.html
│   ├── about.html
│   ├── methodology.html
│   ├── dashboard.html           ← Houses the Streamlit iframe
│   ├── css/style.css
│   ├── js/main.js
│   └── js/config.js             ← Set dev vs prod URLs here
├── dashboard/
│   ├── app.py                   ← Streamlit app entry point
│   └── requirements.txt
├── api/
│   ├── api.py                   ← Flask API server
│   └── requirements.txt
├── data/
│   └── ds_salaries.csv          ← Dataset file
└── README.md
```

## Step-by-Step Run Instructions (Local Development)

### 1. Set Up the Shared Data
Ensure that you have your dataset downloaded and placed in the project correctly:
1. Download `Data Science Job Salaries 2023` from Kaggle.
2. Place the file as `data/ds_salaries.csv`.

### 2. Run the Flask API
The Website requires the Flask API to pull summary data and power its charts.

```bash
cd api
python -m venv venv
# On Windows: venv\Scripts\activate.ps1
# On Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python api.py
```
*The API will start running on `http://localhost:5000`.*

### 3. Run the Streamlit Dashboard
Open a **new terminal window/tab**:

```bash
cd dashboard
python -m venv venv
# On Windows: venv\Scripts\activate.ps1
# On Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
*Streamlit will automatically launch your browser window pointing to `http://localhost:8501`.*

### 4. Serve the Website
Finally, you can serve the website using a local web server (or run it directly from your file system using an extension like Live Server in VS Code).
If you just want to use python to serve it quickly, open a **third terminal window/tab**:

```bash
cd website
python -m http.server 8000
```
*Open `http://localhost:8000/index.html` in your browser.*
Ensure that `ENV = 'development';` is set inside `website/js/config.js`.

---

## Deployment Setup

To take the project live:
1. **GitHub Pages / Netlify (Website):** Host the `/website` folder.
2. **Streamlit Community Cloud (Dashboard):** Connect your GitHub repo, select `/dashboard/app.py` as your main file.
3. **Render.com (API):** Deploy a web service connecting to `/api` with a start command `gunicorn api:app` or `python api.py`.
4. **Final Step:** Open `website/js/config.js` and change `const ENV = 'development';` to `const ENV = 'production';`. Fill in the deployed Streamlit and Render URLs inside the `production` config object.
