# Secret Santa Project

**Purpose:** Small Streamlit app to generate Secret Santa pairs and send emails.

**Quick Start (Windows PowerShell)**

- **Create & activate venv, install deps, and run (Streamlit):**
```
.\run.ps1 -Streamlit
```

- **Create & activate venv, install deps, and run (module):**
```
.\run.ps1
```

**Or manually (PowerShell)**

```
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app/app.py
```

**If PowerShell blocks activation**

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned -Force
. .\.venv\Scripts\Activate.ps1
```

**CMD (Windows)**

```
run.cmd
```

**Environment variables**

Create a `.env` file in the project root with at minimum these values if you want to send emails:

```
EMAIL_ADDRESS=your@email.com
EMAIL_PASSWORD=your-email-password
# optional
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

**Notes**

- Prefer running with `python -m app.app` or `streamlit run app/app.py` from the project root. The repo already contains a small `sys.path` helper to make `python app/app.py` work, but the module approach is cleaner.
- The `requirements.txt` lists the Python dependencies. Installing them into the virtualenv resolves `ModuleNotFoundError` errors such as `No module named 'dotenv'` or missing `streamlit`.
