# Project Structure and File Organization

## 📊 Active CSV Files Referenced in Notebook 01

### Input File (Raw Data) - SINGLE SOURCE
| File | Location | Purpose | Records | Features |
|------|----------|---------|---------|----------|
| **water-level-with-rainfall-and-temperature-quarterly.csv** ⭐ | `data/raw/` | **Combined dataset** with water level, rainfall, and temperature (quarterly) | 21,074 | 31 columns |

**Columns Include:**
- Water level: `avg_currentlevel`, `avg_level_diff`, `quarterly_delta`
- Rainfall: `quarterly_rainfall_actual` (renamed to `quarterly_rainfall`)
- Temperature: `quarterly_avg_temperature_celsius` (renamed to `quarterly_avg_temperature`)
- Geographic: `state_name`, `district_name`, `basin`, `sub_basin`, `latitude`, `longitude`
- Temporal: `year`, `quarter`, `quarter_str`

### Old Input Files (Deprecated)
| File | Status | Location |
|------|--------|----------|
| cgwb-changes-in-depth-to-water-level-quarterly.csv | ❌ Replaced | `data/raw/` (kept for reference) |
| daily-rainfall-data-district-level-monthly.csv | ❌ Replaced | `data/raw/` (kept for reference) |
| district-wise-monthly-mean-temperature 1.csv | ❌ Replaced | `data/raw/` (kept for reference) |

### Output File (Processed Data)
| File | Location | Purpose | Records | Features |
|------|----------|---------|---------|----------|
| **preprocessed_water_level_data.csv** | `data/processed/` | Cleaned and feature-engineered dataset | 21,074 | 45+ features |

---

## 📁 Organized Folder Structure

```
DS project/
│
├── data/
│   ├── raw/                                    # Raw input data (never modify)
│   │   ├── water-level-with-rainfall-and-temperature-quarterly.csv ⭐ (ACTIVE - SINGLE SOURCE)
│   │   ├── cgwb-changes-in-depth-to-water-level-quarterly.csv (deprecated)
│   │   ├── daily-rainfall-data-district-level-monthly.csv (deprecated)
│   │   ├── district-wise-monthly-mean-temperature 1.csv (deprecated)
│   │   ├── cgwb-changes-in-depth-to-water-level-quarterly (1).csv (backup)
│   │   ├── cgwb-changes-in-depth-to-water-level-monthly-simple.csv (unused)
│   │   ├── water-level-with-quarterly-rainfall.csv (old version)
│   │   ├── water-level-with-rainfall-and-temperature.csv (old version)
│   │   └── district-wise-monthly-mean-temperature.xlsx (old version)
│   │
│   └── processed/                              # Processed/transformed data
│       ├── preprocessed_water_level_data.csv ⭐ (OUTPUT)
│       ├── district_cluster_assignments.csv
│       ├── cluster_profiles.csv
│       └── seasonal_cluster_assignments.csv
│
├── notebooks/                                  # Jupyter notebooks (analysis workflow)
│   ├── 01_data_preprocessing.ipynb ⭐
│   ├── 02_exploratory_data_analysis.ipynb
│   ├── 03_time_series_analysis.ipynb
│   ├── 04_machine_learning_models.ipynb
│   ├── 05_deep_learning_lstm_gru.ipynb
│   └── 06_clustering_analysis.ipynb
│
├── models/                                     # Trained models and scalers
│   ├── xgboost_water_level_model.pkl (Best model: R²=0.9861)
│   ├── best_deep_learning_model.h5 (GRU model)
│   ├── feature_scaler.pkl
│   ├── feature_names.pkl
│   ├── dl_feature_scaler.pkl
│   └── dl_target_scaler.pkl
│
├── visualizations/                             # All plots and charts
│   ├── model_comparison.png
│   ├── feature_importance_xgb.png
│   ├── seasonal_decomposition_water_level.png
│   ├── correlation_matrix.png
│   ├── clusters_pca.png
│   ├── deep_learning_comparison.png
│   └── [35+ other visualization files]
│
├── reports/                                    # Analysis reports and documentation
│   ├── COMPREHENSIVE_ANALYSIS_SUMMARY.md
│   ├── EXECUTIVE_SUMMARY_TABLES.md
│   ├── FINAL_DATASET_DOCUMENTATION.md
│   ├── README_FINAL.md
│   ├── NOTEBOOK_EXECUTION_SUMMARY.md
│   ├── PROCESSING_SUMMARY.md
│   └── TASK_COMPLETION_SUMMARY.md
│
├── scripts/                                    # Utility Python scripts
│   ├── run_all_notebooks.py
│   ├── run_all_notebooks_guide.py
│   ├── notebook_execution_guide.py
│   ├── validation_report.py
│   ├── verify_updated_data.py
│   ├── process_rainfall_data.py
│   └── add_synthetic_data.py
│
└── PROJECT_STRUCTURE.md                        # This file

```

