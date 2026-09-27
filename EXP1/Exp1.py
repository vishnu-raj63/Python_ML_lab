import numpy as np
import pandas as pd

marks = np.array([72, 85, 91, 68, 77])

print("Marks:", marks)
print("Mean:", np.mean(marks))
print("Maximum:", np.max(marks))
print("Minimum:", np.min(marks))

data = {
    "Name": ["Vishnu", "riya", "rajeev", "Samiran", "smarat"],
    "Attendance": [88, 92, 76, 95, 81],
    "Marks": [72, 85, 68, 91, 77]
}

df = pd.DataFrame(data)

print("\nFirst Five Records")
print(df.head())

print("\nData Information")
df.info()

print("\nStatistical Summary")
print(df.describe())

print("\nAverage Marks:", df["Marks"].mean())