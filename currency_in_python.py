from datetime import date, datetime

# 13.1 Write the current date to today.txt
today = date.today().strftime("%B %d, %Y")

with open("today.txt", "w") as f:
    f.write(today)

# 13.2 Read today.txt into today_string
with open("today.txt", "r") as f:
    today_string = f.read()

print("String:", today_string)

# 13.3 Parse the date from today_string
parsed_date = datetime.strptime(today_string, "%B %d, %Y")

print("Parsed date:", parsed_date)

# 15.1 
import multiprocessing
import time
import random
from datetime import datetime

def task():
    wait_time = random.uniform(0, 1)
    time.sleep(wait_time)
    print(f"Process {multiprocessing.current_process().name} - Current time: {datetime.now()}")

if __name__ == "__main__":
    processes = []

    for i in range(3):
        p = multiprocessing.Process(target=task)
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("All processes finished.")