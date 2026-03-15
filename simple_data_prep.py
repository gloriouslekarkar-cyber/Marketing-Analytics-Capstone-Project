"""
Simple Marketing Analytics Data Preparation for Power BI
========================================================

This script provides basic data preparation and analysis for Power BI integration.
"""

import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set style for plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("Set2")

class SimpleMarketingAnalytics:
    """Simplified marketing analytics class."""

    def __init__(self):
        self.customers = None
        self.campaigns = None
        self.sales = None

    def load_sample_data(self):
        """Load sample marketing data."""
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

        self.customers = customers
        self.campaigns = campaigns
        self.sales = sales

        return customers, campaigns, sales

    def customer_segmentation(self, n_clusters=3):
        """Perform customer segmentation."""
        features = ['age', 'income', 'purchase_frequency', 'total_spent']
        X = self.customers[features]
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        clusters = kmeans.fit_predict(X_scaled)

        customers_segmented = self.customers.copy()
        customers_segmented['cluster'] = clusters

        return customers_segmented

    def campaign_performance_analysis(self):
        """Analyze campaign performance."""
        campaigns = self.campaigns.copy()
        campaigns['ctr'] = (campaigns['clicks'] / campaigns['impressions']) * 100
        campaigns['conversion_rate'] = (campaigns['conversions'] / campaigns['clicks']) * 100
        campaigns['cpa'] = campaigns['budget'] / campaigns['conversions']
        campaigns['roi'] = ((campaigns['revenue'] - campaigns['budget']) / campaigns['budget']) * 100

        return campaigns

    def sales_forecasting(self, forecast_periods=12):
        """Perform sales forecasting."""
        sales_weekly = self.sales.set_index('date').resample('W')['sales'].sum().reset_index()

        X = np.arange(len(sales_weekly)).reshape(-1, 1)
        y = sales_weekly['sales'].values

        model = LinearRegression()
        model.fit(X, y)

        y_pred = model.predict(X)
        future_X = np.arange(len(sales_weekly), len(sales_weekly) + forecast_periods).reshape(-1, 1)
        forecast_values = model.predict(future_X)

        forecast_dates = pd.date_range(
            sales_weekly['date'].iloc[-1] + pd.Timedelta(days=7),
            periods=forecast_periods,
            freq='W'
        )

        forecast_df = pd.DataFrame({
            'date': forecast_dates,
            'forecasted_sales': forecast_values
        })

        metrics = {
            'r2_score': r2_score(y, y_pred),
            'rmse': np.sqrt(mean_squared_error(y, y_pred))
        }

        return forecast_df, metrics

    def export_for_powerbi(self, output_dir='powerbi_data'):
        """Export data for Power BI."""
        import os
        os.makedirs(output_dir, exist_ok=True)

        # Export raw data
        self.customers.to_csv(os.path.join(output_dir, 'customers.csv'), index=False)
        self.campaigns.to_csv(os.path.join(output_dir, 'campaigns.csv'), index=False)
        self.sales.to_csv(os.path.join(output_dir, 'sales.csv'), index=False)

        # Export processed data
        customers_segmented = self.customer_segmentation()
        customers_segmented.to_csv(os.path.join(output_dir, 'customer_segments.csv'), index=False)

        campaign_metrics = self.campaign_performance_analysis()
        campaign_metrics.to_csv(os.path.join(output_dir, 'campaign_metrics.csv'), index=False)

        forecast_df, _ = self.sales_forecasting()
        forecast_df.to_csv(os.path.join(output_dir, 'sales_forecast.csv'), index=False)

        print(f"Data exported to {output_dir}/")
        return output_dir

def main():
    """Main function."""
    print("🚀 Simple Marketing Analytics for Power BI")
    print("=" * 45)

    analytics = SimpleMarketingAnalytics()
    customers, campaigns, sales = analytics.load_sample_data()

    print(f"✓ Loaded {len(customers)} customers, {len(campaigns)} campaigns, {len(sales)} sales records")

    # Perform analysis
    customers_segmented = analytics.customer_segmentation()
    campaign_metrics = analytics.campaign_performance_analysis()
    forecast_df, metrics = analytics.sales_forecasting()

    print("✓ Analysis completed")

    # Export for Power BI
    analytics.export_for_powerbi()

    # Generate basic visualizations
    generate_basic_plots(customers_segmented, campaign_metrics, sales, forecast_df)

    print("\n✅ Complete! Check powerbi_data/ folder and plots")

def generate_basic_plots(customers_segmented, campaign_metrics, sales, forecast_df):
    """Generate basic plots."""
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    # Customer segments
    segment_counts = customers_segmented['cluster'].value_counts().sort_index()
    axes[0, 0].bar(range(len(segment_counts)), segment_counts.values)
    axes[0, 0].set_title('Customer Segments')
    axes[0, 0].set_xlabel('Segment')
    axes[0, 0].set_ylabel('Count')

    # Campaign ROI by channel
    channel_roi = campaign_metrics.groupby('channel')['roi'].mean().sort_values()
    axes[0, 1].barh(range(len(channel_roi)), channel_roi.values)
    axes[0, 1].set_yticks(range(len(channel_roi)))
    axes[0, 1].set_yticklabels(channel_roi.index)
    axes[0, 1].set_title('ROI by Channel')
    axes[0, 1].set_xlabel('ROI (%)')

    # Sales trend
    sales_weekly = sales.set_index('date').resample('W')['sales'].sum()
    axes[1, 0].plot(sales_weekly.index, sales_weekly.values, label='Historical')
    axes[1, 0].plot(forecast_df['date'], forecast_df['forecasted_sales'], label='Forecast', linestyle='--')
    axes[1, 0].set_title('Sales Forecast')
    axes[1, 0].set_xlabel('Date')
    axes[1, 0].set_ylabel('Sales ($)')
    axes[1, 0].legend()
    axes[1, 0].tick_params(axis='x', rotation=45)

    # Campaign scatter
    axes[1, 1].scatter(campaign_metrics['budget'], campaign_metrics['revenue'],
                      c=campaign_metrics['roi'], alpha=0.7)
    axes[1, 1].set_title('Budget vs Revenue')
    axes[1, 1].set_xlabel('Budget ($)')
    axes[1, 1].set_ylabel('Revenue ($)')

    plt.tight_layout()
    plt.savefig('basic_analysis_plots.png', dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    main()