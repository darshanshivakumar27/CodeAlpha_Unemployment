import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ---------------------------
# CREATE IMAGES FOLDER
# ---------------------------
if not os.path.exists("images"):
    os.makedirs("images")

# ---------------------------
# LOAD DATA
# ---------------------------
df = pd.read_csv("unemployment.csv")

print("First 5 rows:\n", df.head())
print("\nOriginal Columns:\n", df.columns)

# ---------------------------
# CLEAN COLUMN NAMES (IMPORTANT FIX)
# ---------------------------
df.columns = df.columns.str.strip()   # removes extra spaces

print("\nCleaned Columns:\n", df.columns)

# ---------------------------
# RENAME COLUMNS SAFELY
# ---------------------------
df.rename(columns={
    'Estimated Unemployment Rate (%)': 'Unemployment Rate',
    'Estimated Employed': 'Employed',
    'Estimated Labour Participation Rate (%)': 'Labour Participation Rate'
}, inplace=True)

# ---------------------------
# DATA CLEANING
# ---------------------------

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Drop missing values
df.dropna(inplace=True)

# Add Year & Month
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month

# ---------------------------
# BASIC INFO
# ---------------------------
print("\nDataset Summary:\n", df.describe())

# ---------------------------
# VISUALIZATION
# ---------------------------
sns.set(style="darkgrid")

# 1. Unemployment Trend
plt.figure(figsize=(10,5))
sns.lineplot(data=df, x='Date', y='Unemployment Rate')
plt.title("Unemployment Rate Over Time")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/trend.png")
plt.show()

# 2. Region-wise Average
region_avg = df.groupby('Region')['Unemployment Rate'].mean().sort_values()

plt.figure(figsize=(12,6))
region_avg.plot(kind='bar')
plt.title("Average Unemployment Rate by Region")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("images/region.png")
plt.show()

# 3. COVID Impact (2020)
covid = df[df['Year'] == 2020]

plt.figure(figsize=(10,5))
sns.lineplot(data=covid, x='Month', y='Unemployment Rate')
plt.title("COVID-19 Impact on Unemployment (2020)")
plt.tight_layout()
plt.savefig("images/covid.png")
plt.show()

# 4. Urban vs Rural (only if exists)
if 'Area' in df.columns:
    plt.figure(figsize=(8,5))
    sns.boxplot(x='Area', y='Unemployment Rate', data=df)
    plt.title("Urban vs Rural Unemployment")
    plt.tight_layout()
    plt.savefig("images/area.png")
    plt.show()

# ---------------------------
# INSIGHTS
# ---------------------------
print("\nKey Insights:")

print("1. Highest Unemployment Region:",
      df.groupby('Region')['Unemployment Rate'].mean().idxmax())

print("2. Lowest Unemployment Region:",
      df.groupby('Region')['Unemployment Rate'].mean().idxmin())

print("3. Average Unemployment Rate:",
      round(df['Unemployment Rate'].mean(), 2))

print("4. Peak Unemployment Month in 2020:",
      covid.groupby('Month')['Unemployment Rate'].mean().idxmax())

print("\nAnalysis Completed Successfully!")