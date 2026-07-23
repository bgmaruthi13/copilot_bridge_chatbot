# Installs dependencies (if needed), migrates, and runs the Copilot Bridge Chatbot.
# Run from anywhere: .\run.ps1

$ProjectPath = $PSScriptRoot
Set-Location $ProjectPath

pip install -r requirements.txt
python manage.py migrate
Write-Host "Starting server at http://127.0.0.1:8000/ (Ctrl+C to stop)"
python manage.py runserver
