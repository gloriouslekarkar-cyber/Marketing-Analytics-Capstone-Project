import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set page configuration
st.set_page_config(
    page_title="Marketing Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 0.25rem solid #1f77b4;
    }
    .sidebar-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Load sample data
@st.cache_data
def load_sample_data():
    np.random.seed(42)

    # Generate customer data
    customers = pd.DataFrame({
        'customer_id': range(1, 1001),
        'age': np.random.normal(35, 10, 1000).astype(int),
        'income': np.random.normal(75000, 25000, 1000).astype(int),
        'purchase_frequency': np.random.poisson(5, 1000),
        'total_spent': np.random.exponential(500, 1000).astype(int),
        'region': np.random.choice(['North', 'South', 'East', 'West'], 1000),
        'segment': np.random.choice(['High Value', 'Medium Value', 'Low Value'], 1000)
    })

    # Generate campaign data
    campaigns = pd.DataFrame({
        'campaign_id': range(1, 21),
        'campaign_name': [f'Campaign {i}' for i in range(1, 21)],
        'channel': np.random.choice(['Email', 'Social Media', 'Search', 'Display'], 20),
        'budget': np.random.uniform(5000, 50000, 20).astype(int),
        'impressions': np.random.uniform(10000, 500000, 20).astype(int),
        'clicks': np.random.uniform(100, 10000, 20).astype(int),
        'conversions': np.random.uniform(10, 1000, 20).astype(int),
        'revenue': np.random.uniform(1000, 100000, 20).astype(int),
        'start_date': pd.date_range('2023-01-01', periods=20, freq='W')
    })

    # Generate sales data
    dates = pd.date_range('2023-01-01', '2023-12-31', freq='D')
    sales = pd.DataFrame({
        'date': dates,
        'sales': np.random.normal(10000, 2000, len(dates)) + np.sin(np.arange(len(dates)) * 2 * np.pi / 365) * 3000,
        'orders': np.random.poisson(50, len(dates)),
        'customers': np.random.poisson(30, len(dates))
    })

    return customers, campaigns, sales

# Load data
customers, campaigns, sales = load_sample_data()

# Sidebar navigation
st.sidebar.markdown('<div class="sidebar-header">📊 Marketing Analytics</div>', unsafe_allow_html=True)

page = st.sidebar.radio(
    "Select Analysis",
    ["Overview", "Customer Segmentation", "Campaign Performance", "Sales Forecasting", "Marketing ROI"]
)

# Main content
st.markdown('<div class="main-header">Marketing Analytics Dashboard</div>', unsafe_allow_html=True)

if page == "Overview":
    st.header("📈 Marketing Overview")

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Customers", f"{len(customers):,}")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Revenue", f"${campaigns['revenue'].sum():,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Avg Order Value", f"${sales['sales'].mean():.0f}")
        st.markdown('</div>', unsafe_allow_html=True)

    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Campaign ROI", f"{(campaigns['revenue'].sum() / campaigns['budget'].sum() * 100):.1f}%")
        st.markdown('</div>', unsafe_allow_html=True)

    # Charts
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Revenue by Channel")
        channel_revenue = campaigns.groupby('channel')['revenue'].sum().reset_index()
        fig = px.pie(channel_revenue, values='revenue', names='channel', title="Revenue Distribution")
        st.plotly_chart(fig)

    with col2:
        st.subheader("Sales Trend")
        monthly_sales = sales.set_index('date').resample('M')['sales'].sum().reset_index()
        fig = px.line(monthly_sales, x='date', y='sales', title="Monthly Sales Trend")
        st.plotly_chart(fig)

elif page == "Customer Segmentation":
    st.header("🎯 Customer Segmentation")

    # Segmentation analysis
    features = ['age', 'income', 'purchase_frequency', 'total_spent']
    X = customers[features]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Determine optimal number of clusters
    inertias = []
    for k in range(1, 11):
        kmeans = KMeans(n_clusters=k, random_state=42)
        kmeans.fit(X_scaled)
        inertias.append(kmeans.inertia_)

    # Elbow plot
    st.subheader("Elbow Method for Optimal Clusters")
    fig = px.line(x=range(1, 11), y=inertias, markers=True, title="Elbow Method")
    fig.update_layout(xaxis_title="Number of Clusters", yaxis_title="Inertia")
    st.plotly_chart(fig)

    # Perform clustering
    n_clusters = st.slider("Select Number of Clusters", 2, 6, 3)
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    customers['cluster'] = kmeans.fit_predict(X_scaled)

    # Visualize clusters
    st.subheader("Customer Clusters")
    fig = px.scatter_3d(customers, x='age', y='income', z='total_spent',
                       color='cluster', title="Customer Segmentation (3D View)")
    st.plotly_chart(fig)

    # Cluster profiles
    st.subheader("Cluster Profiles")
    cluster_profile = customers.groupby('cluster')[features].mean().round(2)
    st.dataframe(cluster_profile)

