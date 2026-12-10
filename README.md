for task 1 just run py task1.py
for task 2 just run py.task2.py
and if we have to handle across different server we would do it like this: 
Store the request timestamps in a shared database like Redis
Use transactions so only one server updates the data at a time avoiding conflicts between servers.
