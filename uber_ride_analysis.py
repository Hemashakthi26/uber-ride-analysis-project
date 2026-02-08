# UBER RIDE ANALYSIS
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load Dataset
df = pd.read_csv('uber_data.csv')  
print("Dataset Loaded Successfully!")

#Basic Info
print("First 5 rows of data:")
print(df.head())

print("\nData Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

#Rename START_DATE* to Date/Time and convert to datetime
df.rename(columns={'START_DATE*': 'Date/Time'}, inplace=True)
df['Date/Time'] = pd.to_datetime(df['Date/Time'])

#Feature Engineering
df['Hour'] = df['Date/Time'].dt.hour
df['Day'] = df['Date/Time'].dt.day
df['Weekday'] = df['Date/Time'].dt.day_name()

#Rides by Hour
plt.figure(figsize=(10, 5))
sns.countplot(x='Hour', data=df, palette='viridis')
plt.title('Uber Rides by Hour')
plt.xlabel('Hour of the Day')
plt.ylabel('Number of Rides')
plt.tight_layout()
plt.savefig('rides_by_hour.png')
plt.show()

#Rides by Weekday
plt.figure(figsize=(10, 5))
sns.countplot(x='Weekday', data=df, order=[
    'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
plt.title('Uber Rides by Weekday')
plt.xlabel('Day of the Week')
plt.ylabel('Number of Rides')
plt.tight_layout()
plt.savefig('rides_by_weekday.png')
plt.show()

# Step 8: Summary
print("\nBasic Analysis Complete!")
print("Most active hour:", df['Hour'].mode()[0])
print("Most active weekday:", df['Weekday'].mode()[0])
