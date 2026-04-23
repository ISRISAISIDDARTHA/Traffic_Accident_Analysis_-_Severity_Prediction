# Accident Severity Prediction System

## Overview
The **Accident Severity Prediction System** is a machine learning-based web application designed to predict the severity of injuries resulting from traffic accidents. By analyzing various environmental, road, and temporal factors, the system provides predictive intelligence on injury risks, displaying both the most likely severity outcome and a detailed probability breakdown for all possible severity levels.

This project is intended to serve as a foundation for research into traffic safety, accident prevention, and predictive modeling for emergency response.

## Features & Inputs
The model predicts accident severity based on the following user-provided features:
- **Weather Condition**: (e.g., Clear, Rain, Snow, Fog/Smoke/Haze, Cloudy/Overcast)
- **Lighting Condition**: (e.g., Daylight, Darkness - Lighted Road, Dusk, Dawn)
- **Road Surface Condition**: (e.g., Dry, Wet, Snow or Slush, Ice)
- **Crash Type**: (e.g., Rear End, Angle, Sideswipe Same Direction, Fixed Object)
- **Temporal Factors**:
  - Crash Hour (0-23)
  - Day of Week (1-7)
  - Month (1-12)

## Outputs
- **Primary Prediction**: The most probable injury severity category.
- **Confidence Level**: The probability score (percentage) of the primary prediction.
- **Severity Probability Breakdown**: A visual progress bar and percentage breakdown for every potential severity label evaluated by the model.

## Technology Stack
- **Programming Language**: Python 3
- **Frontend / UI**: Streamlit (Provides a clean, dark-themed interactive web interface)
- **Machine Learning**: Scikit-Learn (Model training, one-hot encoding, probability prediction)
- **Data Manipulation**: Pandas
- **Model Serialization**: Joblib

## Project Structure
```text
Accident_prediction/
├── app.py                          # Main Streamlit web application
├── accident_severity_model.pkl     # Pre-trained machine learning model
├── model_features.pkl              # Saved feature columns (for one-hot encoding alignment)
├── severity_labels.pkl             # Target labels for severity categories
├── requirements.txt                # Python dependencies
├── Data/                           # Directory for datasets used in training/EDA
├── notebooks/                      # Jupyter notebooks for research and modeling
│   ├── eda.ipynb                   # Exploratory Data Analysis
│   └── prediction.ipynb            # Model training and evaluation pipeline
└── scripts/
    └── load_todb.py                # Script to load data into a database
```

## How to Run the Application
1. Ensure Python is installed on your system.
2. Navigate to the `Accident_prediction` directory.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Launch the Streamlit application:
   ```bash
   streamlit run app.py
   ```

## Research Context
This repository contains both the deployment code (`app.py`) and the research notebooks (`notebooks/`). The notebooks provide comprehensive details on the data exploration (EDA), feature engineering, and the training of the multi-label/multi-class classification model used for severity prediction. It is structured to facilitate further AI/ML research into traffic accident analytics.
