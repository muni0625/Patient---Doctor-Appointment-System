# Patient–Doctor Appointment System

CareDesk is a browser interface for the existing FastAPI appointment system. The frontend in `frontend/` runs on the same origin as the backend in `app/`. It supports creating, searching, editing, and deleting appointments, patients, doctors, departments, schedules, and prescriptions.

## Run locally

Use Python 3.10 or newer. From the repository root, create and activate a virtual environment, then run:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
DATABASE_URL=sqlite:///./appointments.db uvicorn app.main:app --reload
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`, then run `$env:DATABASE_URL = 'sqlite:///./appointments.db'` and `uvicorn app.main:app --reload`.

Open [the app](http://127.0.0.1:8000/) or [the API documentation](http://127.0.0.1:8000/docs). The SQLite command explicitly overrides any database URL in `.env` and creates a local test database. To use PostgreSQL, set `DATABASE_URL` in your environment to your database URL before starting Uvicorn.

Add a department, a doctor, and a patient before booking your first appointment. Doctor schedules require a doctor, and prescriptions require an appointment. The backend uses numeric record IDs. The forms suggest the next ID when creating a record and let you change it before saving.

The API currently has no authentication. Run locally or in a private environment with test records.

Link for local environment :- https://e0c9841581008191a1e17865279ba3e4--3000--preview.chatgpt.site/#appointments
