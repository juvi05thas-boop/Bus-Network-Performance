import csv
import random
import math
from datetime import datetime, timedelta

start = datetime(2025, 11, 30, 6, 0)  # example start date/time
duration_hours = 6
stops = ['StopA','StopB','StopC','StopD']
routes = ['Route1','Route2']
lambda_min = 4  # average arrivals per minute

rows = []
current = start
end = start + timedelta(hours=duration_hours)
while current < end:
    minute = current.strftime("%Y-%m-%d %H:%M")
    for stop in stops:
        # simulate number of arrivals in this minute (Poisson approx via random)
        arrivals = random.poissonvariate(lambda_min) if hasattr(random, 'poissonvariate') else max(0,int(random.expovariate(1.0/lambda_min)))
        # fallback simple approx:
        arrivals = random.randint(0,8)
        rows.append([minute, stop, arrivals])
    current += timedelta(minutes=1)

with open('dataset_simulated.csv','w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['minute','stop','num_arrivals'])
    writer.writerows(rows)

print("dataset_simulated.csv created")

