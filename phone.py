import csv
import random

with open("phone_numbers.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow(["Phone Number"])

    for i in range(100):
        phone_number = random.randint(6000000000, 9999999999)
        writer.writerow([phone_number])

print("CSV file created successfully!")



