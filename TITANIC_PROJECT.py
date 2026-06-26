import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configure visual canvas plotting standards
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

print("🚢 Step 1: Ingesting Titanic Open-Source Dataset...")
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)
print(f"Dataset Shape Loaded successfully: {df.shape}\n")

print("🧹 Step 2: Running Professional Data Cleaning Pipeline...")
# Check missing counts
print("Missing values per column before cleanup:\n", df.isnull().sum())

# Impute continuous numeric age tracking metrics with the median value
df['Age'] = df['Age'].fillna(df['Age'].median())

# Impute sparse missing categorical Embarked ports with the most common port (Mode)
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# Drop the highly fragmented 'Cabin' column (too many missing points)
df = df.drop(columns=['Cabin'])

print("\nMissing values after cleanup optimization:\n", df.isnull().sum())

print("\n📊 Step 3: Computing Core Summary Statistics...")
# Descriptive statistics for numerical records
print("\n--- Numerical Feature Profiles ---\n", df.describe())
# Cross tabulation profiling survivability against gender
print("\n--- Survivability Breakdown by Sex ---\n", pd.crosstab(df['Sex'], df['Survived'], margins=True))

print("\n🎨 Step 4: Generating and Exporting Analytical Visualizations...")

# --- PLOT 1: Passenger Survival Distribution Count (Bar Chart) ---
plt.figure()
sns.countplot(data=df, x='Survived', hue='Survived', palette='Set1', legend=False)
plt.title('Distribution of Passenger Survival (0 = Perished, 1 = Survived)')
plt.xlabel('Survival Status')
plt.ylabel('Passenger Count')
plt.savefig('titanic_plot1_survival_count.png', dpi=300)
plt.close()
print("Saved: 'titanic_plot1_survival_count.png'")

# --- PLOT 2: Survival Rate Fraction Divided by Passenger Class (Factor Plot) ---
plt.figure()
sns.barplot(data=df, x='Pclass', y='Survived', errorbar=None, palette='muted')
plt.title('Survival Rate Probability Across Passenger Classes')
plt.xlabel('Passenger Ticket Class (1st, 2nd, 3rd)')
plt.ylabel('Survival Probability Percentage')
plt.savefig('titanic_plot2_class_survival.png', dpi=300)
plt.close()
print("Saved: 'titanic_plot2_class_survival.png'")

# --- PLOT 3: Age Distribution Profiles (Density Histograms stratified by Survival) ---
plt.figure()
sns.histplot(data=df, x='Age', hue='Survived', kde=True, multiple='stack', palette='coolwarm', bins=30)
plt.title('Passenger Age Population Distribution Stratified by Survival Outome')
plt.xlabel('Age')
plt.ylabel('Count Density')
plt.savefig('titanic_plot3_age_distribution.png', dpi=300)
plt.close()
print("Saved: 'titanic_plot3_age_distribution.png'")

# --- PLOT 4: Fare Rates vs Age Interactive Breakdown Matrix (Scatter Correlation) ---
plt.figure()
sns.scatterplot(data=df, x='Age', y='Fare', hue='Survived', palette='Dark2', alpha=0.7)
plt.title('Correlation Matrix Scatter: Ticket Fare Cost vs Passenger Age Profile')
plt.xlabel('Age')
plt.ylabel('Fare Paid ($)')
plt.savefig('titanic_plot4_fare_vs_age.png', dpi=300)
plt.close()
print("Saved: 'titanic_plot4_fare_vs_age.png'")

print("\n🎉 Analysis Pipeline successfully executed! All generated plots are saved to your local directory.")