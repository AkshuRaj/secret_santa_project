Param(
    [switch]$Streamlit
)

$venvDir = ".\.venv"
if (-not (Test-Path $venvDir)) {
    Write-Host "Creating virtual environment in $venvDir..."
    python -m venv $venvDir
}

Write-Host "Allowing script execution for this session..."
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned -Force

Write-Host "Activating virtual environment..."
. .\.venv\Scripts\Activate.ps1

Write-Host "Upgrading pip and installing requirements..."
python -m pip install --upgrade pip
pip install -r requirements.txt

if ($Streamlit) {
    Write-Host "Launching Streamlit UI..."
    streamlit run app/app.py
} else {
    Write-Host "Running app as module (recommended)..."
    python -m app.app
}
