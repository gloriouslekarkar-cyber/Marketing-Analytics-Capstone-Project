import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Try to import statsmodels, but continue if not available
try:
    import statsmodels.api as sm
    HAS_STATSMODELS = True
except ImportError:
    HAS_STATSMODELS = False
    print("Warning: statsmodels not available. Some advanced features disabled.")

try:
    from statsmodels.tsa.arima.model import ARIMA
    from statsmodels.tsa.stattools import adfuller
    HAS_ARIMA = True
except ImportError:
    HAS_ARIMA = False

class MarketingAnalytics:
    """
    Comprehensive marketing analytics class with advanced statistical analysis
    for customer segmentation, campaign analysis, sales forecasting, and ROI calculations.
    Designed for integration with Power BI dashboards.
    """

    def __init__(self):
        """Initialize the marketing analytics class."""
        self.customers = None
        self.campaigns = None
        self.sales = None
        self.customer_segments = None
        self.campaign_metrics = None
        self.sales_forecast = None

    def load_sample_data(self):
        """
        Generate sample marketing data for demonstration.

        Returns:
            tuple: (customers_df, campaigns_df, sales_df)
        """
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
            'sales': np.random.normal(10000, 2000, len(dates)) +
                    np.sin(np.arange(len(dates)) * 2 * np.pi / 365) * 3000,
            'orders': np.random.poisson(50, len(dates)),
            'customers': np.random.poisson(30, len(dates))
        })

        self.customers = customers
        self.campaigns = campaigns
        self.sales = sales

        return customers, campaigns, sales

    def save_data_to_csv(self, output_dir='.'):
        """
        Save the loaded dataframes to CSV files.

        Args:
            output_dir (str): Directory to save CSV files (default: current directory)
        """
        if self.customers is None or self.campaigns is None or self.sales is None:
            raise ValueError("Data not loaded. Call load_sample_data() first.")

        import os
        os.makedirs(output_dir, exist_ok=True)

        self.customers.to_csv(os.path.join(output_dir, 'customers.csv'), index=False)
        self.campaigns.to_csv(os.path.join(output_dir, 'campaigns.csv'), index=False)
        self.sales.to_csv(os.path.join(output_dir, 'sales.csv'), index=False)

        print(f"CSV files saved to {output_dir}")

    def customer_segmentation(self, n_clusters=3):
        """
        Perform customer segmentation using K-means clustering with statistical validation.

        Args:
            n_clusters (int): Number of customer segments

        Returns:
            tuple: (segmented_customers_df, cluster_profiles_df, cluster_stats_dict)
        """
        if self.customers is None:
            raise ValueError("Customer data not loaded. Call load_sample_data() first.")

        # Select features for clustering
        features = ['age', 'income', 'purchase_frequency', 'total_spent']
        X = self.customers[features]

        # Statistical summary of features
        feature_stats = X.describe()

        # Check for correlations
        correlation_matrix = X.corr()

        # Standardize features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        # Perform clustering
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        clusters = kmeans.fit_predict(X_scaled)

        # Add cluster labels to customer data
        customers_segmented = self.customers.copy()
        customers_segmented['cluster'] = clusters

        # Create cluster profiles with statistical measures
        cluster_profiles = customers_segmented.groupby('cluster')[features].agg([
            'mean', 'std', 'min', 'max', 'count'
        ]).round(2)

        # Statistical tests between clusters
        cluster_stats = {}
        for feature in features:
            # ANOVA test for differences between clusters
            groups = [customers_segmented[customers_segmented['cluster'] == i][feature]
                     for i in range(n_clusters)]
            f_stat, p_value = stats.f_oneway(*groups)
            cluster_stats[feature] = {
                'f_statistic': f_stat,
                'p_value': p_value,
                'significant': p_value < 0.05
            }

        # Calculate cluster centroids and within-cluster sum of squares
        centroids = kmeans.cluster_centers_
        wcss = kmeans.inertia_

        # Silhouette score for cluster quality
        from sklearn.metrics import silhouette_score
        silhouette_avg = silhouette_score(X_scaled, clusters)

        cluster_stats['overall'] = {
            'silhouette_score': silhouette_avg,
            'wcss': wcss,
            'n_clusters': n_clusters
        }

        self.customer_segments = customers_segmented

        return customers_segmented, cluster_profiles, cluster_stats

    def campaign_performance_analysis(self):
        """
        Analyze campaign performance metrics with statistical significance testing.

        Returns:
            tuple: (campaign_metrics_df, channel_performance_df, statistical_tests_dict)
        """
        if self.campaigns is None:
            raise ValueError("Campaign data not loaded. Call load_sample_data() first.")

        campaigns = self.campaigns.copy()

        # Calculate performance metrics
        campaigns['ctr'] = (campaigns['clicks'] / campaigns['impressions']) * 100
        campaigns['conversion_rate'] = (campaigns['conversions'] / campaigns['clicks']) * 100
        campaigns['cpa'] = campaigns['budget'] / campaigns['conversions']
        campaigns['roi'] = ((campaigns['revenue'] - campaigns['budget']) / campaigns['budget']) * 100
        campaigns['cpm'] = (campaigns['budget'] / campaigns['impressions']) * 1000

        # Channel performance summary with confidence intervals
        channel_perf = campaigns.groupby('channel').agg({
            'budget': ['sum', 'mean', 'std'],
            'revenue': ['sum', 'mean', 'std'],
            'ctr': ['mean', 'std'],
            'conversion_rate': ['mean', 'std'],
            'roi': ['mean', 'std', 'min', 'max']
        }).round(2)

        # Statistical tests between channels
        statistical_tests = {}

        # T-test for ROI differences between top two channels
        channels = campaigns['channel'].unique()
        if len(channels) >= 2:
            channel1, channel2 = channels[:2]
            roi1 = campaigns[campaigns['channel'] == channel1]['roi']
            roi2 = campaigns[campaigns['channel'] == channel2]['roi']

            t_stat, p_value = stats.ttest_ind(roi1, roi2)
            statistical_tests['roi_comparison'] = {
                'channels': [channel1, channel2],
                't_statistic': t_stat,
                'p_value': p_value,
                'significant': p_value < 0.05
            }

        # Correlation analysis
        numeric_cols = ['budget', 'impressions', 'clicks', 'conversions', 'revenue', 'ctr', 'conversion_rate', 'roi']
        correlation_matrix = campaigns[numeric_cols].corr()

        # Regression analysis: ROI prediction - only if statsmodels available
        if HAS_STATSMODELS:
            try:
                X_reg = campaigns[['budget', 'impressions', 'ctr', 'conversion_rate']]
                X_reg = sm.add_constant(X_reg)
                y_reg = campaigns['roi']
                model = sm.OLS(y_reg, X_reg).fit()
                statistical_tests['roi_regression'] = {
                    'r_squared': model.rsquared,
                    'f_statistic': model.fvalue,
                    'p_value': model.f_pvalue,
                    'coefficients': model.params.to_dict()
                }
            except:
                statistical_tests['roi_regression'] = {'error': 'Regression failed'}
        else:
            # Simple correlation as alternative
            corr_budget_roi = campaigns['budget'].corr(campaigns['roi'])
            corr_impressions_roi = campaigns['impressions'].corr(campaigns['roi'])
            statistical_tests['roi_regression'] = {
                'note': 'statsmodels not available',
                'budget_roi_correlation': corr_budget_roi,
                'impressions_roi_correlation': corr_impressions_roi
            }

        # Confidence intervals for key metrics
        confidence_intervals = {}
        for metric in ['roi', 'ctr', 'conversion_rate']:
            data = campaigns[metric].dropna()
            mean = data.mean()
            sem = stats.sem(data)
            ci = stats.t.interval(0.95, len(data)-1, loc=mean, scale=sem)
            confidence_intervals[metric] = {
                'mean': mean,
                'ci_lower': ci[0],
                'ci_upper': ci[1]
            }

        statistical_tests['confidence_intervals'] = confidence_intervals
        statistical_tests['correlations'] = correlation_matrix

        self.campaign_metrics = campaigns

        return campaigns, channel_perf, statistical_tests

    def sales_forecasting(self, forecast_periods=12, method='linear'):
        """
        Perform sales forecasting using multiple statistical methods.

        Args:
            forecast_periods (int): Number of periods to forecast
            method (str): Forecasting method ('linear', 'arima', 'exponential')

        Returns:
            tuple: (forecast_df, metrics_dict, statistical_tests_dict)
        """
        if self.sales is None:
            raise ValueError("Sales data not loaded. Call load_sample_data() first.")

        # Prepare weekly sales data
        sales_weekly = self.sales.set_index('date').resample('W')['sales'].sum().reset_index()

        # Statistical tests for time series
        statistical_tests = {}

        # Stationarity test (Augmented Dickey-Fuller) - only if available
        if HAS_ARIMA:
            try:
                adf_result = adfuller(sales_weekly['sales'])
                statistical_tests['stationarity'] = {
                    'adf_statistic': adf_result[0],
                    'p_value': adf_result[1],
                    'critical_values': adf_result[4],
                    'is_stationary': adf_result[1] < 0.05
                }
            except:
                statistical_tests['stationarity'] = {'is_stationary': False, 'error': 'ADF test failed'}
        else:
            statistical_tests['stationarity'] = {'is_stationary': False, 'note': 'statsmodels not available'}

        # Trend analysis
        from scipy.stats import linregress
        x = np.arange(len(sales_weekly))
        slope, intercept, r_value, p_value, std_err = linregress(x, sales_weekly['sales'])
        statistical_tests['trend'] = {
            'slope': slope,
            'intercept': intercept,
            'r_squared': r_value**2,
            'p_value': p_value,
            'significant_trend': p_value < 0.05
        }

        # Seasonal decomposition - only if available
        if HAS_STATSMODELS:
            try:
                from statsmodels.tsa.seasonal import seasonal_decompose
                decomposition = seasonal_decompose(sales_weekly['sales'], model='additive', period=4)  # Quarterly seasonality
                statistical_tests['seasonal'] = {
                    'trend_strength': np.var(decomposition.trend.dropna()) / np.var(sales_weekly['sales']),
                    'seasonal_strength': np.var(decomposition.seasonal.dropna()) / np.var(sales_weekly['sales']),
                    'residual_strength': np.var(decomposition.resid.dropna()) / np.var(sales_weekly['sales'])
                }
            except:
                statistical_tests['seasonal'] = {'error': 'Seasonal decomposition failed'}
        else:
            statistical_tests['seasonal'] = {'note': 'statsmodels not available'}

        # Forecasting based on method
        if method == 'linear':
            # Linear regression forecast
            X = np.arange(len(sales_weekly)).reshape(-1, 1)
            y = sales_weekly['sales'].values

            model = LinearRegression()
            model.fit(X, y)

            y_pred = model.predict(X)
            future_X = np.arange(len(sales_weekly), len(sales_weekly) + forecast_periods).reshape(-1, 1)
            forecast_values = model.predict(future_X)

            metrics = {
                'method': 'linear_regression',
                'r2_score': r2_score(y, y_pred),
                'rmse': np.sqrt(mean_squared_error(y, y_pred)),
                'mae': np.mean(np.abs(y - y_pred)),
                'mape': np.mean(np.abs((y - y_pred) / y)) * 100
            }

        elif method == 'arima':
            # ARIMA forecast
            try:
                model = ARIMA(sales_weekly['sales'], order=(1, 1, 1))
                model_fit = model.fit()

                forecast_obj = model_fit.forecast(steps=forecast_periods)
                forecast_values = forecast_obj.values
                y_pred = model_fit.fittedvalues

                metrics = {
                    'method': 'arima',
                    'aic': model_fit.aic,
                    'bic': model_fit.bic,
                    'rmse': np.sqrt(mean_squared_error(sales_weekly['sales'][1:], y_pred[1:])),
                    'mae': np.mean(np.abs(sales_weekly['sales'][1:] - y_pred[1:]))
                }
            except:
                # Fallback to linear if ARIMA fails
                method = 'linear'
                X = np.arange(len(sales_weekly)).reshape(-1, 1)
                y = sales_weekly['sales'].values
                model = LinearRegression()
                model.fit(X, y)
                y_pred = model.predict(X)
                future_X = np.arange(len(sales_weekly), len(sales_weekly) + forecast_periods).reshape(-1, 1)
                forecast_values = model.predict(future_X)
                metrics = {
                    'method': 'linear_regression_fallback',
                    'r2_score': r2_score(y, y_pred),
                    'rmse': np.sqrt(mean_squared_error(y, y_pred))
                }

        else:  # exponential smoothing
            try:
                from statsmodels.tsa.holtwinters import ExponentialSmoothing
                model = ExponentialSmoothing(sales_weekly['sales'], trend='add', seasonal='add', seasonal_periods=4)
                model_fit = model.fit()

                forecast_obj = model_fit.forecast(forecast_periods)
                forecast_values = forecast_obj.values
                y_pred = model_fit.fittedvalues

                metrics = {
                    'method': 'exponential_smoothing',
                    'rmse': np.sqrt(mean_squared_error(sales_weekly['sales'], y_pred)),
                    'mae': np.mean(np.abs(sales_weekly['sales'] - y_pred))
                }
            except:
                # Fallback to linear
                method = 'linear'
                X = np.arange(len(sales_weekly)).reshape(-1, 1)
                y = sales_weekly['sales'].values
                model = LinearRegression()
                model.fit(X, y)
                y_pred = model.predict(X)
                future_X = np.arange(len(sales_weekly), len(sales_weekly) + forecast_periods).reshape(-1, 1)
                forecast_values = model.predict(future_X)
                metrics = {
                    'method': 'linear_regression_fallback',
                    'r2_score': r2_score(y, y_pred),
                    'rmse': np.sqrt(mean_squared_error(y, y_pred))
                }

        # Create forecast dataframe
        forecast_dates = pd.date_range(
            sales_weekly['date'].iloc[-1] + pd.Timedelta(days=7),
            periods=forecast_periods,
            freq='W'
        )

        forecast_df = pd.DataFrame({
            'date': forecast_dates,
            'forecasted_sales': forecast_values,
            'method': method
        })

        # Add prediction intervals (simplified)
        if 'r2_score' in metrics:
            std_error = np.std(y - y_pred)
            forecast_df['lower_bound'] = forecast_values - 1.96 * std_error
            forecast_df['upper_bound'] = forecast_values + 1.96 * std_error

        self.sales_forecast = forecast_df

        return forecast_df, metrics, statistical_tests

    def calculate_roi(self, budget, impressions, ctr, conversion_rate,
                     avg_order_value, customer_lifetime_value, repeat_purchase_rate):
        """
        Calculate comprehensive marketing ROI.

        Args:
            budget (float): Campaign budget
            impressions (int): Expected impressions
            ctr (float): Click-through rate (decimal)
            conversion_rate (float): Conversion rate (decimal)
            avg_order_value (float): Average order value
            customer_lifetime_value (float): Customer lifetime value
            repeat_purchase_rate (float): Repeat purchase rate (decimal)

        Returns:
            dict: ROI calculation results
        """
        # Calculate funnel metrics
        clicks = impressions * ctr
        conversions = clicks * conversion_rate

        # Calculate revenue
        initial_revenue = conversions * avg_order_value
        repeat_revenue = conversions * customer_lifetime_value * repeat_purchase_rate
        total_revenue = initial_revenue + repeat_revenue

        # Calculate ROI
        roi_percentage = ((total_revenue - budget) / budget) * 100

        results = {
            'clicks': clicks,
            'conversions': conversions,
            'initial_revenue': initial_revenue,
            'repeat_revenue': repeat_revenue,
            'total_revenue': total_revenue,
            'roi_percentage': roi_percentage
        }

        return results

    def export_for_powerbi(self, output_dir='powerbi_data'):
        """
        Export all processed data to CSV files for Power BI consumption.

        Args:
            output_dir (str): Directory to save CSV files
        """
        import os
        os.makedirs(output_dir, exist_ok=True)

        # Export raw data
        if self.customers is not None:
            self.customers.to_csv(os.path.join(output_dir, 'customers.csv'), index=False)

        if self.campaigns is not None:
            self.campaigns.to_csv(os.path.join(output_dir, 'campaigns.csv'), index=False)

        if self.sales is not None:
            self.sales.to_csv(os.path.join(output_dir, 'sales.csv'), index=False)

        # Export processed data
        if self.customer_segments is not None:
            self.customer_segments.to_csv(os.path.join(output_dir, 'customer_segments.csv'), index=False)

        if self.campaign_metrics is not None:
            self.campaign_metrics.to_csv(os.path.join(output_dir, 'campaign_metrics.csv'), index=False)

        if self.sales_forecast is not None:
            self.sales_forecast.to_csv(os.path.join(output_dir, 'sales_forecast.csv'), index=False)

        # Create summary tables for Power BI relationships
        if self.customers is not None and self.customer_segments is not None:
            # Customer summary by segment and region
            customer_summary = self.customer_segments.groupby(['cluster', 'region']).agg({
                'customer_id': 'count',
                'age': 'mean',
                'income': 'mean',
                'purchase_frequency': 'mean',
                'total_spent': 'sum'
            }).round(2).reset_index()
            customer_summary.to_csv(os.path.join(output_dir, 'customer_summary.csv'), index=False)

        if self.campaigns is not None and self.campaign_metrics is not None:
            # Campaign summary by channel and time
            campaign_summary = self.campaign_metrics.copy()
            campaign_summary['month'] = campaign_summary['start_date'].dt.to_period('M').astype(str)
            campaign_channel_summary = campaign_summary.groupby(['channel', 'month']).agg({
                'budget': 'sum',
                'revenue': 'sum',
                'roi': 'mean',
                'ctr': 'mean',
                'conversion_rate': 'mean'
            }).round(2).reset_index()
            campaign_channel_summary.to_csv(os.path.join(output_dir, 'campaign_channel_summary.csv'), index=False)

        if self.sales is not None:
            # Sales summary by month
            sales_summary = self.sales.copy()
            sales_summary['month'] = sales_summary['date'].dt.to_period('M').astype(str)
            monthly_sales = sales_summary.groupby('month').agg({
                'sales': 'sum',
                'orders': 'sum',
                'customers': 'sum'
            }).round(2).reset_index()
            monthly_sales.to_csv(os.path.join(output_dir, 'monthly_sales_summary.csv'), index=False)

        print(f"Data exported to {output_dir} for Power BI consumption")
        return output_dir