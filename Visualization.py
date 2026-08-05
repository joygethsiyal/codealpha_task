import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
data = pd.read_csv("students.csv")

# Print the data
print(data)

# Create Bar Chart
plt.bar(data["Name"], data["Marks"])

# Chart Title
plt.title("Student Marks")

# X-axis Label
plt.xlabel("Student Name")

# Y-axis Label
plt.ylabel("Marks")

# Show Chart
plt.show()