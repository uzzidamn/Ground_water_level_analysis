# Water Level with Quarterly Rainfall Data - Processing Summary

## Overview
A new CSV file has been created that combines groundwater level data with quarterly rainfall information.

## Files Processed
1. **Input File 1**: `cgwb-changes-in-depth-to-water-level-quarterly (1).csv`
   - Contains quarterly groundwater level measurements
   - 21,131 records across 567 unique districts
   
2. **Input File 2**: `daily-rainfall-data-district-level-monthly.csv`
   - Contains monthly rainfall data at district level
   - Filtered to years 2013-2023 (82,896 records after filtering)

3. **Output File**: `water-level-with-quarterly-rainfall.csv`
   - Combined dataset with quarterly rainfall column added
   - 21,131 records with 19 columns

## Processing Steps

### 1. Data Loading and Filtering
- Loaded both CSV files
- Filtered rainfall data to include only years 2013-2023

### 2. Quarter Calculation
Rainfall data was organized into quarters based on months:
- **Q1 (Quarter 1)**: January, February, March
- **Q2 (Quarter 2)**: April, May, June
- **Q3 (Quarter 3)**: July, August, September
- **Q4 (Quarter 4)**: October, November, December

### 3. Quarterly Rainfall Calculation
- For each district, state, year, and quarter combination:
  - Calculated the **average** of monthly rainfall values
  - Example: Q1 2013 rainfall = average of Jan 2013, Feb 2013, Mar 2013 rainfall

### 4. Data Merging
- Merged water level data with quarterly rainfall based on:
  - District name
  - State name
  - Year
  - Quarter

### 5. Handling Missing Data
- Districts in water level data but NOT in rainfall data → `quarterly_rainfall = 0`
- This follows the requirement: "For the district we don't have in daily-rainfall-data-district-level-monthly...put 0 as value"

## Results Summary

### Data Coverage
- **Total records**: 21,131
- **Records with rainfall data (>0)**: 19,459 (92.1%)
- **Records with no rainfall data (=0)**: 1,672 (7.9%)

### Examples

#### Districts WITH rainfall data:
| District  | State     | Year | Quarter | Quarterly Rainfall (cm) |
|-----------|-----------|------|---------|-------------------------|
| Adilabad  | Telangana | 2013 | Q1      | 0.59                    |
| Adilabad  | Telangana | 2013 | Q2      | 4.49                    |
| Adilabad  | Telangana | 2013 | Q3      | 12.32                   |
| Agra      | UP        | 2013 | Q3      | 6.51                    |

#### Districts WITHOUT rainfall data (set to 0):
| District  | State   | Year | Quarter | Quarterly Rainfall |
|-----------|---------|------|---------|--------------------|
| Ahmedabad | Gujarat | 2013 | Q1      | 0.0                |
| Ahmedabad | Gujarat | 2013 | Q2      | 0.0                |

### District-wise Statistics (Sample)
| District  | Count | Mean (cm) | Min (cm) | Max (cm) |
|-----------|-------|-----------|----------|----------|
| Adilabad  | 30    | 3.34      | 0.03     | 12.32    |
| Agra      | 29    | 1.70      | 0.02     | 8.20     |
| Ahmedabad | 62    | 0.00      | 0.00     | 0.00     |

## New Column Details

**Column Name**: `quarterly_rainfall`
**Position**: Last column in the CSV (column 19)
**Data Type**: Float, rounded to 2 decimal places
**Unit**: Centimeters (cm) - average monthly rainfall for the quarter
**Missing Value Treatment**: 0.0 (for districts not in rainfall dataset)

## File Locations

All files are located in: `C:\Users\SinhaAp\Downloads\`

- Input: `cgwb-changes-in-depth-to-water-level-quarterly (1).csv`
- Input: `daily-rainfall-data-district-level-monthly.csv`
- **Output**: `water-level-with-quarterly-rainfall.csv` ← **NEW FILE**
- Processing Script: `process_rainfall_data.py`

## Verification

You can verify the data by:
1. Opening the CSV file in Excel or any CSV viewer
2. Checking that the `quarterly_rainfall` column is present as the last column
3. Verifying specific districts like Adilabad have non-zero rainfall values
4. Confirming districts like Ahmedabad have 0.0 rainfall values (not in rainfall dataset)

## Notes

- The quarterly rainfall represents the **average monthly rainfall** for that quarter
- All rainfall values are in centimeters (cm)
- Zero values indicate the district was not present in the rainfall dataset, not that there was no rainfall
- Data years: 2013-2023 as requested
