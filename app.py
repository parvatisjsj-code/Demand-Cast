import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Demand Cast Forecaster", layout="centered")
st.title("Demand Cast Forecaster")
st.write("Short-Term Demand & Stock Spike Estimator")

item = st.text_input("Item / SKU Name", value="SKU-108")
current_demand = st.number_input("Current Daily Demand (units)", min_value=1, value=120, step=5)
growth_pct = st.number_input("Expected Demand Change (%)", min_value=-90.0, max_value=500.0, value=35.0, step=5.0)

if st.button("Forecast Demand"):
    projected = current_demand * (1 + growth_pct / 100.0)
    st.caption(f"Forecasted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    st.write(f"Item: **{item}** | Projected Demand: **{projected:.1f} units/day**")
    if growth_pct >= 25.0:
        st.warning("High Demand Spike Expected — consider increasing stock buffer.")
    elif growth_pct <= -25.0:
        st.info("Significant Demand Drop Expected — adjust reorder quantity.")
    else:
        st.success("Demand expected to stay within normal range.")
