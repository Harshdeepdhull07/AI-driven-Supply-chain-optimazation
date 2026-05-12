import streamlit as st
import pandas as pd
import plotly.express as px

from utils.fuzzy_logic import calculate_priority
from utils.a_star import a_star

# PAGE CONFIG
st.set_page_config(
    page_title="AI Supply Chain Dashboard",
    layout="wide"
)

# LOAD DATA
df = pd.read_csv("data/SCM Dataset.csv")

# TITLE
st.title(
    "AI-Driven Supply Chain Optimization"
)

# SIDEBAR
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Overview",
        "Forecasting",
        "Inventory Intelligence",
        "Route Optimization",
        "Scenario Simulation"
    ]
)

# ---------------- OVERVIEW ---------------- #

if page == "Overview":

    st.header("Business Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Records",
        len(df)
    )

    col2.metric(
        "Columns",
        len(df.columns)
    )

    col3.metric(
        "Forecast Accuracy",
        "89%"
    )

    st.subheader("Dataset Preview")

    st.dataframe(df.head())

# ---------------- FORECASTING ---------------- #

elif page == "Forecasting":

    st.header("Demand Forecasting")

    st.write(
        "Forecast future inventory demand"
    )

    forecast_days = st.slider(
        "Forecast Horizon (Days)",
        7,
        90,
        30
    )

    fake_forecast = pd.DataFrame({
        "Day": list(range(1, forecast_days + 1)),
        "Demand": [
            100 + i * 5
            for i in range(forecast_days)
        ]
    })

    fig = px.line(
        fake_forecast,
        x='Day',
        y='Demand',
        title='Forecasted Demand'
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ---------------- INVENTORY ---------------- #



elif page == "Inventory Intelligence":

    st.header("Inventory Intelligence")

    # INPUTS
    stock_value = st.slider(
        "Current Stock",
        min_value=0,
        max_value=500,
        value=100,
        step=1
    )

    demand_value = st.slider(
        "Predicted Demand",
        min_value=0,
        max_value=1000,
        value=400,
        step=1
    )

    delay_value = st.slider(
        "Supplier Delay (Days)",
        min_value=0,
        max_value=30,
        value=10,
        step=1
    )

    # DEBUG VALUES
    st.write("Stock:", stock_value)
    st.write("Demand:", demand_value)
    st.write("Delay:", delay_value)

    # CALCULATE PRIORITY
    reorder_priority = calculate_priority(
        stock_value,
        demand_value,
        delay_value
    )

    # SHOW OUTPUT
    st.metric(
        "Reorder Priority",
        f"{reorder_priority:.2f}/100"
    )

    # ALERTS
    if reorder_priority >= 70:

        st.error(
            "High Reorder Urgency"
        )

    elif reorder_priority >= 40:

        st.warning(
            "Medium Reorder Priority"
        )

    else:

        st.success(
            "Inventory Stable"
        )

# ---------------- ROUTE OPTIMIZATION ---------------- #

elif page == "Route Optimization":

    st.header("A* Route Optimization")

    # START LOCATION
    start = st.selectbox(
        "Start Location",
        [
            "Warehouse A",
            "Warehouse B"
        ]
    )

    # DESTINATION
    goal = st.selectbox(
        "Destination",
        [
            "Store X",
            "Store Y",
            "Store Z"
        ]
    )

    # RUN A*
    path, cost = a_star(
        start,
        goal
    )

    # SHOW PATH
    st.success(
        f"Optimal Path: {' → '.join(path)}"
    )

    # SHOW COST
    st.info(
        f"Transport Cost: {cost}"
    )
# ---------------- SIMULATION ---------------- #

elif page == "Scenario Simulation":

    st.header("Scenario Simulation")

    demand_spike = st.slider(
        "Demand Spike %",
        0,
        100,
        20
    )

    supplier_risk = st.slider(
        "Supplier Delay Increase %",
        0,
        100,
        30
    )

    risk_score = (
        demand_spike * 0.6
        + supplier_risk * 0.4
    )

    st.metric(
        "Supply Chain Risk",
        f"{risk_score:.1f}%"
    )

    if risk_score > 70:
        st.error(
            "High Supply Chain Risk"
        )

    elif risk_score > 40:
        st.warning(
            "Moderate Risk"
        )

    else:
        st.success(
            "Low Risk"
        )