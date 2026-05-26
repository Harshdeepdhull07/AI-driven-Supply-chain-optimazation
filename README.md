# AI-Driven Supply Chain Optimization

## 📌 Overview

AI-Driven Supply Chain Optimization is an intelligent decision-support system designed to improve operational efficiency across modern supply chain networks using Artificial Intelligence, Machine Learning, Fuzzy Logic, and Graph Search Algorithms.

The project combines:
- Predictive analytics
- Inventory intelligence
- Demand forecasting
- Logistics optimization
- Real-time decision support

into a single interactive dashboard powered by Streamlit.

The system helps organizations:
- forecast future sales demand,
- optimize inventory restocking,
- minimize transportation costs,
- identify delivery bottlenecks,
- and improve supply chain efficiency through AI-driven insights.

---

# 👨‍💻 Author

## Ansh Adhikari and Harshdeep Singh

B.Tech Computer Science Engineering  
BML Munjal University  

---

# 🚨 Problem Statement

Modern supply chain systems face several major operational challenges:

- Unpredictable customer demand
- Overstocking and understocking
- Supplier delivery delays
- Increasing logistics costs
- Inefficient transportation routes
- Lack of intelligent inventory prioritization
- Delayed decision-making

Traditional supply chain systems rely heavily on:
- static business rules,
- manual forecasting,
- and historical assumptions,

which often fail under dynamic market conditions.

This project aims to solve these issues using Artificial Intelligence and Machine Learning techniques to create a smart, adaptive, and data-driven supply chain optimization platform.

---

# 🎯 Objectives

The main objectives of this project are:

- Forecast future sales demand using time-series analysis
- Predict inventory requirements using Machine Learning
- Optimize transportation routes using A* Search
- Prioritize inventory restocking using Fuzzy Logic
- Reduce operational inefficiencies
- Improve supply chain responsiveness
- Provide an interactive business intelligence dashboard

---

# 🧠 Core Technologies Used

## 1. Random Forest Regression

Used for:
- demand prediction
- sales forecasting
- business analytics

Why Random Forest?
- Handles nonlinear relationships effectively
- Robust against overfitting
- High prediction accuracy
- Suitable for mixed business datasets

---

## 2. SARIMA (Seasonal ARIMA)

Used for:
- time-series forecasting
- monthly sales trend prediction
- seasonality analysis

Features:
- trend analysis
- seasonal decomposition
- future demand estimation
- residual diagnostics

---

## 3. Fuzzy Logic

Used for:
- intelligent inventory prioritization
- reorder urgency analysis

The fuzzy system evaluates:
- current stock levels
- supplier delays
- predicted demand

and dynamically generates:
- reorder priority scores

This mimics real-world human decision-making under uncertainty.

---

## 4. A* Search Algorithm

Used for:
- transportation route optimization
- logistics pathfinding
- warehouse-to-store delivery optimization

The algorithm identifies:
- lowest-cost routes
- efficient delivery paths
- optimized logistics decisions

---

# 📊 Key Features

## 🔹 Demand Forecasting

Predicts future sales demand using:
- Random Forest Regression
- SARIMA forecasting

Includes:
- trend visualization
- future demand prediction
- forecast comparison

---

## 🔹 Inventory Intelligence

AI-powered inventory management system using Fuzzy Logic.

Inputs:
- current stock
- supplier delay
- predicted demand

Outputs:
- reorder urgency
- intelligent inventory priority score

---

## 🔹 A* Route Optimization

Optimizes delivery routes between:
- warehouses
- logistics hubs
- retail stores

Provides:
- shortest path
- optimized transportation cost
- dynamic route selection

---

## 🔹 Business Analytics Dashboard

Interactive visualization dashboard built using:
- Streamlit
- Plotly
- Matplotlib

Features:
- KPI monitoring
- forecast visualization
- supply chain intelligence
- operational insights

---

# 🗂️ Project Architecture

```text
Supply-Chain-Management-Project/
│
├── data/
│   ├── SCM Dataset.csv
│   └── cleaned_dataset.csv
│
├── models/
│   ├── random_forest.pkl
│   ├── sarima.pkl
│   └── scaler.pkl
│
├── utils/
│   ├── forecasting.py
│   ├── fuzzy_logic.py
│   └── a_star.py
│
├── app.py
├── Main Code.ipynb
├── requirements.txt
└── README.md
