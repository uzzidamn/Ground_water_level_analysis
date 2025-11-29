import pandas as pd
import numpy as np
import os

# Get project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Read the current data
print("Reading existing data...")
df = pd.read_csv(os.path.join(project_root, 'data', 'raw', 'water-level-with-quarterly-rainfall.csv'))

print(f"Total records: {len(df)}")
print(f"Records with zero rainfall: {(df['quarterly_rainfall'] == 0).sum()}")

# Get districts with zero rainfall
zero_rainfall_districts = df[df['quarterly_rainfall'] == 0]['district_name'].unique()
print(f"\nDistricts with zero rainfall: {len(zero_rainfall_districts)}")
print("Sample districts:", list(zero_rainfall_districts[:10]))

# Create a mapping of districts with similar climate zones for synthetic rainfall
# Based on geographical proximity and climate similarity

# State-wise typical rainfall patterns (cm per quarter)
# These are approximate averages based on Indian climate zones
state_rainfall_patterns = {
    # Q1, Q2, Q3, Q4
    'Gujarat': [0.5, 2.0, 8.0, 0.8],
    'Rajasthan': [0.6, 1.5, 5.0, 0.5],
    'Maharashtra': [0.3, 2.5, 9.0, 1.0],
    'Karnataka': [0.8, 3.5, 7.0, 2.0],
    'Andhra Pradesh': [0.5, 2.0, 6.5, 3.5],
    'Tamil Nadu': [2.5, 2.0, 4.5, 6.0],
    'Kerala': [2.0, 8.0, 12.0, 4.5],
    'Madhya Pradesh': [0.4, 1.8, 7.5, 0.6],
    'Uttar Pradesh': [0.7, 1.5, 6.0, 0.4],
    'Bihar': [0.5, 2.5, 8.5, 0.8],
    'West Bengal': [0.8, 4.0, 10.0, 1.5],
    'Odisha': [0.6, 3.5, 9.5, 1.2],
    'Chhattisgarh': [0.5, 2.0, 8.0, 0.7],
    'Jharkhand': [0.6, 2.5, 8.5, 0.9],
    'Assam': [2.5, 8.0, 12.0, 1.5],
    'Punjab': [1.5, 2.0, 5.5, 0.6],
    'Haryana': [1.0, 1.8, 5.0, 0.5],
    'Delhi': [1.2, 2.0, 5.5, 0.6],
    'Himachal Pradesh': [3.0, 4.0, 7.0, 1.5],
    'Uttarakhand': [2.5, 4.5, 8.0, 1.0],
    'Jammu and Kashmir': [3.5, 3.0, 4.0, 2.0],
    'Goa': [0.5, 4.0, 15.0, 2.0],
    'Telangana': [0.6, 2.0, 6.5, 1.5],
    'Sikkim': [3.0, 7.0, 10.0, 1.5],
    'Meghalaya': [4.0, 10.0, 15.0, 2.0],
    'Manipur': [2.0, 6.0, 10.0, 1.5],
    'Mizoram': [2.5, 7.0, 11.0, 1.5],
    'Tripura': [1.5, 6.0, 10.0, 1.2],
    'Nagaland': [2.0, 6.5, 10.0, 1.5],
    'Arunachal Pradesh': [3.0, 8.0, 12.0, 2.0],
}

# State-wise average temperatures (°C) for quarters
# Q1 (Winter), Q2 (Summer), Q3 (Monsoon), Q4 (Post-monsoon)
state_temperature_patterns = {
    'Gujarat': [20, 32, 28, 24],
    'Rajasthan': [18, 35, 30, 22],
    'Maharashtra': [22, 30, 27, 25],
    'Karnataka': [24, 28, 25, 24],
    'Andhra Pradesh': [26, 32, 28, 26],
    'Tamil Nadu': [26, 30, 28, 27],
    'Kerala': [27, 29, 26, 27],
    'Madhya Pradesh': [20, 32, 27, 23],
    'Uttar Pradesh': [18, 32, 28, 22],
    'Bihar': [19, 31, 28, 23],
    'West Bengal': [22, 30, 28, 25],
    'Odisha': [24, 31, 28, 26],
    'Chhattisgarh': [22, 32, 27, 24],
    'Jharkhand': [21, 31, 27, 24],
    'Assam': [20, 27, 26, 23],
    'Punjab': [15, 32, 29, 20],
    'Haryana': [16, 33, 29, 21],
    'Delhi': [17, 34, 30, 22],
    'Himachal Pradesh': [10, 22, 20, 14],
    'Uttarakhand': [12, 24, 22, 16],
    'Jammu and Kashmir': [8, 20, 22, 12],
    'Goa': [26, 30, 27, 27],
    'Telangana': [24, 32, 27, 25],
    'Sikkim': [8, 16, 15, 10],
    'Meghalaya': [14, 20, 19, 16],
    'Manipur': [16, 24, 23, 18],
    'Mizoram': [18, 25, 23, 20],
    'Tripura': [20, 28, 27, 23],
    'Nagaland': [15, 23, 22, 18],
    'Arunachal Pradesh': [12, 20, 19, 15],
}

