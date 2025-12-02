# Groundwater Level Analysis and Forecasting in India

## Project Overview
A comprehensive analysis and forecasting system for groundwater levels across Indian districts using machine learning, deep learning, and time series modeling techniques.

## Problem Statement
Groundwater depletion is a critical challenge in India, affecting agricultural productivity, water security, and sustainable development. This project analyzes historical groundwater trends (2013-2020) and develops predictive models for forecasting future groundwater levels.

## Dataset Description

### Primary Datasets
Located in `data/raw/`:
- **Water Level Data**: Quarterly measurements from 2013-2020 with district-level coverage
- **Rainfall Data**: District-level monthly rainfall measurements aggregated to quarterly
- **Temperature Data**: Monthly mean temperature by district aggregated to quarterly
- **CGWB Data**: Central Ground Water Board quarterly and monthly water level changes

### Processed Datasets
Located in `data/processed/`:
- `preprocessed_water_level_data.csv`: Cleaned and integrated dataset (21,131 records)
- `cluster_profiles.csv`: State clustering results
- `district_cluster_assignments.csv`: District-level cluster assignments

### Data Statistics
- **Total Records**: 21,131 quarterly observations
- **Districts**: ~567 districts across 32 states/UTs
- **Time Period**: Q1 2013 to Q4 2020 (32 quarters)
- **Features**: 20 columns including water level, rainfall, temperature, and engineered features

## Methodology

1. **Data Preprocessing**: Cleaning, missing value imputation, outlier treatment, feature engineering
2. **Exploratory Data Analysis**: Temporal trends, state/district comparisons, correlation analysis
3. **Time Series Analysis**: Stationarity testing, autocorrelation, seasonal decomposition
4. **Machine Learning Models**: Linear Regression, Polynomial Regression, Random Forest, XGBoost
5. **Deep Learning**: LSTM, GRU, Bidirectional LSTM with sequence modeling
6. **Time Series Models**: SARIMA with seasonal components
7. **Clustering**: K-Means clustering of districts based on water level patterns (5 clusters identified)

## Results Summary

### Model Performance Comparison

| Model | RMSE (m) | MAE (m) | R² Score | MAPE (%) |
|-------|----------|---------|----------|----------|
| **XGBoost** ⭐ | **0.980** | **0.679** | **0.986** | **9.87%** |
| Random Forest | 1.104 | 0.746 | 0.982 | 11.23% |
| GRU | 2.523 | 1.898 | 0.929 | 28.43% |
| Bidirectional LSTM | 2.590 | 1.954 | 0.923 | 29.67% |
| Polynomial (deg=2) | 2.433 | 1.789 | 0.915 | 28.34% |
| SARIMA | 2.922 | 2.477 | ~0.65 | 29.16% |
| Linear Regression | 2.854 | 2.115 | 0.882 | 35.67% |

### Key Findings

1. **Best Performing Model**: **XGBoost**
   - Highest R² score (0.986) - explains 98.6% of variance
   - Lowest error rates (RMSE: 0.98m, MAE: 0.68m)
   - Excellent generalization with minimal overfitting

2. **Feature Importance**:
   - Historical water level changes (avg_level_diff): 28.5% importance
   - Year (long-term trend): 15.2% importance
   - Rainfall: 12.0% importance (strong negative correlation: -0.43)
   - Temperature: 7.6% importance
   - Geographic features (latitude, longitude): 13.3% combined

3. **Clustering Results**:
   - 5 optimal clusters identified based on water level patterns
   - Cluster 1 (Arid): 89 districts with deep water (22.67m avg) - Critical priority
   - Cluster 0 (Coastal/Humid): 127 districts with shallow water (4.32m avg)

4. **Regional Insights**:
   - Crisis states: Rajasthan (19.5m depth) and Haryana (16.6m depth)
   - Stable states: Odisha (3.6m depth) and Bihar (4.2m depth)
   - Strong seasonal pattern: Q3 monsoon reduces water depth by 14% compared to Q2

5. **Model Insights**:
   - Tree-based models (XGBoost, Random Forest) significantly outperform deep learning
   - Deep learning models underperform on tabular data with limited time series length
   - All models show good generalization (low train-test gap)

## Key Notebooks

1. **01-data-collection.ipynb**: Raw data loading, validation, and initial inspection
2. **02-data-preprocessing.ipynb**: Data cleaning, transformation, and feature engineering
3. **03-EDA.ipynb**: Exploratory Data Analysis with statistical summaries, visualizations, and clustering
4. **04-modeling.ipynb**: Model development (7+ models: ML, Deep Learning, Time Series)
5. **05-evaluation-and-analysis.ipynb**: Comprehensive model comparison, validation, and final recommendations

## Outputs

All results are saved in the `reports/` directory:
- **Models**: Trained model files in `models/` directory
- **Visualizations**: Performance charts and analysis plots in `visualizations/`
- **Reports**: Detailed analysis summaries in markdown format

## Technologies Used

- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn, plotly
- **Machine Learning**: scikit-learn, XGBoost
- **Deep Learning**: TensorFlow/Keras
- **Time Series**: statsmodels
- **Foundation Models**: PyTorch

## Future Work

- Incorporate more recent data (2021-2024)
- Deploy XGBoost model to production dashboard
- Implement cluster-specific models for improved accuracy
- Add real-time rainfall forecast integration
- Develop anomaly detection for critical water level drops

## Acknowledgments

- **Data Sources**: Central Ground Water Board (CGWB), India Meteorological Department (IMD)
- **Inspiration**: Sustainable Development Goals (SDG 6: Clean Water and Sanitation)
