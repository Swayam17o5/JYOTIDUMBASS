$ErrorActionPreference = "Stop"

Write-Host "Installing API requirements..."
pip install -r api\requirements.txt

Write-Host "Installing Dashboard requirements..."
pip install -r dashboard\requirements.txt

Write-Host "Starting API..."
Start-Process -NoNewWindow -FilePath "python" -ArgumentList "api\api.py"

Write-Host "Starting Dashboard..."
Start-Process -NoNewWindow -FilePath "python" -ArgumentList "-m streamlit run dashboard\app.py"

Write-Host "Starting Website on port 8000..."
Set-Location website
python -m http.server 8000
