# Mall customer Segmentation

## Project Overview
K-means clustering project to segment mall customers
based on Annual Income, Age and Spending Score.

## Dataset
Mall Customer Segmentation Dataset from Kaggle
200 customers, 5 features

## Project Structure

```
mall-customer-segmentation
├─ README.md
├─ data
│  └─ Mall_Customers.csv
├─ outputs
│  ├─ plots
│  │  ├─ age_vs_annual_income.png
│  │  ├─ age_vs_spending_cluster.png
│  │  ├─ elbow_curve.png
│  │  ├─ income_vs_spending_cluster.png
│  │  └─ number_of_customers_per_cluster.png
│  └─ results
│     ├─ clustered_centruiods.csv
│     ├─ customers_scaled_data.csv
│     ├─ customers_unscaled_clusterd_data.csv
│     └─ customers_unscaled_data.csv
└─ scripts
   ├─ 01_data_exploration.py
   ├─ 02_data_preprocessing.py
   ├─ 03_elbow_method.py
   ├─ 04_kmean_model.py
   └─ 05_visualization.py

```
## Steps
1. Data Exploration
2. Data preprocessing
3. Elbow Curve Method
4. K-Means model
5. Visualization

## Key Findings
-Identified 5 distinct customer segments

## Tools
-Python
-Pandas
-Numpy
-Matplotlib, Seaborn

## How to Run
- Clone the Repository
- Install all dependancies
- Run the scripts 01 to 06 
