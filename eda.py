import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
df = pd.DataFrame({
    'student_id': range(1, 21),
    'name': [f'Student_{i}' for i in range(1, 21)],
    'age': np.random.randint(20, 26, 20),
    'math': np.random.randint(50, 100, 20),
    'python': np.random.randint(45, 100, 20),
    'ml_score': np.random.randint(40, 100, 20),
    'attended': np.random.choice([True, False], 20, p=[0.8, 0.2])
})

# Introduce missing values like real data
df.loc[2, 'math'] = np.nan
df.loc[5, 'python'] = np.nan
df.loc[7, 'ml_score'] = np.nan

# TASK 1: The 3 commands
print("SHAPE:", df.shape)
print(df.info())
print(df.describe())
print("MISSING:\n", df.isnull().sum())

# TASK 2: Plots
df[['age','math','python','ml_score']].hist(figsize=(10,6))
plt.tight_layout()
plt.savefig("distributions.png")
plt.show()

plt.figure(figsize=(8,5))
sns.heatmap(df[['age','math','python','ml_score']].corr(), annot=True, cmap="coolwarm")
plt.savefig("heatmap.png")
plt.show()

print("Top Attended:\n", df['attended'].value_counts().head(10))