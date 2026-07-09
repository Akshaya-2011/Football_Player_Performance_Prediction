import streamlit as st
import joblib
import numpy as np

st.set_page_config(
    page_title="Football Player Performance Prediction",
    page_icon="⚽",
    layout="centered"
)

model = joblib.load("player_performance_model.pkl")

st.markdown("## ⚽ FIFA World Cup 2026 Player Performance Prediction")

st.write("Predict a player's performance score using Machine Learning.")

st.write("Enter the player statistics below.")

distance_covered_km = st.number_input("Distance Covered (km)", min_value=0.0)
sprint_distance_km = st.number_input("Sprint Distance (km)", min_value=0.0)
minutes_played = st.number_input("Minutes Played", min_value=0)
top_speed_kmh = st.number_input("Top Speed (km/h)", min_value=0.0)
market_value_eur = st.number_input("Market Value (EUR)", min_value=0.0)
total_minutes_tournament = st.number_input("Total Minutes in Tournament", min_value=0)
stamina_score = st.number_input("Stamina Score", min_value=0.0)
pass_accuracy = st.number_input("Pass Accuracy (%)", min_value=0.0)

if st.button("Predict Performance Score"):

    input_data = np.array([[

        distance_covered_km,
        sprint_distance_km,
        minutes_played,
        top_speed_kmh,
        market_value_eur,
        total_minutes_tournament,
        stamina_score,
        pass_accuracy

    ]])

    prediction = model.predict(input_data)

    st.success(f"Predicted Performance Score: {prediction[0]:.2f}")