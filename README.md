#  Football Player Performance Prediction using Machine Learning

##  Project Overview

This project predicts the performance score of football players using Machine Learning. The model analyzes player match statistics and attributes to estimate the overall performance score. A Streamlit web application is developed to provide real-time predictions.

---

## Features

- Data preprocessing and cleaning
- Feature selection
- Machine Learning model training
- Model comparison
- Best model selection
- Real-time prediction using Streamlit
- User-friendly web interface

---

## Dataset

- Dataset: FIFA World Cup 2026 Player Performance Dataset
- Total Records: 54,600
- Features Used: 8 Important Features
- Target Variable: **Performance Score**
## Note

The trained model file (`player_performance_model.pkl`) is not included in this repository because of GitHub file size limitations.

To generate the model:

1. Open `model_training.ipynb`
2. Run all cells
3. This will generate `player_performance_model.pkl`
4. Run the application:

```bash
streamlit run app.py

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib

---

## Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

### Model Performance

| Model | MAE | RMSE | R² Score |
|------|------:|------:|------:|
| Linear Regression | 4.321 | 6.170 | 0.9608 |
| Decision Tree | 5.301 | 7.709 | 0.9387 |
| **Random Forest** | **3.827** | **5.401** | **0.9699** |

Random Forest Regressor achieved the best performance.

---

## Input Features

- Distance Covered (km)
- Sprint Distance (km)
- Minutes Played
- Top Speed (km/h)
- Market Value (EUR)
- Total Tournament Minutes
- Stamina Score
- Pass Accuracy (%)

---

## Output

The application predicts the player's **Performance Score**.

---

##  Streamlit Application

Users can enter player statistics and receive the predicted performance score instantly.

---

## Project Structure

```
Football_Player_Performance_Prediction/
│
├── app.py
├── player_performance_model.pkl
├── requirements.txt
├── model_training.ipynb
├── fifa_world_cup_2026_player_performance.csv
└── README.md
```

---

##  How to Run

1. Clone the repository

```
git clone <your-github-repository-link>
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Run the application

```
streamlit run app.py
```

---

## Project Output

The Streamlit application predicts football player performance scores based on player statistics.

---

##  Developed By

S. Akshaya
B.Tech Artificial Intelligence & Data Science
