for task 1 just run py task1.py
for task 2 just run py.task2.py
and if we have to handle across different server we would do it like this: 
Store the request timestamps in a shared database like Redis
Use transactions so only one server updates the data at a time avoiding conflicts between servers.
for task 3 run pip install -r requirements.txt pip task3.py
and if 5gb file we can use pd.read_csv(chunksize=100000) this so we do in batches and store the output in database 
