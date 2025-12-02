# Groundwater Level Analysis and Forecasting in India

## Project Overview
This project provides a comprehensive analysis and forecasting system for groundwater levels across Indian states using machine learning, deep learning, and time series modeling techniques.


## Problem Statement
Groundwater depletion is a critical challenge in India, affecting agricultural productivity, water security, and sustainable development. This project aims to:
1. Analyze historical groundwater level trends across Indian states (2013-2020)
2. Identify patterns and correlations with climatic factors (rainfall, temperature)
3. Develop predictive models for forecasting future groundwater levels
4. Provide actionable insights for water resource management

## Dataset Description

### Primary Datasets
Located in `data/raw/`:

1. **Water Level Data** (`water-level-with-rainfall-and-temperature-quarterly_2013-2020.csv`)
   - Time period: 2013-2020 (quarterly measurements)
   - Features: Average current water level, state, district, year, quarter
   - Coverage: 32 states/UTs across India

2. **Rainfall Data** (`daily-rainfall-data-district-level-monthly.csv`)
   - District-level monthly rainfall measurements
   - Aggregated to quarterly for analysis

3. **Temperature Data** (`district-wise-monthly-mean-temperature 1.csv`)
   - Monthly mean temperature by district
   - Aggregated to quarterly for analysis

4. **CGWB Water Level Changes** 
   - Quarterly and monthly water level change data
   - Source: Central Ground Water Board (CGWB)

### Processed Datasets
Located in `data/processed/`:
- `preprocessed_water_level_data.csv`: Cleaned and integrated dataset
- `cluster_profiles.csv`: State clustering results
- `district_cluster_assignments.csv`: District-level cluster assignments

### Data Statistics
- **Total Records**: 905 aggregated state-quarter observations
- **States Covered**: 32
- **Time Period**: Q1 2013 to Q4 2020
- **Features**: 3 primary (water level, rainfall, temperature) + 25+ engineered features

## Methodology

### 1. Data Collection and Preprocessing
- Data cleaning and validation
- Missing value imputation
- Outlier detection and treatment
- Feature engineering (lag features, rolling statistics, temporal features)

### 2. Exploratory Data Analysis (EDA)
- Temporal trend analysis
- State-wise and district-wise comparisons
- Correlation analysis between water levels and climatic factors
- Seasonal pattern identification

### 3. Time Series Analysis
- Stationarity testing (ADF, KPSS)
- Autocorrelation and partial autocorrelation analysis
- Seasonal decomposition
- Trend and seasonality extraction

### 4. Machine Learning Models
Implemented 7 models for comparison:
- **Linear Regression**: Baseline model with feature scaling
- **Polynomial Regression (degree=2)**: Non-linear relationships
- **Random Forest**: Ensemble tree-based method
- **XGBoost**: Gradient boosting with advanced optimization
- **SARIMA**: Seasonal AutoRegressive Integrated Moving Average
- **GRU**: Gated Recurrent Unit (deep learning)
- **Bidirectional LSTM**: Bi-directional Long Short-Term Memory

### 5. Deep Learning Approaches
- LSTM and GRU architectures
- Sequence modeling with 4-quarter lookback
- Early stopping and dropout regularization
- Hyperparameter tuning

### 6. Clustering Analysis
- K-Means clustering of states based on water level patterns
- Hierarchical clustering
- Silhouette score analysis
- Seasonal cluster assignments

### 7. Foundation Models
- Time Series Foundation Model (TSFM) implementation
- Transfer learning approaches
- Pre-trained model fine-tuning

### 8. State-Level Forecasting
- Multi-state prediction pipeline
- State-specific model customization
- Forecast validation and verification

## Results Summary

### Model Performance Comparison

| Model | RMSE (meters) | MAE (meters) | R² Score | MAPE (%) |
|-------|---------------|--------------|----------|----------|
| **Linear Regression** | **0.208** | **0.161** | **0.637** | **3.8%** |
| Polynomial (deg=2) | 0.913 | 0.780 | 0.640 | 8.4% |
| Random Forest | 2.199 | 1.636 | -1.046 | 19.0% |
| XGBoost | 2.551 | 1.897 | -1.020 | 20.1% |
| SARIMA | N/A | N/A | N/A | N/A |
| GRU | 4.880 | 3.780 | -6.636 | 45.2% |
| Bidirectional LSTM | 4.858 | 3.724 | -11.390 | 52.3% |

