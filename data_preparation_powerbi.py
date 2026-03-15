"""
Marketing Analytics Data Preparation for Power BI
================================================

This script performs comprehensive statistical analysis and data preparation
for Power BI dashboards. It includes:

- Data loading and preprocessing
- Statistical analysis and hypothesis testing
- Customer segmentation with validation
- Campaign performance analysis
- Sales forecasting with multiple methods
- Data export for Power BI consumption

Author: Marketing Analytics Team
Date: 2024
"""

import pandas as pd
import numpy as np
from marketing_analytics import MarketingAnalytics
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style for plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def main():
    """
    Main function to run complete marketing analytics pipeline.
    """
    print("🚀 Starting Marketing Analytics Data Preparation for Power BI")
    print("=" * 60)

    # Initialize analytics
    analytics = MarketingAnalytics()

    # Load data
    print("📊 Loading sample data...")
    customers, campaigns, sales = analytics.load_sample_data()
    print(f"✓ Loaded {len(customers)} customers, {len(campaigns)} campaigns, {len(sales)} sales records")

    # Perform customer segmentation with statistics
    print("\n🎯 Performing customer segmentation...")
    customers_segmented, cluster_profiles, cluster_stats = analytics.customer_segmentation(n_clusters=4)
    print(f"✓ Created {len(cluster_profiles)} customer segments")
    print(f"✓ Silhouette Score: {cluster_stats['overall']['silhouette_score']:.3f}")

    # Campaign performance analysis
    print("\n📢 Analyzing campaign performance...")
    campaign_metrics, channel_perf, campaign_stats = analytics.campaign_performance_analysis()
    print("✓ Calculated campaign metrics and statistical significance tests")

    # Sales forecasting
    print("\n🔮 Performing sales forecasting...")
    forecast_df, forecast_metrics, forecast_stats = analytics.sales_forecasting(
        forecast_periods=24, method='linear'
    )
    print(f"✓ Generated {len(forecast_df)} weeks of sales forecast")
    print(f"✓ Forecast R² Score: {forecast_metrics.get('r2_score', 'N/A'):.3f}")
    # Generate statistical insights
    print("\n📈 Generating statistical insights...")
    insights = generate_statistical_insights(customers_segmented, campaign_metrics, sales, forecast_stats)

    # Export data for Power BI
    print("\n💾 Exporting data for Power BI...")
    output_dir = analytics.export_for_powerbi('powerbi_data')
    print(f"✓ Data exported to {output_dir}/")

    # Create statistical summary report
    print("\n📋 Creating statistical summary report...")
    create_statistical_report(insights, cluster_stats, campaign_stats, forecast_stats, 'statistical_report.txt')

    # Generate visualization plots for reference
    print("\n📊 Generating reference visualizations...")
    generate_reference_plots(customers_segmented, campaign_metrics, sales, forecast_df)

    print("\n✅ Marketing Analytics Data Preparation Complete!")
    print("=" * 60)
    print("📁 Power BI Data Files:")
    print("  - customers.csv")
    print("  - campaigns.csv")
    print("  - sales.csv")
    print("  - customer_segments.csv")
    print("  - campaign_metrics.csv")
    print("  - sales_forecast.csv")
    print("  - customer_summary.csv")
    print("  - campaign_channel_summary.csv")
    print("  - monthly_sales_summary.csv")
    print("\n📄 Reports:")
    print("  - statistical_report.txt")
    print("\n📈 Visualizations:")
    print("  - reference_plots.png")

