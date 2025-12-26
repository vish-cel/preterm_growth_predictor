import streamlit as st
import pandas as pd

st.title("🦘 KMC Support Tool")

# Create two tabs
tab1, tab2 = st.tabs(["🍼 Milk Calculator", "📈 Growth Predictor"])

# --- TAB 1: MILK CALCULATOR ---
with tab1:
    st.header("Daily Milk Requirement")
    st.info("Based on WHO Kangaroo Mother Care Guide (Table 2 & 3)")

    # Inputs
    weight_g = st.number_input("Baby's Weight (grams)", value=1500, key="milk_weight")
    day_of_life = st.slider("Day of Life", 1, 14, 1)

    # Logic from Table 2
    weight_kg = weight_g / 1000.0
    
    # Fluid req logic (simplified from Table 2)
    if day_of_life == 1: req_per_kg = 60
    elif day_of_life == 2: req_per_kg = 80
    elif day_of_life == 3: req_per_kg = 90
    elif day_of_life == 4: req_per_kg = 100
    elif day_of_life == 5: req_per_kg = 110
    elif 6 <= day_of_life <= 13: req_per_kg = 150 
    else: req_per_kg = 190 

    total_milk = req_per_kg * weight_kg
    
    # Frequency Logic
    feeds_per_day = 12 if weight_g < 1250 else 8
    amount_per_feed = total_milk / feeds_per_day

    # Output
    st.success(f"**Total Need:** {total_milk:.0f} ml / day")
    st.write(f"Give **{amount_per_feed:.1f} ml** every **{24//feeds_per_day} hours**.")

# --- TAB 2: GROWTH PREDICTOR ---
with tab2:
    st.header("Growth Velocity Tracker")
    st.warning("Target: >15 g/kg/day (Section 4.8)")

    # Added unique keys to avoid conflicts if you switch tabs back and forth
    current_weight = st.number_input("Current Weight (g)", value=1600, key="curr_w")
    prev_weight = st.number_input("Previous Weight (g)", value=1550, key="prev_w")
    days_elapsed = st.number_input("Days since last weigh", value=3, key="days")

    if st.button("Calculate Velocity"):
        weight_diff = current_weight - prev_weight
        # Velocity formula
        avg_weight_kg = ((current_weight + prev_weight) / 2) / 1000
        velocity = weight_diff / (avg_weight_kg * days_elapsed)

        st.metric(label="Growth Velocity", value=f"{velocity:.1f} g/kg/day")

        if velocity >= 15:
            st.success("✅ Growth is ADEQUATE")
        elif velocity > 0:
            st.error("🔴 Growth is SLOW. Review feeding technique.")
        else:
            st.error("🚨 WEIGHT LOSS. Refer to hospital if not Day 1-7.")