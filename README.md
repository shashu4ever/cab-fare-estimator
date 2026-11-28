# 🚕 Urban Ride-Share Fare Estimator

An end-to-end Machine Learning web application that predicts Uber and Lyft trip fares based on distance, ride tier, time of day, and dynamic surge pricing.

## ✨ Features
- **Complete ML Pipeline:** Data cleaning, time-based feature engineering (`hour_of_day`, `day_of_week`, `is_weekend`), feature selection (Mutual Information & Lasso), and model evaluation.
- **Multi-Model Comparison:** Benchmarks Linear Regression, Ridge Regression, K-Nearest Neighbors (KNN), and Random Forest Regressor using RMSE and $R^2$ Score.
- **Interactive 3D Web UI:** Built with Streamlit and custom 3D animated CSS (moving perspective grid, glassmorphism, and holographic fare card).
- **Multilingual Support:** Switch seamlessly between **English**, **ಕನ್ನಡ (Kannada)**, and **हिन्दी (Hindi)**.
- **Dual Currency Display:** Shows estimated fares in both **INR (₹)** and **USD ($)**.

## 📁 Project Structure
```text
cab_fare_estimator/
├── data/
│   └── cab_rides.csv              # Trip dataset
├── notebooks/
│   └── 1_eda_and_training.ipynb   # EDA, feature selection, and model training
├── models/
│   ├── best_fare_model.pkl        # Saved Random Forest model
│   ├── scaler.pkl                 # Feature scaler
│   └── model_columns.pkl          # Expected feature columns
├── app.py                         # Multilingual Streamlit web application
├── requirements.txt               # Project dependencies
└── README.md
```

## 🛠️ Tech Stack
- **Language:** Python
- **Machine Learning:** Scikit-learn, Pandas, NumPy, Joblib
- **Visualization:** Matplotlib, Seaborn
- **Frontend / Deployment:** Streamlit, Custom CSS

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_ACTUAL_USERNAME/cab-fare-estimator.git](https://github.com/YOUR_ACTUAL_USERNAME/cab-fare-estimator.git)
   cd cab-fare-estimator
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the web application:**
   ```bash
   streamlit run app.py
   ```

4. *(Optional)* **Retrain the model:** Open `notebooks/1_eda_and_training.ipynb` and run all cells to regenerate the visualizations and `.pkl` files inside `models/`.
