import streamlit as st
from analysis import run_model
import plotly.express as px

st.set_page_config(page_title="Staffing Optimizer", layout="wide")

st.title("🍽️ Restaurant Staffing Optimizer")

# Inputs
col1, col2, col3 = st.columns(3)

with col1:
    day = st.selectbox(
        "Select Day",
        ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    )

with col2:
    wage = st.slider("Hourly Wage ($)", 10, 25, 15)

with col3:
    current_staff = st.slider("Current Staff Per Hour", 1, 15, 7)

# Run model
daily_savings, model_df = run_model(wage, current_staff)

# Get selected day savings
savings = daily_savings[day]

# Metrics
col1, col2 = st.columns(2)

with col1:
    st.metric("Estimated Daily Savings", f"${int(savings)}")

with col2:
    st.metric("Estimated Monthly Savings", f"${int(savings * 30)}")

st.divider()

st.subheader("💰 Savings by Day of Week")
st.bar_chart(daily_savings)

st.divider()

# Staffing comparison
st.subheader(f"👥 Staffing Comparison for {day}")


day_data = model_df[model_df['day_of_week'] == day]
day_data = day_data.sort_values('hour_of_day')
day_data['hour_label'] = day_data['hour_of_day'].apply(
    lambda x: f"{x%12 or 12} {'AM' if x < 12 else 'PM'}"
)

fig = px.line(
    day_data,
    x='hour_label',
    y=['current_staff', 'recommended_staff'],
    labels={
        'hour_label': 'Time of Day',
        'value': 'Number of Staff',
        'variable': 'Staff Type'
    },
    title=f"Staffing Comparison for {day}"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("📈 Recommended Staffing by Hour on " + day)
fig2 = px.bar(
    day_data,
    x='hour_label',
    y='recommended_staff',
    labels={
        'hour_label': 'Time of Day',
        'recommended_staff': 'Recommended Staff'
    },
    title="Recommended Staffing by Hour" + day
)

st.plotly_chart(fig2, use_container_width=True)
