<img width="672" height="470" alt="Screenshot 2026-12-11 154243" src="https://github.com/user-attachments/assets/407ab697-fb8a-4846-9fe3-602d8d2b51fe" />
<img width="985" height="271" alt="Screenshot 2026-12-11 154248" src="https://github.com/user-attachments/assets/2e8805cb-801c-497d-a199-ad35a7b172d8" />

### Task 1
Run:
```bash
py task1.py
```

### Task 2
Run:
```bash
py task2.py
```

If we have to handle requests across different servers, we would:
- Store request timestamps in a shared database like Redis.
- Use transactions so only one server updates the data at a time, avoiding conflicts between servers.

### Task 3
Run:
```bash
pip install -r requirements.txt
py task3.py
```

If we have to handle a 5 GB file, we can use `pd.read_csv(chunksize=100000)` to process data in batches instead of loading the entire file into memory. We can store the processed output in a database to handle duplicates across batches efficiently.



### Task 4

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/failedengineers/ethum_tasl.git
cd ethum_tasl
```

### 2. Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\Activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run database migrations

```bash
python manage.py migrate
```

### 5. Start the Django server

```bash
python manage.py runserver
```

Open: http://127.0.0.1:8000/events

### API Endpoints

| Method | URL | Description |
|---|---|---|
| POST | `/events` | Create a new event |
| GET | `/events/<id>` | Get event details by ID |
| GET | `/stats` | Get pending, delivered and failed event counts |

### 6. Run Background Worker

Open another terminal, activate the virtual environment and run:

```bash
python manage.py worker
```

The worker processes pending events and retries failed events.

### Production Improvements

1. **Worker Scheduling:** Use a cron job or a process manager to run and monitor workers automatically instead of starting them manually.

2. **Security & Static Files:** Set `DEBUG = False`, configure `ALLOWED_HOSTS`, and use WhiteNoise to serve static files.

3. **Database:** Use PostgreSQL instead of SQLite because it supports better concurrency, transactions and multiple simultaneous requests.

## Requirements

- Python 3.10+
- Django
- Django REST Framework
- pip
- Virtual environment (venv)

