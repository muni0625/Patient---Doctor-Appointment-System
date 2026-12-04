# Patient–Doctor Appointment System

CareDesk is a browser interface for the existing FastAPI appointment system. The frontend in `frontend/` runs on the same origin as the backend in `app/`. It supports creating, searching, editing, and deleting appointments, patients, doctors, departments, schedules, and prescriptions.

## Run locally

Use Python 3.10 or newer. From the repository root, create and activate a virtual environment, then run:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

Open [the app](http://127.0.0.1:8000/) or [the API documentation](http://127.0.0.1:8000/docs). The app creates a local SQLite database by default. To use an existing PostgreSQL database, copy `.env.example` to `.env` and set `DATABASE_URL` to your PostgreSQL URL.

Add a department, a doctor, and a patient before booking your first appointment. Doctor schedules require a doctor, and prescriptions require an appointment. The backend uses numeric record IDs. The forms suggest the next ID when creating a record and let you change it before saving.

The API currently has no authentication. Run locally or in a private environment with test records.