def generate_statistical_insights(customers_segmented, campaign_metrics, sales, forecast_stats):
    """
    Generate comprehensive statistical insights.

    Args:
        customers_segmented: Segmented customer data
        campaign_metrics: Campaign performance metrics
        sales: Sales data
        forecast_stats: Forecasting statistical tests

    Returns:
        dict: Statistical insights
    """
    insights = {}

    # Customer insights
    insights['customer_stats'] = {
        'total_customers': len(customers_segmented),
        'segments': customers_segmented['cluster'].value_counts().to_dict(),
        'avg_age': customers_segmented['age'].mean(),
        'avg_income': customers_segmented['income'].mean(),
        'top_region': customers_segmented['region'].value_counts().index[0],
        'segment_distribution': customers_segmented['cluster'].value_counts(normalize=True).to_dict()
    }

    # Campaign insights
    insights['campaign_stats'] = {
        'total_campaigns': len(campaign_metrics),
        'total_budget': campaign_metrics['budget'].sum(),
        'total_revenue': campaign_metrics['revenue'].sum(),
        'overall_roi': ((campaign_metrics['revenue'].sum() - campaign_metrics['budget'].sum()) /
                       campaign_metrics['budget'].sum()) * 100,
        'best_channel': campaign_metrics.groupby('channel')['roi'].mean().idxmax(),
        'channel_performance': campaign_metrics.groupby('channel')['roi'].mean().to_dict(),
        'avg_ctr': campaign_metrics['ctr'].mean(),
        'avg_conversion_rate': campaign_metrics['conversion_rate'].mean()
    }

    # Sales insights
    sales_weekly = sales.set_index('date').resample('W')['sales'].sum()
    insights['sales_stats'] = {
        'total_sales': sales['sales'].sum(),
        'avg_daily_sales': sales['sales'].mean(),
        'avg_weekly_sales': sales_weekly.mean(),
        'sales_volatility': sales['sales'].std() / sales['sales'].mean(),
        'trend_direction': "increasing" if forecast_stats['trend']['slope'] > 0 else "decreasing",
        'trend_significance': forecast_stats['trend']['significant_trend'],
        'is_stationary': forecast_stats['stationarity']['is_stationary']
    }

    # Statistical test results
    insights['statistical_tests'] = {
        'customer_segments_significant': all(
            stat['significant'] for stat in forecast_stats.get('cluster_stats', {}).values()
            if isinstance(stat, dict) and 'significant' in stat
        ),
        'sales_trend_significant': forecast_stats['trend']['significant_trend'],
        'sales_stationary': forecast_stats['stationarity']['is_stationary']
    }

    return insights

def create_statistical_report(insights, cluster_stats, campaign_stats, forecast_stats, filename):
    """
    Create a comprehensive statistical report.

    Args:
        insights: Statistical insights dictionary
        cluster_stats: Customer clustering statistics
        campaign_stats: Campaign performance statistics
        forecast_stats: Sales forecasting statistics
        filename: Output filename
    """
    with open(filename, 'w') as f:
        f.write("MARKETING ANALYTICS STATISTICAL REPORT\n")
        f.write("=" * 50 + "\n\n")

        # Customer Analysis
        f.write("CUSTOMER ANALYSIS\n")
        f.write("-" * 20 + "\n")
        f.write(f"Total Customers: {insights['customer_stats']['total_customers']:,}\n")
        f.write(f"Average Age: {insights['customer_stats']['avg_age']:.1f} years\n")
        f.write(f"Average Income: ${insights['customer_stats']['avg_income']:,.0f}\n")
        f.write(f"Top Region: {insights['customer_stats']['top_region']}\n")
        f.write(f"Number of Segments: {len(insights['customer_stats']['segments'])}\n")
        f.write(f"Silhouette Score: {cluster_stats['overall']['silhouette_score']:.3f}\n\n")

        # Campaign Analysis
        f.write("CAMPAIGN ANALYSIS\n")
        f.write("-" * 20 + "\n")
        f.write(f"Total Campaigns: {insights['campaign_stats']['total_campaigns']}\n")
        f.write(f"Total Budget: ${insights['campaign_stats']['total_budget']:,.0f}\n")
        f.write(f"Total Revenue: ${insights['campaign_stats']['total_revenue']:,.0f}\n")
        f.write(f"Overall ROI: {insights['campaign_stats']['overall_roi']:.1f}%\n")
        f.write(f"Best Performing Channel: {insights['campaign_stats']['best_channel']}\n")
        f.write(f"Average CTR: {insights['campaign_stats']['avg_ctr']:.2f}%\n")
        f.write(f"Average Conversion Rate: {insights['campaign_stats']['avg_conversion_rate']:.2f}%\n\n")

        # Sales Analysis
        f.write("SALES ANALYSIS\n")
        f.write("-" * 15 + "\n")
        f.write(f"Total Sales: ${insights['sales_stats']['total_sales']:,.0f}\n")
        f.write(f"Average Daily Sales: ${insights['sales_stats']['avg_daily_sales']:,.0f}\n")
        f.write(f"Average Weekly Sales: ${insights['sales_stats']['avg_weekly_sales']:,.0f}\n")
        f.write(f"Sales Volatility (CV): {insights['sales_stats']['sales_volatility']:.3f}\n")
        f.write(f"Trend Direction: {insights['sales_stats']['trend_direction']}\n")
        f.write(f"Trend Significant: {insights['sales_stats']['trend_significance']}\n")
        f.write(f"Series Stationary: {insights['sales_stats']['is_stationary']}\n\n")

        # Statistical Tests
        f.write("STATISTICAL TESTS SUMMARY\n")
        f.write("-" * 25 + "\n")
        f.write(f"Customer Segments Statistically Different: {insights['statistical_tests']['customer_segments_significant']}\n")
        f.write(f"Sales Trend Significant: {insights['statistical_tests']['sales_trend_significant']}\n")
        f.write(f"Sales Series Stationary: {insights['statistical_tests']['sales_stationary']}\n\n")

        # Recommendations
        f.write("KEY RECOMMENDATIONS\n")
        f.write("-" * 20 + "\n")
        if insights['campaign_stats']['overall_roi'] > 20:
            f.write("• Overall ROI is strong - consider increasing marketing budget\n")
        else:
            f.write("• Overall ROI needs improvement - optimize campaign targeting\n")

        if insights['sales_stats']['trend_significance']:
            trend = "increasing" if insights['sales_stats']['trend_direction'] == "increasing" else "decreasing"
            f.write(f"• Sales show significant {trend} trend - monitor closely\n")
        else:
            f.write("• Sales trend is not statistically significant\n")

        best_channel = insights['campaign_stats']['best_channel']
        f.write(f"• Focus more budget on {best_channel} channel for better ROI\n")

        f.write(f"• Target {insights['customer_stats']['top_region']} region for maximum impact\n")

