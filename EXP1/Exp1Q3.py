import pandas as pd

data = {
    "Name": ["vishnu", "Rajeev", "Soham", "Neha", "Rahul"],
    "Marks":[92, 85, 74, 67, 81]
}

df = pd.DataFrame(data)

def grade(marks):
    if marks>= 90:
        return "A"
    elif marks>= 80:
        return "B"
    elif marks>= 70:
        return "C"
    elif marks>= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Marks"].apply(grade)

print(df)