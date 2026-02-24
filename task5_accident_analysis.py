# Task 5 - Traffic Accident Data Analysis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("US_Accidents_March23.csv")

print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

# -----------------------------
# Data Cleaning
# -----------------------------

# Convert Start_Time to datetime
df['Start_Time'] = pd.to_datetime(df['Start_Time'])

# Extract Hour and Month
df['Hour'] = df['Start_Time'].dt.hour
df['Month'] = df['Start_Time'].dt.month

# Drop missing weather condition rows
df = df.dropna(subset=['Weather_Condition'])

# -----------------------------
# Analysis 1: Accidents by Hour
# -----------------------------

plt.figure(figsize=(10,5))
sns.countplot(x='Hour', data=df)
plt.title("Accidents by Hour of Day")
plt.xticks(rotation=90)
plt.show()

# -----------------------------
# Analysis 2: Accidents by Weather
# -----------------------------

top_weather = df['Weather_Condition'].value_counts().head(10)

plt.figure(figsize=(10,5))
top_weather.plot(kind='bar')
plt.title("Top 10 Weather Conditions for Accidents")
plt.show()

# -----------------------------
# Analysis 3: Accidents by Road Conditions
# -----------------------------

road_conditions = ['Amenity','Bump','Crossing','Give_Way','Junction','No_Exit','Railway','Roundabout','Station','Stop','Traffic_Calming','Traffic_Signal']

road_counts = df[road_conditions].sum()

plt.figure(figsize=(10,5))
road_counts.plot(kind='bar')
plt.title("Accidents by Road Features")
plt.xticks(rotation=45)
plt.show()

# -----------------------------
# Analysis 4: Accident Hotspots (Top Cities)
# -----------------------------

top_cities = df['City'].value_counts().head(10)

plt.figure(figsize=(10,5))
top_cities.plot(kind='bar')
plt.title("Top 10 Cities with Most Accidents")
plt.xticks(rotation=45)
plt.show()

print("\nAnalysis Completed Successfully!")