def generate_reference_plots(customers_segmented, campaign_metrics, sales, forecast_df):
    """
    Generate reference plots for statistical analysis.

    Args:
        customers_segmented: Segmented customer data
        campaign_metrics: Campaign performance data
        sales: Sales data
        forecast_df: Forecast data
    """
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    # Customer segments
    cluster_counts = customers_segmented['cluster'].value_counts().sort_index()
    axes[0, 0].bar(cluster_counts.index, cluster_counts.values)
    axes[0, 0].set_title('Customer Segments Distribution')
    axes[0, 0].set_xlabel('Cluster')
    axes[0, 0].set_ylabel('Number of Customers')

    # Campaign ROI by channel
    channel_roi = campaign_metrics.groupby('channel')['roi'].mean().sort_values(ascending=True)
    axes[0, 1].barh(channel_roi.index, channel_roi.values)
    axes[0, 1].set_title('Average ROI by Channel')
    axes[0, 1].set_xlabel('ROI (%)')

    # Sales trend
    sales_weekly = sales.set_index('date').resample('W')['sales'].sum()
    axes[1, 0].plot(sales_weekly.index, sales_weekly.values, label='Historical')
    axes[1, 0].plot(forecast_df['date'], forecast_df['forecasted_sales'], label='Forecast', linestyle='--')
    axes[1, 0].fill_between(forecast_df['date'],
                           forecast_df.get('lower_bound', forecast_df['forecasted_sales'] * 0.9),
                           forecast_df.get('upper_bound', forecast_df['forecasted_sales'] * 1.1),
                           alpha=0.3, label='Confidence Interval')
    axes[1, 0].set_title('Sales Forecast')
    axes[1, 0].set_xlabel('Date')
    axes[1, 0].set_ylabel('Sales ($)')
    axes[1, 0].legend()
    axes[1, 0].tick_params(axis='x', rotation=45)

    # Campaign performance scatter
    axes[1, 1].scatter(campaign_metrics['budget'], campaign_metrics['revenue'],
                      c=campaign_metrics['roi'], cmap='viridis', alpha=0.7)
    axes[1, 1].set_title('Campaign Budget vs Revenue\n(Color: ROI)')
    axes[1, 1].set_xlabel('Budget ($)')
    axes[1, 1].set_ylabel('Revenue ($)')
    plt.colorbar(axes[1, 1].collections[0], ax=axes[1, 1], label='ROI (%)')

    plt.tight_layout()
    plt.savefig('reference_plots.png', dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == "__main__":
    main()