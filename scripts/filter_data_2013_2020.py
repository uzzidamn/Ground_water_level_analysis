import pandas as pd
import os

# Get project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load the raw CSV
input_file = os.path.join(project_root, 'data', 'raw', 'water-level-with-rainfall-and-temperature-quarterly.csv')
df = pd.read_csv(input_file)

print(f"Original dataset: {len(df):,} records")
print(f"Year range: {df['year'].min()} - {df['year'].max()}")
print(f"Years present: {sorted(df['year'].unique())}")

# Filter data between 2013 and 2020 (inclusive)
df_filtered = df[(df['year'] >= 2013) & (df['year'] <= 2020)]

print(f"\nFiltered dataset (2013-2020): {len(df_filtered):,} records")
print(f"Year range: {df_filtered['year'].min()} - {df_filtered['year'].max()}")
print(f"Years present: {sorted(df_filtered['year'].unique())}")

# Save to a temporary file first (original file is open)
output_file = os.path.join(project_root, 'data', 'raw', 'water-level-with-rainfall-and-temperature-quarterly_2013-2020.csv')
df_filtered.to_csv(output_file, index=False)
print(f"\n✓ Filtered CSV saved successfully!")
print(f"✓ File: {output_file}")
print(f"\n⚠ Please close the original CSV file in VS Code")
print(f"⚠ Then rename this file to replace the original, or I can do it after you close the file")
