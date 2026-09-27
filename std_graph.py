import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_marks.csv")

subjects = ["maths", "physics", "chemistry", "biology", "computer"]

# Calculate percentage
df['percentage'] = df[subjects].mean(axis=1)

print(df[['percentage']])

# Percentage ranges
ranges = [0, 50, 60, 70, 80, 90, 100]
labels = ['<50%', '50-60%', '60-70%', '70-80%', '80-90%', '90-100%']

df['Range'] = pd.cut(
    df['percentage'],
    bins=ranges,
    labels=labels,
    include_lowest=True
)

count = df['Range'].value_counts().sort_index()

# Colors
colors = ['red', 'yellow', 'blue', 'green', 'orange', 'purple']

# Plot number of students in each percentage range
plt.figure(figsize=(10, 5))

count.plot(kind='bar', color=colors)

plt.title('Number of Students by Percentage')
plt.xlabel('Percentage')
plt.ylabel('No. of Students')

plt.show()