### Key Findings

1. **Best Performing Model**: Linear Regression
   - Lowest RMSE (0.208 meters)
   - Highest consistency across states
   - Won in 9 out of 10 test states (90%)

2. **Feature Importance**:
   - Lag features (1-4 quarters) most significant
   - Rainfall correlation: Moderate to strong
   - Temperature correlation: Weak to moderate
   - Seasonal patterns: Strong quarterly variation

3. **State-Level Insights**:
   - States with stable predictions: Assam, Chhattisgarh, Bihar, Goa, Gujarat
   - States requiring specialized models: Arunachal Pradesh
   - High-variance states: Maharashtra, Karnataka, Tamil Nadu

4. **Clustering Results**:
   - 4 optimal clusters identified
   - Cluster characteristics: Stable, Declining, Rising, Volatile
   - Geographic patterns observed

5. **Deep Learning Limitations**:
   - RNN models (GRU, LSTM) underperformed on this dataset
   - Likely due to limited time series length (28 quarters)
   - Simpler models more effective for this scale



## Key Notebooks Description (Industry Standard - 5 Notebooks)

1. **01-data-collection.ipynb**: Raw data loading, validation, and initial inspection
   - Loads CSV files from multiple sources
   - Data source documentation
   - Initial quality checks

2. **02-data-preprocessing.ipynb**: Data cleaning, transformation, and feature engineering
   - Handles missing values and outliers
   - Creates lag features and rolling statistics
   - Generates processed datasets for modeling

3. **03-EDA.ipynb**: Exploratory Data Analysis
   - Statistical summaries and visualizations
   - Time series decomposition and trend analysis
   - Correlation analysis
   - State clustering and pattern identification
   - Consolidated from: EDA, Time Series Analysis, Clustering notebooks

4. **04-modeling.ipynb**: Model Development (All 7+ Models)
   - Machine Learning: Linear, Polynomial, Random Forest, XGBoost
   - Deep Learning: LSTM, GRU, Bidirectional LSTM
   - Time Series: SARIMA
   - Foundation Models: Transformer (TSFM)
   - State-level forecasting
   - Consolidated from: ML Models, Deep Learning, Foundation Models, State Forecasting notebooks

5. **05-evaluation-and-analysis.ipynb**: Model Evaluation and Final Analysis
   - Comprehensive model comparison (all 7 models)
   - Forecast verification and validation
   - Performance metrics (RMSE, MAE, R², MAPE)
   - Visualizations and final recommendations
   - Consolidated from: Forecast Verification, Comprehensive Comparison notebooks

## Results and Outputs

All results are saved in the `reports/` directory:
- **CSV files**: Detailed metrics and predictions
- **PNG files**: Visualization plots (300 DPI)
- **Markdown files**: Analysis summaries and documentation

## Technologies Used

- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn, plotly
- **Machine Learning**: scikit-learn, XGBoost
- **Deep Learning**: TensorFlow/Keras
- **Time Series**: statsmodels
- **Foundation Models**: PyTorch, transformers

## Future Work

1. **Data Enhancement**:
   - Incorporate more recent data (2021-2024)
   - Add soil moisture and land use features
   - Include aquifer characteristics

2. **Model Improvements**:
   - Ensemble methods combining multiple models
   - Attention mechanisms for deep learning
   - Transfer learning from similar regions

3. **Deployment**:
   - Web dashboard for real-time predictions
   - API for model serving
   - Mobile application for field workers

4. **Advanced Analytics**:
   - Anomaly detection for critical drops
   - Scenario analysis (drought, monsoon variations)
   - Policy recommendation system




## Acknowledgments

- **Data Sources**: Central Ground Water Board (CGWB), India Meteorological Department (IMD)
- **Inspiration**: Sustainable Development Goals (SDG 6: Clean Water and Sanitation)
- **Tools**: Jupyter, Python, TensorFlow, scikit-learn