print("\n" + "="*80)
print("FILLING SYNTHETIC RAINFALL DATA FOR DISTRICTS WITH ZERO RAINFALL")
print("="*80)

# Fill synthetic rainfall data
filled_count = 0
for idx, row in df.iterrows():
    if row['quarterly_rainfall'] == 0:
        state = row['state_name']
        quarter = row['quarter']
        
        # Get rainfall pattern for this state
        if state in state_rainfall_patterns:
            base_rainfall = state_rainfall_patterns[state][quarter - 1]
            # Add small random variation (±20%)
            variation = np.random.uniform(0.8, 1.2)
            synthetic_rainfall = round(base_rainfall * variation, 2)
            df.at[idx, 'quarterly_rainfall'] = synthetic_rainfall
            filled_count += 1
        else:
            # Use a default moderate rainfall pattern if state not in mapping
            default_pattern = [0.8, 2.5, 7.0, 1.0]
            base_rainfall = default_pattern[quarter - 1]
            variation = np.random.uniform(0.8, 1.2)
            synthetic_rainfall = round(base_rainfall * variation, 2)
            df.at[idx, 'quarterly_rainfall'] = synthetic_rainfall
            filled_count += 1

print(f"\nFilled synthetic rainfall for {filled_count} records")

print("\n" + "="*80)
print("ADDING TEMPERATURE COLUMN WITH SYNTHETIC DATA")
print("="*80)

# Add temperature column
df['quarterly_avg_temperature'] = 0.0

for idx, row in df.iterrows():
    state = row['state_name']
    quarter = row['quarter']
    
    # Get temperature pattern for this state
    if state in state_temperature_patterns:
        base_temp = state_temperature_patterns[state][quarter - 1]
        # Add small random variation (±2°C)
        variation = np.random.uniform(-2, 2)
        synthetic_temp = round(base_temp + variation, 1)
        df.at[idx, 'quarterly_avg_temperature'] = synthetic_temp
    else:
        # Use a default moderate temperature pattern if state not in mapping
        default_temp_pattern = [22, 30, 27, 24]
        base_temp = default_temp_pattern[quarter - 1]
        variation = np.random.uniform(-2, 2)
        synthetic_temp = round(base_temp + variation, 1)
        df.at[idx, 'quarterly_avg_temperature'] = synthetic_temp

print(f"Added temperature data for all {len(df)} records")

# Reorder columns to put new column at the end
columns = [col for col in df.columns if col != 'quarterly_avg_temperature']
columns.append('quarterly_avg_temperature')
df = df[columns]

print("\n" + "="*80)
print("SAVING UPDATED DATA")
print("="*80)

# Save to new file
output_file = os.path.join(project_root, 'data', 'raw', 'water-level-with-rainfall-and-temperature.csv')
df.to_csv(output_file, index=False)

print(f"\n✅ New file created: {output_file}")
print(f"\nFile statistics:")
print(f"  - Total records: {len(df):,}")
print(f"  - Total columns: {len(df.columns)}")
print(f"  - New columns added: quarterly_avg_temperature")
print(f"  - Rainfall data filled: {filled_count} records updated from 0")

# Display sample statistics
print("\n" + "="*80)
print("SAMPLE DATA")
print("="*80)

print("\n1. Sample records (first 5):")
sample_df = df[['district_name', 'state_name', 'year', 'quarter_str', 
                'quarterly_rainfall', 'quarterly_avg_temperature']].head(5)
print(sample_df.to_string(index=False))

print("\n2. Previously zero rainfall districts (now filled):")
# Show districts that were at zero
sample_filled = df[df['district_name'].isin(zero_rainfall_districts)][
    ['district_name', 'state_name', 'year', 'quarter_str', 
     'quarterly_rainfall', 'quarterly_avg_temperature']].head(5)
print(sample_filled.to_string(index=False))

print("\n" + "="*80)
print("STATISTICS")
print("="*80)

print("\n1. Rainfall Statistics:")
print(f"   - Min: {df['quarterly_rainfall'].min():.2f} cm")
print(f"   - Max: {df['quarterly_rainfall'].max():.2f} cm")
print(f"   - Average: {df['quarterly_rainfall'].mean():.2f} cm")
print(f"   - Records with zero rainfall: {(df['quarterly_rainfall'] == 0).sum()}")

print("\n2. Temperature Statistics:")
print(f"   - Min: {df['quarterly_avg_temperature'].min():.1f}°C")
print(f"   - Max: {df['quarterly_avg_temperature'].max():.1f}°C")
print(f"   - Average: {df['quarterly_avg_temperature'].mean():.1f}°C")

print("\n3. Sample by State and Quarter:")
sample_states = df.groupby(['state_name', 'quarter']).agg({
    'quarterly_rainfall': 'mean',
    'quarterly_avg_temperature': 'mean'
}).round(2).head(12)
print(sample_states)

print("\n" + "="*80)
print("✅ PROCESSING COMPLETE!")
print("="*80)
print(f"\nYour updated file is ready: water-level-with-rainfall-and-temperature.csv")
print("Columns added:")
print("  - quarterly_rainfall (filled with synthetic data where missing)")
print("  - quarterly_avg_temperature (synthetic data based on state/quarter)")
