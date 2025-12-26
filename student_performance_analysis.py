# student_performance_analysis.py
# Analyze student performance dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load sample dataset (replace with your CSV)
data = pd.read_csv('student_data.csv')  # ensure you have a sample CSV or dummy data

# Basic data info
print("Dataset Info:")
print(data.info())
print("\nFirst 5 rows:")
print(data.head())

# Exploratory Data Analysis (EDA)
plt.figure(figsize=(8,6))
sns.countplot(x='gender', data=data)
plt.title("Gender Distribution")
plt.show()

plt.figure(figsize=(8,6))
sns.boxplot(x='study_time', y='final_grade', data=data)
plt.title("Study Time vs Final Grade")
plt.show()

# Additional analysis: correlations
print("\nCorrelation Matrix:")
print(data.corr())