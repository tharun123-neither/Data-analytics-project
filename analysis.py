# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("students.csv")

# Show first few rows
print("First 5 rows of data:")
print(data.head())

# Basic info
print("\nDataset Info:")
print(data.info())

# Statistical summary
print("\nStatistical Summary:")
print(data.describe())

# Check missing values
print("\nMissing values:")
print(data.isnull().sum())

# Drop missing values (if any)
data = data.dropna()

# Create new columns
data["Total"] = data["Math"] + data["Science"] + data["English"]
data["Average"] = data["Total"] / 3

# Show updated data
print("\nUpdated Data:")
print(data)

# Top performer
top_student = data.sort_values(by="Total", ascending=False)
print("\nTop Performer:")
print(top_student.head(1))

# Subject-wise average
print("\nSubject-wise Average:")
print(data[["Math", "Science", "English"]].mean())

# Overall average
print("\nOverall Average Marks:")
print(data["Average"].mean())

# -------------------------------
# 📊 Visualization
# -------------------------------

# Bar chart (Total marks)
plt.figure(figsize=(8,5))
plt.bar(data["Name"], data["Total"], color='skyblue')
plt.title("Total Marks of Students")
plt.xlabel("Name")
plt.ylabel("Total Marks")
plt.show()

# Seaborn barplot
plt.figure(figsize=(8,5))
sns.barplot(x="Name", y="Total", data=data)
plt.title("Student Performance")
plt.show()

# Histogram of average marks
plt.figure(figsize=(8,5))
sns.histplot(data["Average"], bins=5, kde=True)
plt.title("Average Marks Distribution")
plt.show()

# -------------------------------
# Save updated data
# -------------------------------
data.to_csv("updated_students.csv", index=False)

print("\nAnalysis complete! File saved as 'updated_students.csv'")