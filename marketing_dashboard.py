import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from marketing_analytics import MarketingAnalytics
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Set page configuration
st.set_page_config(
    page_title="Marketing Dashboard",
    page_icon="📊",
    layout="wide"
)

# Initialize analytics
analytics = MarketingAnalytics()
customers, campaigns, sales = analytics.load_sample_data()

# Sidebar
st.sidebar.title("Marketing Dashboard")
page = st.sidebar.selectbox("Choose Analysis", [
    "Dashboard Overview",
    "Customer Analysis",
    "Campaign Analysis",
    "Sales Forecasting",
    "ROI Calculator"
])

st.title("📊 Marketing Analytics Dashboard")

if page == "Dashboard Overview":
    st.header("Marketing Overview")

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)

    total_customers = len(customers)
    total_revenue = campaigns['revenue'].sum()
    avg_order_value = sales['sales'].mean() / sales['orders'].mean()
    overall_roi = ((campaigns['revenue'].sum() - campaigns['budget'].sum()) / campaigns['budget'].sum()) * 100

    col1.metric("Total Customers", f"{total_customers:,}")
    col2.metric("Total Revenue", f"${total_revenue:,.0f}")
    col3.metric("Avg Order Value", f"${avg_order_value:.0f}")
    col4.metric("Overall ROI", f"{overall_roi:.1f}%")

    # Revenue by channel
    st.subheader("Revenue by Marketing Channel")
    channel_revenue = campaigns.groupby('channel')['revenue'].sum().reset_index()
    fig = px.pie(channel_revenue, values='revenue', names='channel', title="Revenue Distribution")
    st.plotly_chart(fig)

    # Sales trend
    st.subheader("Sales Trend (2023)")
    monthly_sales = sales.set_index('date').resample('M')['sales'].sum().reset_index()
    fig = px.line(monthly_sales, x='date', y='sales', title="Monthly Sales")
    st.plotly_chart(fig)

elif page == "Customer Analysis":
    st.header("Customer Segmentation & Analysis")

    # Segmentation
    n_clusters = st.slider("Number of Customer Segments", 2, 5, 3)
    customers_segmented, profiles = analytics.customer_segmentation(n_clusters=n_clusters)

    # Cluster visualization
    st.subheader("Customer Segments")
    fig = px.scatter_3d(
        customers_segmented,
        x='age',
        y='income',
        z='total_spent',
        color='cluster',
        title="Customer Segmentation (3D View)"
    )
    st.plotly_chart(fig)

    # Cluster profiles
    st.subheader("Segment Profiles")
    st.dataframe(profiles)

    # Customer distribution by region
    st.subheader("Customer Distribution by Region")
    region_dist = customers['region'].value_counts()
    fig = px.bar(region_dist, title="Customers by Region")
    st.plotly_chart(fig)

elif page == "Campaign Analysis":
    st.header("Campaign Performance Analysis")

    campaign_metrics, channel_perf = analytics.campaign_performance_analysis()

    # Campaign performance table
    st.subheader("Campaign Performance Metrics")
    st.dataframe(campaign_metrics[['campaign_name', 'channel', 'budget', 'revenue', 'roi']].round(2))

    # Channel comparison
    st.subheader("Channel Performance Comparison")
    st.dataframe(channel_perf)

    # ROI by channel
    fig = px.bar(
        channel_perf,
        x=channel_perf.index,
        y='roi',
        title="ROI by Marketing Channel",
        color='roi'
    )
    st.plotly_chart(fig)

    # Budget vs Revenue scatter
    st.subheader("Budget vs Revenue Analysis")
    fig = px.scatter(
        campaigns,
        x='budget',
        y='revenue',
        color='channel',
        size='roi',
        title="Campaign Budget vs Revenue"
    )
    st.plotly_chart(fig)

elif page == "Sales Forecasting":
    st.header("Sales Forecasting")

    forecast_periods = st.slider("Forecast Period (weeks)", 4, 52, 12)
    forecast_df, metrics = analytics.sales_forecasting(forecast_periods=forecast_periods)

    # Forecast visualization
    st.subheader("Sales Forecast")
    sales_weekly = sales.set_index('date').resample('W')['sales'].sum().reset_index()

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=sales_weekly['date'],
        y=sales_weekly['sales'],
        mode='lines',
        name='Historical Sales'
    ))
    fig.add_trace(go.Scatter(
        x=forecast_df['date'],
        y=forecast_df['forecasted_sales'],
        mode='lines',
        name='Forecast',
        line=dict(dash='dash')
    ))
    fig.update_layout(title="Sales Forecast", xaxis_title="Date", yaxis_title="Sales")
    st.plotly_chart(fig)

    # Model metrics
    st.subheader("Forecast Model Performance")
    col1, col2, col3 = st.columns(3)
    col1.metric("R² Score", f"{metrics['r2_score']:.3f}")
    col2.metric("RMSE", f"{metrics['rmse']:,.0f}")
    col3.metric("Trend", "↗️ Increasing" if metrics['trend_coefficient'] > 0 else "↘️ Decreasing")

elif page == "ROI Calculator":
    st.header("Marketing ROI Calculator")

    st.subheader("Campaign Parameters")

    col1, col2 = st.columns(2)

    with col1:
        budget = st.number_input("Campaign Budget ($)", min_value=0, value=10000)
        impressions = st.number_input("Expected Impressions", min_value=0, value=100000)
        ctr = st.slider("Click-Through Rate (%)", 0.1, 10.0, 2.5) / 100
        conversion_rate = st.slider("Conversion Rate (%)", 0.1, 5.0, 1.0) / 100

    with col2:
        avg_order_value = st.number_input("Average Order Value ($)", min_value=0, value=100)
        customer_lifetime_value = st.number_input("Customer Lifetime Value ($)", min_value=0, value=500)
        repeat_purchase_rate = st.slider("Repeat Purchase Rate (%)", 0, 50, 20) / 100

    # Calculate ROI
    roi_results = analytics.calculate_roi(
        budget=budget,
        impressions=impressions,
        ctr=ctr,
        conversion_rate=conversion_rate,
        avg_order_value=avg_order_value,
        customer_lifetime_value=customer_lifetime_value,
        repeat_purchase_rate=repeat_purchase_rate
    )

    # Display results
    st.subheader("ROI Analysis Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Expected Clicks", f"{roi_results['clicks']:,.0f}")
    col2.metric("Expected Conversions", f"{roi_results['conversions']:,.0f}")
    col3.metric("Total Revenue", f"${roi_results['total_revenue']:,.0f}")
    col4.metric("ROI", f"{roi_results['roi_percentage']:.1f}%")

    # ROI breakdown chart
    st.subheader("Revenue Breakdown")
    revenue_components = pd.DataFrame({
        'Component': ['Initial Revenue', 'Repeat Revenue', 'Total Revenue', 'Campaign Cost'],
        'Amount': [
            roi_results['initial_revenue'],
            roi_results['repeat_revenue'],
            roi_results['total_revenue'],
            budget
        ]
    })

    fig = px.bar(
        revenue_components,
        x='Component',
        y='Amount',
        title="Revenue Components",
        color='Component'
    )
    st.plotly_chart(fig)

# Footer
st.markdown("---")
st.markdown("Built with Streamlit & Python | Marketing Analytics Capstone Project")