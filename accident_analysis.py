# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load dataset (LIMITED ROWS)
# -----------------------------
df = pd.read_csv("US_Accidents.csv", nrows=50000)

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

# -----------------------------
# Data Preprocessing
# -----------------------------

# Convert Start_Time to datetime
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')

# Extract Hour
df['Hour'] = df['Start_Time'].dt.hour

# Drop missing important values
df = df.dropna(subset=['Start_Lat', 'Start_Lng'])

# -----------------------------
# 1. Accidents by Time of Day
# -----------------------------
plt.figure(figsize=(10,5))
sns.histplot(df['Hour'], bins=24, kde=True)
plt.title("Accidents by Time of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.show()

# -----------------------------
# 2. Weather Conditions
# -----------------------------
plt.figure(figsize=(12,6))
df['Weather_Condition'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Weather Conditions")
plt.xlabel("Weather")
plt.ylabel("Count")
plt.show()

# -----------------------------
# 3. Visibility (Road Condition)
# -----------------------------
plt.figure(figsize=(10,5))
sns.histplot(df['Visibility(mi)'].dropna(), bins=30, kde=True)
plt.title("Visibility Distribution")
plt.xlabel("Visibility (miles)")
plt.ylabel("Frequency")
plt.show()

# -----------------------------
# 4. Accident Hotspots
# -----------------------------
plt.figure(figsize=(10,6))
sns.scatterplot(
    x=df['Start_Lng'],
    y=df['Start_Lat'],
    alpha=0.3
)
plt.title("Accident Hotspots")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()

# -----------------------------
# 5. Accidents by Day/Night
# -----------------------------
plt.figure(figsize=(6,4))
sns.countplot(x='Sunrise_Sunset', data=df)
plt.title("Day vs Night Accidents")
plt.show()

print("\nAnalysis Completed Successfully ✅")