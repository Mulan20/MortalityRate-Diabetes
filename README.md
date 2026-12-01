# Healthcare Indicators in Myanmar: Mortality and Diabetes Trends

## Project Overview

This project explores healthcare indicators in Myanmar using data from the World Health Organization (WHO). It focuses on examining trends in mortality rates and diabetes prevalence over time and exploring the statistical relationship between these two health indicators.

Using Python, I performed data filtering, cleaning, aggregation, exploratory data analysis, and correlation analysis. The results are presented through visualisations to make healthcare trends and patterns easier to understand.

## Research Objectives

- Examine mortality-related healthcare indicators in Myanmar over time.
- Explore trends in diabetes prevalence.
- Investigate the statistical relationship between mortality and diabetes indicators.
- Use data visualisation to communicate healthcare patterns.
- Identify observations that may contribute to discussions about public health and healthcare development in Myanmar.

## Dataset

The dataset, `health_indicators_mmr.csv`, contains healthcare indicators obtained from the World Health Organization (WHO).

The analysis filters the dataset to include records where the country is Myanmar and uses the following fields:

- `COUNTRY (DISPLAY)` – Country name
- `GHO (DISPLAY)` – Healthcare indicator description
- `YEAR (DISPLAY)` – Reporting year
- `Numeric` – Numerical value of the healthcare indicator

## Methodology

### 1. Data Loading and Filtering
- Imported the dataset using Pandas.
- Filtered records to include Myanmar only.
- Removed records with missing numerical values.
- Converted the year column into integer format.

### 2. Data Extraction and Aggregation
- Selected indicators containing the keyword "mortality".
- Selected indicators containing the keyword "diabetes".
- Grouped the selected records by year.
- Calculated the mean numerical value for each year.

### 3. Data Integration
- Merged the mortality and diabetes datasets using the reporting year.
- Retained years available in both datasets for comparison.

### 4. Exploratory Data Analysis and Visualisation
Created three visualisations using Matplotlib:
- Mortality rate trends in Myanmar.
- Diabetes prevalence trends in Myanmar.
- A comparison of yearly mortality and diabetes indicator averages.

### 5. Correlation Analysis
Calculated the Pearson correlation coefficient between the yearly aggregated mortality and diabetes values.

The analysis produced a correlation coefficient of **-0.596**, indicating a moderate negative linear association between the two aggregated variables in the merged dataset.

This finding describes an association in the selected data and does not establish a causal relationship.

## Visualisations

### Mortality Rate Trends
![Mortality Rate Trends](Mortality_Rate.png)

### Diabetes Prevalence Trends
![Diabetes Prevalence Trends](Diabetes_Trend.png)

### Mortality and Diabetes Comparison
![Mortality vs Diabetes](Mortality_Vs_Diabetes.png)

## Key Findings

- The analysis provides an overview of changes in mortality-related indicators and diabetes prevalence in Myanmar over time.
- The correlation analysis returned a coefficient of -0.596 between the yearly aggregated values.
- Visualisations help communicate the trends and the observed relationship between the selected indicators.

## Technologies Used

- **Python** – Programming language
- **Pandas** – Data cleaning, filtering, grouping and aggregation
- **Matplotlib** – Data visualisation
- **Jupyter Notebook / Python** – Data analysis environment

## Repository Structure

```text
MortalityRate-Diabetes/
│
├── README.md
├── analyze_py.py
├── health_indicators_mmr.csv
├── Diabetes_Trend.png
├── Mortality_Rate.png
└── Mortality_Vs_Diabetes.png
```

## How to Run the Project

1. Clone the repository:

   ```bash
   git clone https://github.com/Mulan20/MortalityRate-Diabetes.git
   ```

2. Navigate to the project directory:

   ```bash
   cd MortalityRate-Diabetes
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the analysis:

   ```bash
   python analyze_py.py
   ```

## Skills Demonstrated

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Data filtering and aggregation
- Statistical correlation analysis
- Data visualisation
- Python programming
- Interpretation of public health indicators

## Data Source

World Health Organization (WHO).

Please refer to the original WHO dataset documentation for indicator definitions, units, and reporting methodology.