---

## 🔄 Data Flow Pipeline (Simplified - Single Source)

```
[Single Raw Data Source]
        ↓
┌───────────────────────────────────────────────┐
│ 01_data_preprocessing.ipynb                   │
│                                               │
│ INPUT (SINGLE FILE):                          │
│  ✅ water-level-with-rainfall-and-           │
│     temperature-quarterly.csv                 │
│     (Already merged at quarterly level!)     │
│                                               │
│ PROCESSING:                                   │
│  • Rename columns for consistency            │
│  • Handle missing values                     │
│  • Feature engineering (interactions, lags)  │
│  • Outlier detection and treatment           │
│                                               │
│ OUTPUT:                                       │
│  • preprocessed_water_level_data.csv         │
│    (21,074 records × 45+ features)           │
└───────────────────────────────────────────────┘
        ↓
┌───────────────────────────────────────────────┐
│ 02-07: Analysis Notebooks                    │
│  • EDA, Time Series, ML, DL, Clustering,     │
│    Foundation Models (TSFM)                  │
└───────────────────────────────────────────────┘
        ↓
[Models, Visualizations, Reports]
```

**Advantages of Single Source:**
- ✅ No need to load/merge 3 separate files
- ✅ Data already aligned at quarterly level
- ✅ Reduced processing time
- ✅ Fewer potential merge errors
- ✅ Single source of truth

---

## 📋 File Status Legend

- ⭐ **ACTIVE** - Currently used in notebooks
- 🔄 **PROCESSED** - Generated by notebooks
- 📦 **BACKUP** - Old version kept for reference
- ❌ **UNUSED** - Not currently referenced

---

## 🚀 Quick Start Guide

### To Run the Complete Analysis:

1. **Navigate to project directory**:
   ```bash
   cd "/Users/Ujjwal/Documents/DS Project/DS project_AS"
   ```
   (Or use your actual project path)

2. **Ensure raw data files are in place**:
   - Check `data/raw/` folder contains the 3 active CSV files

3. **Run notebooks in sequence**:
   ```bash
   # Option 1: Run all notebooks
   python scripts/run_all_notebooks.py
   
   # Option 2: Open in Jupyter and run manually
   jupyter notebook notebooks/01_data_preprocessing.ipynb
   ```

4. **Check outputs**:
   - Processed data: `data/processed/preprocessed_water_level_data.csv`
   - Models: `models/` folder
   - Visualizations: `visualizations/` folder
   - Reports: `reports/` folder

---

## 📊 Key Statistics

| Metric | Value |
|--------|-------|
| **Total Project Files** | 90+ files |
| **Notebooks** | 6 |
| **Raw Data Files (Active)** | 3 CSV files |
| **Processed Data Files** | 4 CSV files |
| **Trained Models** | 6 files |
| **Visualizations** | 40+ PNG/HTML files |
| **Reports** | 7 markdown files |
| **Scripts** | 7 Python files |

---

## 🔧 Maintenance Notes

### When Adding New Data:
1. Place raw files in `data/raw/`
2. Update notebook 01 to load new data
3. Re-run all notebooks in sequence
4. Check `data/processed/` for updated outputs

### When Modifying Code:
1. Edit notebooks in `notebooks/` folder
2. Test changes sequentially
3. Update documentation in `reports/`
4. Commit changes with descriptive messages

### File Naming Conventions:
- Raw data: `source-description-granularity.csv`
- Processed data: `descriptive_name.csv`
- Models: `model_type_purpose.pkl/.h5`
- Visualizations: `chart_type_subject.png`
- Reports: `ALL_CAPS_DESCRIPTION.md`

---

## 📞 Support

For questions about:
- **Data sources**: Check CGWB and IMD documentation
- **Model performance**: See `EXECUTIVE_SUMMARY_TABLES.md`
- **Complete analysis**: See `COMPREHENSIVE_ANALYSIS_SUMMARY.md`
- **Execution**: See `NOTEBOOK_EXECUTION_SUMMARY.md`

---

**Last Updated**: November 28, 2025  
**Structure Version**: 1.0  
**Total Storage**: ~500 MB (including all outputs)
