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
