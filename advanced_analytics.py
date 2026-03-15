"""
Marketing Analytics with Advanced Statistics and Visualization
=============================================================

This script demonstrates comprehensive marketing analytics using:
- Python with pandas and numpy for data manipulation
- Advanced statistical analysis with scipy and statsmodels
- Rich visualizations with matplotlib and seaborn
- Integration-ready data for Power BI

Features:
- Customer segmentation with statistical validation
- Campaign performance analysis with hypothesis testing
- Sales forecasting with multiple methods
- Statistical significance testing
- Correlation analysis
- Confidence intervals
- Data export for Power BI

Author: Marketing Analytics Team
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from marketing_analytics import MarketingAnalytics
import warnings
warnings.filterwarnings('ignore')

# Set up plotting style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("Set2")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def main():
    """Main analysis function."""
    print("🚀 Marketing Analytics with Advanced Statistics")
    print("=" * 55)

    # Initialize analytics
    analytics = MarketingAnalytics()
    customers, campaigns, sales = analytics.load_sample_data()

    # Perform comprehensive analysis
    perform_customer_analysis(analytics)
    perform_campaign_analysis(analytics)
    perform_sales_analysis(analytics)

    # Generate statistical report
    generate_comprehensive_report(analytics)

    # Export for Power BI
    analytics.export_for_powerbi()

    print("\n✅ Analysis Complete!")
    print("📊 Check the generated plots and reports")
    print("📁 Power BI data exported to 'powerbi_data/'")

def perform_customer_analysis(analytics):
    """Perform comprehensive customer analysis."""
    print("\n👥 CUSTOMER ANALYSIS")
    print("-" * 20)

    # Segmentation
    customers_segmented, profiles, stats_results = analytics.customer_segmentation(n_clusters=4)

    print(f"✓ Created {len(profiles)} customer segments")
    print(".3f")
    # Statistical validation
    print("\n📈 Statistical Validation of Segments:")
    for feature, test_result in stats_results.items():
        if feature != 'overall' and isinstance(test_result, dict):
            sig = "SIGNIFICANT" if test_result.get('significant', False) else "not significant"
            print(".3f")
    # Visualize segments
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    # Segment distribution
    segment_counts = customers_segmented['cluster'].value_counts().sort_index()
    axes[0, 0].bar(range(len(segment_counts)), segment_counts.values)
    axes[0, 0].set_title('Customer Segments Distribution')
    axes[0, 0].set_xlabel('Segment')
    axes[0, 0].set_ylabel('Number of Customers')
    axes[0, 0].set_xticks(range(len(segment_counts)))

    # Age vs Income by segment
    scatter = axes[0, 1].scatter(customers_segmented['age'], customers_segmented['income'],
                                 c=customers_segmented['cluster'], cmap='viridis', alpha=0.6)
    axes[0, 1].set_title('Customer Segments: Age vs Income')
    axes[0, 1].set_xlabel('Age')
    axes[0, 1].set_ylabel('Income ($)')
    plt.colorbar(scatter, ax=axes[0, 1], label='Segment')

    # Purchase frequency by segment
    freq_by_segment = customers_segmented.groupby('cluster')['purchase_frequency'].mean()
    axes[1, 0].bar(range(len(freq_by_segment)), freq_by_segment.values)
    axes[1, 0].set_title('Average Purchase Frequency by Segment')
    axes[1, 0].set_xlabel('Segment')
    axes[1, 0].set_ylabel('Avg Purchase Frequency')
    axes[1, 0].set_xticks(range(len(freq_by_segment)))

    # Total spent by segment
    spent_by_segment = customers_segmented.groupby('cluster')['total_spent'].mean()
    axes[1, 1].bar(range(len(spent_by_segment)), spent_by_segment.values)
    axes[1, 1].set_title('Average Total Spent by Segment')
    axes[1, 1].set_xlabel('Segment')
    axes[1, 1].set_ylabel('Avg Total Spent ($)')
    axes[1, 1].set_xticks(range(len(spent_by_segment)))

    plt.tight_layout()
    plt.savefig('customer_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

    # Regional analysis
    plt.figure(figsize=(10, 6))
    region_segment = pd.crosstab(customers_segmented['region'], customers_segmented['cluster'],
                                normalize='index') * 100
    region_segment.plot(kind='bar', stacked=True)
    plt.title('Customer Segments by Region (%)')
    plt.xlabel('Region')
    plt.ylabel('Percentage')
    plt.legend(title='Segment', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('customer_regions.png', dpi=300, bbox_inches='tight')
    plt.close()

def perform_campaign_analysis(analytics):
    """Perform comprehensive campaign analysis."""
    print("\n📢 CAMPAIGN ANALYSIS")
    print("-" * 20)

    campaign_metrics, channel_perf, stats_results = analytics.campaign_performance_analysis()

    print("✓ Campaign metrics calculated")
    print(".1f")
    # Statistical insights
    print("\n📊 Channel Performance Comparison:")
    for channel, metrics in channel_perf.groupby(level=0):
        roi = metrics[('roi', 'mean')].iloc[0]
        print(".1f")
    # Correlation analysis
    numeric_cols = ['budget', 'impressions', 'clicks', 'conversions', 'revenue', 'ctr', 'conversion_rate', 'roi']
    corr_matrix = campaign_metrics[numeric_cols].corr()

    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, fmt='.2f')
    plt.title('Campaign Metrics Correlation Matrix')
    plt.tight_layout()
    plt.savefig('campaign_correlations.png', dpi=300, bbox_inches='tight')
    plt.close()

    # ROI analysis
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    # ROI by channel
    roi_by_channel = campaign_metrics.groupby('channel')['roi'].mean().sort_values()
    axes[0, 0].barh(range(len(roi_by_channel)), roi_by_channel.values)
    axes[0, 0].set_yticks(range(len(roi_by_channel)))
    axes[0, 0].set_yticklabels(roi_by_channel.index)
    axes[0, 0].set_title('Average ROI by Channel')
    axes[0, 0].set_xlabel('ROI (%)')

    # Budget vs Revenue
    scatter = axes[0, 1].scatter(campaign_metrics['budget'], campaign_metrics['revenue'],
                                 c=campaign_metrics['roi'], cmap='RdYlGn', alpha=0.7, s=100)
    axes[0, 1].set_title('Budget vs Revenue\n(Color: ROI)')
    axes[0, 1].set_xlabel('Budget ($)')
    axes[0, 1].set_ylabel('Revenue ($)')
    plt.colorbar(scatter, ax=axes[0, 1], label='ROI (%)')

    # CTR distribution
    axes[1, 0].hist(campaign_metrics['ctr'], bins=20, alpha=0.7, edgecolor='black')
    axes[1, 0].axvline(campaign_metrics['ctr'].mean(), color='red', linestyle='--',
                      label=f'Mean: {campaign_metrics["ctr"].mean():.2f}%')
    axes[1, 0].set_title('CTR Distribution')
    axes[1, 0].set_xlabel('CTR (%)')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].legend()

    # Conversion rate distribution
    axes[1, 1].hist(campaign_metrics['conversion_rate'], bins=20, alpha=0.7, edgecolor='black')
    axes[1, 1].axvline(campaign_metrics['conversion_rate'].mean(), color='red', linestyle='--',
                      label=f'Mean: {campaign_metrics["conversion_rate"].mean():.2f}%')
    axes[1, 1].set_title('Conversion Rate Distribution')
    axes[1, 1].set_xlabel('Conversion Rate (%)')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].legend()

    plt.tight_layout()
    plt.savefig('campaign_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

    # Statistical tests visualization
    if 'confidence_intervals' in stats_results:
        ci_data = stats_results['confidence_intervals']
        metrics = list(ci_data.keys())
        means = [ci_data[m]['mean'] for m in metrics]
        lowers = [ci_data[m]['ci_lower'] for m in metrics]
        uppers = [ci_data[m]['ci_upper'] for m in metrics]

        plt.figure(figsize=(10, 6))
        plt.errorbar(range(len(metrics)), means, yerr=[np.array(means)-np.array(lowers), np.array(uppers)-np.array(means)],
                    fmt='o', capsize=5, capthick=2, elinewidth=2)
        plt.xticks(range(len(metrics)), metrics)
        plt.title('95% Confidence Intervals for Key Metrics')
        plt.ylabel('Value')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('campaign_confidence_intervals.png', dpi=300, bbox_inches='tight')
        plt.close()

def perform_sales_analysis(analytics):
    """Perform comprehensive sales analysis."""
    print("\n💰 SALES ANALYSIS")
    print("-" * 17)

    forecast_df, metrics, stats_results = analytics.sales_forecasting(forecast_periods=24, method='linear')

    print("✓ Sales forecasting completed")
    print(f"✓ Forecast method: {metrics.get('method', 'unknown')}")
    print(".3f")
    # Statistical tests
    print("\n📈 Time Series Analysis:")
    print(f"✓ Stationary: {stats_results['stationarity']['is_stationary']}")
    print(f"✓ Trend significant: {stats_results['trend']['significant_trend']}")
    print(".3f")
    # Visualize sales analysis
    sales_weekly = analytics.sales.set_index('date').resample('W')['sales'].sum().reset_index()

    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    # Sales time series with forecast
    axes[0, 0].plot(sales_weekly['date'], sales_weekly['sales'], label='Historical', linewidth=2)
    axes[0, 0].plot(forecast_df['date'], forecast_df['forecasted_sales'],
                   label='Forecast', linestyle='--', linewidth=2, color='orange')
    if 'lower_bound' in forecast_df.columns:
        axes[0, 0].fill_between(forecast_df['date'], forecast_df['lower_bound'], forecast_df['upper_bound'],
                               alpha=0.3, color='orange', label='95% CI')
    axes[0, 0].set_title('Sales Forecast with Confidence Intervals')
    axes[0, 0].set_xlabel('Date')
    axes[0, 0].set_ylabel('Sales ($)')
    axes[0, 0].legend()
    axes[0, 0].tick_params(axis='x', rotation=45)

    # Sales decomposition (if available)
    if 'seasonal' in stats_results and 'trend_strength' in stats_results['seasonal']:
        components = ['trend', 'seasonal', 'residual']
        strengths = [stats_results['seasonal'].get(f'{comp}_strength', 0) for comp in ['trend', 'seasonal', 'residual']]
        axes[0, 1].bar(components, strengths, alpha=0.7)
        axes[0, 1].set_title('Time Series Component Strengths')
        axes[0, 1].set_ylabel('Strength')
        for i, v in enumerate(strengths):
            axes[0, 1].text(i, v + 0.01, '.3f', ha='center')

    # Monthly sales pattern
    monthly_sales = analytics.sales.copy()
    monthly_sales['month'] = monthly_sales['date'].dt.month
    monthly_avg = monthly_sales.groupby('month')['sales'].mean()
    axes[1, 0].plot(monthly_avg.index, monthly_avg.values, marker='o', linewidth=2)
    axes[1, 0].set_title('Average Monthly Sales Pattern')
    axes[1, 0].set_xlabel('Month')
    axes[1, 0].set_ylabel('Average Sales ($)')
    axes[1, 0].set_xticks(range(1, 13))
    axes[1, 0].grid(True, alpha=0.3)

    # Sales distribution
    axes[1, 1].hist(analytics.sales['sales'], bins=30, alpha=0.7, edgecolor='black')
    axes[1, 1].axvline(analytics.sales['sales'].mean(), color='red', linestyle='--',
                      label=f'Mean: ${analytics.sales["sales"].mean():,.0f}')
    axes[1, 1].axvline(analytics.sales['sales'].median(), color='green', linestyle='--',
                      label=f'Median: ${analytics.sales["sales"].median():,.0f}')
    axes[1, 1].set_title('Sales Distribution')
    axes[1, 1].set_xlabel('Sales ($)')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].legend()

    plt.tight_layout()
    plt.savefig('sales_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

    # Forecast accuracy metrics
    plt.figure(figsize=(8, 6))
    metrics_names = ['r2_score', 'rmse', 'mae', 'mape']
    metrics_values = [metrics.get(name, 0) for name in metrics_names]
    bars = plt.bar(metrics_names, metrics_values, alpha=0.7, color=['blue', 'red', 'green', 'orange'])
    plt.title('Forecast Accuracy Metrics')
    plt.ylabel('Value')
    plt.xticks(rotation=45)

    for bar, value in zip(bars, metrics_values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                '.3f', ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig('forecast_metrics.png', dpi=300, bbox_inches='tight')
    plt.close()

def generate_comprehensive_report(analytics):
    """Generate comprehensive statistical report."""
    print("\n📋 GENERATING COMPREHENSIVE REPORT")
    print("-" * 35)

    # Get insights
    customers_segmented, _, cluster_stats = analytics.customer_segmentation(n_clusters=4)
    _, _, campaign_stats = analytics.campaign_performance_analysis()
    _, forecast_metrics, forecast_stats = analytics.sales_forecasting()

    with open('comprehensive_statistical_report.md', 'w') as f:
        f.write('# Marketing Analytics Comprehensive Statistical Report\n\n')
        f.write('Generated on: ' + pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S') + '\n\n')

        f.write('## Executive Summary\n\n')
        f.write(f'- **Total Customers**: {len(customers_segmented):,}\n')
        f.write(f'- **Customer Segments**: {len(customers_segmented["cluster"].unique())}\n')
        f.write(f'- **Total Campaigns**: {len(analytics.campaigns)}\n')
        f.write('.1f')
        f.write('.3f')
        f.write(f'- **Sales Stationary**: {forecast_stats["stationarity"]["is_stationary"]}\n\n')

        f.write('## Customer Analysis\n\n')
        f.write('### Segmentation Results\n\n')
        f.write(f'- **Number of Segments**: {cluster_stats["overall"]["n_clusters"]}\n')
        f.write('.3f')
        f.write(f'- **Within-Cluster Sum of Squares**: {cluster_stats["overall"]["wcss"]:,.2f}\n\n')

        f.write('### Segment Profiles\n\n')
        segment_summary = customers_segmented.groupby('cluster').agg({
            'age': ['mean', 'std'],
            'income': ['mean', 'std'],
            'purchase_frequency': ['mean', 'std'],
            'total_spent': ['mean', 'std', 'count']
        }).round(2)
        f.write(segment_summary.to_markdown() + '\n\n')

        f.write('## Campaign Analysis\n\n')
        f.write('### Performance Metrics\n\n')
        campaign_summary = analytics.campaigns.agg({
            'budget': ['sum', 'mean'],
            'revenue': ['sum', 'mean'],
            'roi': ['mean', 'std']
        }).round(2)
        f.write(campaign_summary.to_markdown() + '\n\n')

        f.write('### Channel Performance\n\n')
        channel_summary = analytics.campaigns.groupby('channel').agg({
            'budget': 'sum',
            'revenue': 'sum',
            'roi': 'mean'
        }).round(2)
        f.write(channel_summary.to_markdown() + '\n\n')

        if 'correlations' in campaign_stats:
            f.write('### Key Correlations\n\n')
            corr = campaign_stats['correlations']
            strong_corr = corr[(corr.abs() > 0.5) & (corr != 1.0)]
            if not strong_corr.empty:
                f.write('Strong correlations (|r| > 0.5):\n\n')
                for idx, row in strong_corr.iterrows():
                    for col, val in row.items():
                        if not pd.isna(val) and abs(val) > 0.5 and idx != col:
                            f.write(f'- {idx} ↔ {col}: {val:.3f}\n')
                f.write('\n')

        f.write('## Sales Analysis\n\n')
        f.write('### Forecasting Results\n\n')
        f.write(f'- **Forecast Method**: {forecast_metrics.get("method", "Unknown")}\n')
        f.write('.3f')
        f.write('.3f')
        f.write('.3f')
        f.write('.3f')
        f.write('\n')

        f.write('### Time Series Properties\n\n')
        f.write(f'- **Stationary**: {forecast_stats["stationarity"]["is_stationary"]}\n')
        f.write('.3f')
        f.write(f'- **Trend Significant**: {forecast_stats["trend"]["significant_trend"]}\n')
        f.write('.6f')
        f.write('\n')

        f.write('## Statistical Tests Summary\n\n')
        f.write('| Test | Result | Significance |\n')
        f.write('|------|--------|--------------|\n')
        f.write(f'| Customer Segments | ANOVA | {cluster_stats["overall"]["silhouette_score"] > 0.5} |\n')
        f.write(f'| Sales Trend | Linear Regression | {forecast_stats["trend"]["significant_trend"]} |\n')
        f.write(f'| Sales Stationarity | Augmented Dickey-Fuller | {forecast_stats["stationarity"]["is_stationary"]} |\n')
        f.write('\n')

        f.write('## Recommendations\n\n')
        f.write('### Marketing Strategy\n\n')

        # Best performing channel
        best_channel = analytics.campaigns.groupby('channel')['roi'].mean().idxmax()
        f.write(f'1. **Focus on {best_channel}**: Highest ROI channel\n')

        # Customer segments
        top_segment = customers_segmented.groupby('cluster')['total_spent'].mean().idxmax()
        f.write(f'2. **Target Segment {top_segment}**: Highest value customers\n')

        # Sales trends
        if forecast_stats['trend']['slope'] > 0:
            f.write('3. **Capitalize on growth**: Sales showing upward trend\n')
        else:
            f.write('3. **Address declining sales**: Implement recovery strategies\n')

        # Statistical insights
        if cluster_stats['overall']['silhouette_score'] > 0.7:
            f.write('4. **Strong segmentation**: Customer groups are well-defined\n')
        else:
            f.write('4. **Refine segmentation**: Consider alternative grouping methods\n')

        f.write('\n### Data-Driven Decisions\n\n')
        f.write('- Use statistical significance testing for all major decisions\n')
        f.write('- Monitor confidence intervals for key metrics\n')
        f.write('- Regularly update forecasts with new data\n')
        f.write('- A/B test campaign changes before full implementation\n\n')

        f.write('## Technical Notes\n\n')
        f.write('- All statistical tests use 95% confidence level\n')
        f.write('- Clustering validation uses silhouette analysis\n')
        f.write('- Forecasting includes confidence intervals where applicable\n')
        f.write('- Correlation analysis identifies key relationships\n\n')

        f.write('---\n*Report generated by Marketing Analytics Python Suite*')

    print("✓ Comprehensive report saved as 'comprehensive_statistical_report.md'")

if __name__ == "__main__":
    main()