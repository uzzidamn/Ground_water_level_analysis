import pandas as pd

# Load the output file
output_df = pd.read_csv('water-level-with-quarterly-rainfall.csv')

print('=' * 80)
print('VALIDATION REPORT: Water Level with Quarterly Rainfall')
print('=' * 80)

print('\n1. FILE INFORMATION:')
print(f'   - Total Records: {len(output_df):,}')
print(f'   - Total Columns: {len(output_df.columns)}')
print(f'   - New Column Added: quarterly_rainfall (last column)')

print('\n2. DATA COVERAGE:')
with_rain = (output_df['quarterly_rainfall'] > 0).sum()
without_rain = (output_df['quarterly_rainfall'] == 0).sum()
print(f'   - Records with rainfall data (>0): {with_rain:,} ({with_rain/len(output_df)*100:.1f}%)')
print(f'   - Records with no rainfall data (=0): {without_rain:,} ({without_rain/len(output_df)*100:.1f}%)')

print('\n3. SAMPLE DATA - Districts WITH Rainfall:')
sample_with_rain = output_df[output_df['quarterly_rainfall'] > 0][['district_name', 'state_name', 'year', 'quarter_str', 'quarterly_rainfall']].head(5)
for idx, row in sample_with_rain.iterrows():
    print(f'   {row["district_name"]:15} | {row["state_name"]:15} | {row["quarter_str"]:8} | Rainfall: {row["quarterly_rainfall"]:6.2f} cm')

print('\n4. SAMPLE DATA - Districts WITHOUT Rainfall (set to 0):')
sample_no_rain = output_df[output_df['quarterly_rainfall'] == 0][['district_name', 'state_name', 'year', 'quarter_str', 'quarterly_rainfall']].head(5)
for idx, row in sample_no_rain.iterrows():
    print(f'   {row["district_name"]:15} | {row["state_name"]:15} | {row["quarter_str"]:8} | Rainfall: {row["quarterly_rainfall"]:6.2f} cm')

print('\n5. YEAR RANGE:')
print(f'   - Minimum Year: {output_df["year"].min()}')
print(f'   - Maximum Year: {output_df["year"].max()}')

print('\n6. RAINFALL STATISTICS:')
print(f'   - Minimum: {output_df["quarterly_rainfall"].min():.2f} cm')
print(f'   - Maximum: {output_df["quarterly_rainfall"].max():.2f} cm')
print(f'   - Average (all): {output_df["quarterly_rainfall"].mean():.2f} cm')
avg_excl_zero = output_df[output_df['quarterly_rainfall'] > 0]['quarterly_rainfall'].mean()
print(f'   - Average (excluding zeros): {avg_excl_zero:.2f} cm')

print('\n7. TOP 10 DISTRICTS BY AVERAGE RAINFALL:')
top_districts = output_df[output_df['quarterly_rainfall'] > 0].groupby('district_name')['quarterly_rainfall'].mean().sort_values(ascending=False).head(10)
for district, avg_rain in top_districts.items():
    print(f'   {district:20} - {avg_rain:6.2f} cm')

print('\n' + '=' * 80)
print('Processing Complete! Output file: water-level-with-quarterly-rainfall.csv')
print('=' * 80)
