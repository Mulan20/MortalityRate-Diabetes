import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. LOAD DATA
# -----------------------------
file_path = "health_indicators_mmr.csv"  # change if needed
df = pd.read_csv(file_path)

# -----------------------------
# 2. FILTER MYANMAR DATA
# -----------------------------
df_mmr = df[df['COUNTRY (DISPLAY)'] == 'Myanmar']

# -----------------------------
# 3. CLEAN DATA
# -----------------------------
# Use numeric values only
df_mmr = df_mmr.dropna(subset=['Numeric'])

# Convert year to int
df_mmr['Year'] = df_mmr['YEAR (DISPLAY)'].astype(int)

# -----------------------------
# 4. EXTRACT MORTALITY DATA
# -----------------------------
mortality = df_mmr[df_mmr['GHO (DISPLAY)'].str.contains('mortality', case=False, na=False)]

mortality = mortality[['Year', 'Numeric']]
mortality = mortality.groupby('Year').mean().reset_index()

mortality.rename(columns={'Numeric': 'MortalityRate'}, inplace=True)

# -----------------------------
# 5. EXTRACT DIABETES DATA
# -----------------------------
diabetes = df_mmr[df_mmr['GHO (DISPLAY)'].str.contains('diabetes', case=False, na=False)]

diabetes = diabetes[['Year', 'Numeric']]
diabetes = diabetes.groupby('Year').mean().reset_index()

diabetes.rename(columns={'Numeric': 'DiabetesRate'}, inplace=True)

# -----------------------------
# 6. MERGE DATA
# -----------------------------
merged = pd.merge(mortality, diabetes, on='Year', how='inner')

# -----------------------------
# 7. PLOT 1: MORTALITY TREND
# -----------------------------
plt.figure()
plt.plot(mortality['Year'], mortality['MortalityRate'])
plt.title("Mortality Rate Trend in Myanmar")
plt.xlabel("Year")
plt.ylabel("Mortality Rate")
plt.grid()
plt.show()

# -----------------------------
# 8. PLOT 2: DIABETES TREND
# -----------------------------
plt.figure()
plt.plot(diabetes['Year'], diabetes['DiabetesRate'])
plt.title("Diabetes Prevalence Trend in Myanmar")
plt.xlabel("Year")
plt.ylabel("Diabetes Rate")
plt.grid()
plt.show()

# -----------------------------
# 9. PLOT 3: COMPARISON
# -----------------------------
plt.figure()
plt.plot(merged['Year'], merged['MortalityRate'], label='Mortality')
plt.plot(merged['Year'], merged['DiabetesRate'], label='Diabetes')
plt.title("Mortality vs Diabetes in Myanmar")
plt.xlabel("Year")
plt.legend()
plt.grid()
plt.show()

# -----------------------------
# 10. CORRELATION
# -----------------------------
correlation = merged['MortalityRate'].corr(merged['DiabetesRate'])
print("Correlation between Mortality and Diabetes:", correlation)