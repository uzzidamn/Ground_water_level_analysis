import pandas as pd
import numpy as np
from datetime import datetime
import os

# Get project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Read the datasets
print("Reading water level data...")
water_level_df = pd.read_csv(os.path.join(project_root, 'data', 'raw', 'cgwb-changes-in-depth-to-water-level-quarterly (1).csv'))

print("Reading rainfall data...")
rainfall_df = pd.read_csv(os.path.join(project_root, 'data', 'raw', 'daily-rainfall-data-district-level-monthly.csv'))

# Filter rainfall data for 2013-2023
rainfall_df['date'] = pd.to_datetime(rainfall_df['date'], format='%Y-%m')
rainfall_df = rainfall_df[(rainfall_df['date'].dt.year >= 2013) & (rainfall_df['date'].dt.year <= 2023)]

# Add quarter column to rainfall data
# Q1: Jan-Mar (months 1,2,3), Q2: Apr-Jun (4,5,6), Q3: Jul-Sep (7,8,9), Q4: Oct-Dec (10,11,12)
rainfall_df['quarter'] = rainfall_df['date'].dt.quarter
rainfall_df['year'] = rainfall_df['date'].dt.year

print(f"Rainfall data shape after filtering: {rainfall_df.shape}")
print(f"Water level data shape: {water_level_df.shape}")

# Get unique districts in water level data
water_level_districts = water_level_df[['district_name', 'state_name']].drop_duplicates()
print(f"\nUnique districts in water level data: {len(water_level_districts)}")

# Calculate quarterly rainfall averages
# Group by district, state, year, quarter and calculate mean of 'actual' rainfall
print("\nCalculating quarterly rainfall averages...")
quarterly_rainfall = rainfall_df.groupby(
    ['district_name', 'state_name', 'year', 'quarter']
)['actual'].mean().reset_index()
quarterly_rainfall.rename(columns={'actual': 'quarterly_rainfall'}, inplace=True)

print(f"Quarterly rainfall data shape: {quarterly_rainfall.shape}")

# Merge with water level data
print("\nMerging datasets...")
merged_df = water_level_df.merge(
    quarterly_rainfall,
    on=['district_name', 'state_name', 'year', 'quarter'],
    how='left'
)

# Fill NaN values (districts not in rainfall data) with 0
merged_df['quarterly_rainfall'] = merged_df['quarterly_rainfall'].fillna(0)

# Round quarterly rainfall to 2 decimal places
merged_df['quarterly_rainfall'] = merged_df['quarterly_rainfall'].round(2)

# Reorder columns to put quarterly_rainfall after record_count
columns = list(merged_df.columns)
columns.remove('quarterly_rainfall')
columns.append('quarterly_rainfall')
merged_df = merged_df[columns]

print(f"\nMerged data shape: {merged_df.shape}")
print(f"\nNumber of records with rainfall data (>0): {(merged_df['quarterly_rainfall'] > 0).sum()}")
print(f"Number of records with no rainfall data (=0): {(merged_df['quarterly_rainfall'] == 0).sum()}")

# Save to new CSV file
output_file = os.path.join(project_root, 'data', 'raw', 'water-level-with-quarterly-rainfall.csv')
merged_df.to_csv(output_file, index=False)
print(f"\nNew CSV file created: {output_file}")

# Display sample statistics
print("\n=== Sample Data ===")
print("\nFirst 5 rows:")
print(merged_df.head())
print("\nSample with rainfall data:")
print(merged_df[merged_df['quarterly_rainfall'] > 0][['district_name', 'state_name', 'year', 'quarter', 'quarterly_rainfall']].head())
print("\nSample with no rainfall data (=0):")
print(merged_df[merged_df['quarterly_rainfall'] == 0][['district_name', 'state_name', 'year', 'quarter', 'quarterly_rainfall']].head())

# Show statistics by district
print("\n=== District-wise Statistics ===")
district_stats = merged_df.groupby('district_name').agg({
    'quarterly_rainfall': ['count', 'mean', 'min', 'max']
}).round(2)
print(district_stats.head(10))

print("\n=== Processing Complete ===")