elif page == "Campaign Performance":
    st.header("📢 Campaign Performance")

    # Campaign metrics
    campaigns['ctr'] = (campaigns['clicks'] / campaigns['impressions']) * 100
    campaigns['conversion_rate'] = (campaigns['conversions'] / campaigns['clicks']) * 100
    campaigns['cpa'] = campaigns['budget'] / campaigns['conversions']
    campaigns['roi'] = ((campaigns['revenue'] - campaigns['budget']) / campaigns['budget']) * 100

    # Performance table
    st.subheader("Campaign Performance Metrics")
    perf_cols = ['campaign_name', 'channel', 'budget', 'revenue', 'ctr', 'conversion_rate', 'cpa', 'roi']
    st.dataframe(campaigns[perf_cols].round(2))

    # Channel comparison
    st.subheader("Channel Performance Comparison")
    channel_perf = campaigns.groupby('channel').agg({
        'budget': 'sum',
        'revenue': 'sum',
        'ctr': 'mean',
        'conversion_rate': 'mean',
        'roi': 'mean'
    }).round(2)
    st.dataframe(channel_perf)

    # ROI by channel
    fig = px.bar(channel_perf, x=channel_perf.index, y='roi',
                title="ROI by Marketing Channel", color='roi')
    st.plotly_chart(fig)

elif page == "Sales Forecasting":
    st.header("🔮 Sales Forecasting")

    # Prepare data for forecasting
    sales_data = sales.set_index('date')['sales']
    sales_data = sales_data.resample('W').sum()

    # Simple linear regression forecast
    X = np.arange(len(sales_data)).reshape(-1, 1)
    y = sales_data.values

    model = LinearRegression()
    model.fit(X, y)

    # Forecast next 12 weeks
    future_weeks = np.arange(len(sales_data), len(sales_data) + 12).reshape(-1, 1)
    forecast = model.predict(future_weeks)

    # Create forecast dataframe
    forecast_dates = pd.date_range(sales_data.index[-1] + pd.Timedelta(days=7), periods=12, freq='W')
    forecast_df = pd.DataFrame({'date': forecast_dates, 'forecasted_sales': forecast})

    # Plot actual vs forecast
    st.subheader("Sales Forecast")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=sales_data.index, y=sales_data.values, mode='lines', name='Actual Sales'))
    fig.add_trace(go.Scatter(x=forecast_df['date'], y=forecast_df['forecasted_sales'],
                           mode='lines', name='Forecast', line=dict(dash='dash')))
    fig.update_layout(title="Sales Forecast (Next 12 Weeks)", xaxis_title="Date", yaxis_title="Sales")
    st.plotly_chart(fig)

    # Forecast accuracy metrics
    st.subheader("Forecast Metrics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Model R² Score", f"{model.score(X, y):.3f}")
    with col2:
        st.metric("Average Sales", f"${sales_data.mean():,.0f}")
    with col3:
        st.metric("Forecast Growth", f"{((forecast[-1] - sales_data.iloc[-1]) / sales_data.iloc[-1] * 100):.1f}%")

elif page == "Marketing ROI":
    st.header("💰 Marketing ROI Calculator")

    # ROI Calculator
    st.subheader("Campaign ROI Calculator")

    col1, col2 = st.columns(2)

    with col1:
        budget = st.number_input("Campaign Budget ($)", min_value=0, value=10000)
        impressions = st.number_input("Expected Impressions", min_value=0, value=100000)
        ctr = st.slider("Click-Through Rate (%)", 0.0, 10.0, 2.5) / 100
        conversion_rate = st.slider("Conversion Rate (%)", 0.0, 5.0, 1.0) / 100

    with col2:
        avg_order_value = st.number_input("Average Order Value ($)", min_value=0, value=100)
        customer_lifetime_value = st.number_input("Customer Lifetime Value ($)", min_value=0, value=500)
        repeat_purchase_rate = st.slider("Repeat Purchase Rate (%)", 0, 100, 20) / 100

    # Calculate metrics
    clicks = impressions * ctr
    conversions = clicks * conversion_rate
    revenue = conversions * avg_order_value
    total_clv = conversions * customer_lifetime_value * (1 + repeat_purchase_rate)
    roi = ((total_clv - budget) / budget) * 100

    # Display results
    st.subheader("ROI Analysis Results")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Expected Clicks", f"{clicks:,.0f}")
    with col2:
        st.metric("Expected Conversions", f"{conversions:,.0f}")
    with col3:
        st.metric("Expected Revenue", f"${revenue:,.0f}")
    with col4:
        st.metric("Projected ROI", f"{roi:.1f}%")

    # ROI visualization
    st.subheader("ROI Breakdown")
    roi_components = pd.DataFrame({
        'Component': ['Initial Revenue', 'Repeat Revenue', 'Total Revenue', 'Campaign Cost'],
        'Amount': [revenue, total_clv - revenue, total_clv, budget]
    })

    fig = px.bar(roi_components, x='Component', y='Amount', title="ROI Components",
                color='Component', color_discrete_sequence=px.colors.qualitative.Set3)
    st.plotly_chart(fig)

# Footer
st.markdown("---")