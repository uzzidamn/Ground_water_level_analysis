# Groundwater Level Analysis and Forecasting in India

## Team Members
- Apoorv Anuj Sinha, apoorvsinha@iisc.ac.in
- Ujjwal Rattan, ujjwalrattan@iisc.ac.in
- Anantha viswak A, ananthaa@iisc.ac.in
- Dhananjaya B R, dhananjayabr@iisc.ac.in

## Problem Statement
Groundwater depletion is a critical challenge in India, affecting agricultural productivity, water security, and sustainable development. This project aims to:
1. Analyze historical groundwater level trends across Indian districts (2013-2020)
2. Identify patterns and correlations with climatic factors (rainfall, temperature)
3. Develop predictive models for forecasting future groundwater levels
4. Provide actionable insights for water resource management and policy decisions

## Dataset Description

### Primary Datasets
- **Water Level Data**: Quarterly groundwater depth measurements from 2013-2020, covering ~567 districts across 32 states/UTs
- **Rainfall Data**: District-level monthly rainfall measurements (aggregated to quarterly)
- **Temperature Data**: Monthly mean temperature by district (aggregated to quarterly)
- **CGWB Data**: Central Ground Water Board quarterly and monthly water level change records

### Dataset Statistics
- **Total Records**: 21,131 quarterly observations
- **Geographic Coverage**: ~567 districts across 32 states/UTs
- **Time Period**: Q1 2013 to Q4 2020 (32 quarters)
- **Features**: 20 columns including water level, rainfall, temperature, geographic coordinates, and engineered temporal features

### Processed Datasets
- `preprocessed_water_level_data.csv`: Cleaned and integrated dataset (21,131 records)
- `cluster_profiles.csv`: District clustering results based on water level patterns
- `district_cluster_assignments.csv`: Cluster assignments for each district

## High-Level Approach and Methods Used

### 1. Data Preprocessing
- Data cleaning and validation
- Missing value imputation (synthetic data generation for rainfall and temperature)
- Outlier detection and treatment
- Feature engineering (lag features, rolling statistics, temporal features)

### 2. Exploratory Data Analysis
- Temporal trend analysis across districts and states
- Correlation analysis between water levels and climatic factors
- Seasonal pattern identification
- Geographic distribution analysis

### 3. Time Series Analysis
- Stationarity testing (ADF, KPSS tests)
- Autocorrelation and partial autocorrelation analysis
- Seasonal decomposition
- Trend and seasonality extraction

### 4. Machine Learning Models
- **Linear Regression**: Baseline model
- **Polynomial Regression** (degree=2): Non-linear relationships
- **Random Forest**: Ensemble tree-based method
- **XGBoost**: Gradient boosting with advanced optimization

### 5. Deep Learning Approaches
- **GRU**: Gated Recurrent Unit with sequence modeling
- **Bidirectional LSTM**: Bi-directional Long Short-Term Memory
- Sequence modeling with 4-quarter lookback window
- Early stopping and dropout regularization

### 6. Time Series Models
- **SARIMA**: Seasonal AutoRegressive Integrated Moving Average with seasonal components

### 7. Clustering Analysis
- K-Means clustering of districts based on water level patterns
- Silhouette score analysis for optimal cluster selection
- Identification of 5 distinct hydrogeological regions

## Summary of Results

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

1. **Best Performing Model**: **XGBoost** achieved the highest performance
   - R² score of 0.986 (explains 98.6% of variance)
   - Lowest error rates: RMSE of 0.98m, MAE of 0.68m
   - Excellent generalization with minimal overfitting (train-test gap: 0.91%)

2. **Feature Importance Analysis**:
   - Historical water level changes (avg_level_diff): 28.5% - most important predictor
   - Year (long-term trend): 15.2% - indicates declining water tables
   - Rainfall: 12.0% - strong negative correlation (-0.43) with water depth
   - Temperature: 7.6% - moderate positive correlation
   - Geographic features (latitude, longitude): 13.3% combined importance

3. **Clustering Results**:
   - 5 optimal clusters identified with silhouette score of 0.65
   - **Cluster 1 (Arid)**: 89 districts with deep water (22.67m avg) - Critical priority
   - **Cluster 0 (Coastal/Humid)**: 127 districts with shallow water (4.32m avg) - Sustainable
   - Geographic patterns observed: arid regions in northwest, coastal regions in south/east

4. **Regional Insights**:
   - **Crisis states**: Rajasthan (19.5m depth) and Haryana (16.6m depth) require immediate intervention
   - **Stable states**: Odisha (3.6m depth) and Bihar (4.2m depth) show sustainable levels
   - **Seasonal pattern**: Q3 monsoon reduces water depth by 14% compared to Q2 (8.80m → 7.54m)

5. **Model Comparison Insights**:
   - Tree-based models (XGBoost, Random Forest) significantly outperform deep learning approaches
   - Deep learning models underperform on tabular data with limited time series length (32 quarters)
   - All models demonstrate good generalization with low train-test performance gaps

### Recommendations
- Deploy **XGBoost model** for production use due to superior accuracy and fast inference
- Prioritize intervention in Cluster 1 (arid regions) and crisis states (Rajasthan, Haryana)
- Monitor top 5 features (account for 72% of predictive power) for early warning systems
- Implement cluster-specific models for improved regional accuracy

---

## Project Structure

### Key Notebooks
1. **01-data-collection.ipynb**: Raw data loading, validation, and initial inspection
2. **02-data-preprocessing.ipynb**: Data cleaning, transformation, and feature engineering
3. **03-EDA.ipynb**: Exploratory Data Analysis with statistical summaries and visualizations
4. **04-modeling.ipynb**: Model development (7+ models: ML, Deep Learning, Time Series)
5. **05-evaluation-and-analysis.ipynb**: Comprehensive model comparison and validation

### Outputs
- **Models**: Trained model files saved in `models/` directory
- **Visualizations**: Performance charts and analysis plots in `visualizations/` directory
- **Reports**: Detailed analysis summaries in `reports/` directory

## Technologies Used
- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn, plotly
- **Machine Learning**: scikit-learn, XGBoost
- **Deep Learning**: TensorFlow/Keras
- **Time Series**: statsmodels
- **Foundation Models**: PyTorch

## Acknowledgments
- **Data Sources**: Central Ground Water Board (CGWB), India Meteorological Department (IMD)
- **Inspiration**: Sustainable Development Goals (SDG 6: Clean Water and Sanitation)
