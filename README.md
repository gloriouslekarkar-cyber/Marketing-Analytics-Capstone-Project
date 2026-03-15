# Marketing Analytics Capstone Project

A comprehensive marketing analytics solution built with Python, featuring advanced statistical analysis, data visualization, and Power BI integration.

## 🚀 Features

### Core Analytics
- **Customer Segmentation**: K-means clustering with statistical validation
- **Campaign Performance**: ROI analysis with confidence intervals
- **Sales Forecasting**: Multiple methods (Linear, Exponential Smoothing)
- **Statistical Testing**: Hypothesis testing, correlation analysis, significance testing

### Data Processing
- **Pandas & NumPy**: Advanced data manipulation and numerical computing
- **Statistical Analysis**: SciPy and StatsModels for comprehensive statistics
- **Data Validation**: Automated data quality checks and preprocessing

### Visualization & Reporting
- **Matplotlib & Seaborn**: Statistical plots and data visualization
- **Power BI Integration**: Automated data export for business intelligence dashboards
- **Interactive Dashboards**: Streamlit-based web application

## 📊 Technology Stack

- **Python** - Core programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **SciPy** - Scientific computing and statistical functions
- **StatsModels** - Statistical modeling and testing
- **Scikit-learn** - Machine learning algorithms
- **Matplotlib** - Data visualization
- **Seaborn** - Statistical data visualization
- **Plotly** - Interactive visualizations
- **Streamlit** - Web application framework
- **Power BI** - Business intelligence and dashboarding

## 🏗️ Project Structure

```
capstone_marketing/
├── app.py                          # Streamlit web dashboard
├── marketing_analytics.py          # Core analytics class
├── marketing_dashboard.py          # Alternative dashboard
├── advanced_analytics.py           # Advanced statistical analysis
├── data_preparation_powerbi.py     # Power BI data preparation
├── requirements.txt                # Python dependencies
├── PowerBI_Dashboard_Setup.md      # Power BI setup guide
├── customers.csv                   # Customer data
├── campaigns.csv                   # Campaign data
├── sales.csv                       # Sales data
├── README.md                       # This file
└── notebooks/
    ├── marketing_dashboard_colab.ipynb
    └── run_in_colab.ipynb
```

## 🛠️ Installation

1. **Clone or download** the project files

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv myenv
   myenv\Scripts\activate  # Windows
   # source myenv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Option 1: Advanced Statistical Analysis
```bash
python advanced_analytics.py
```
This generates comprehensive statistical reports, visualizations, and Power BI-ready data.

### Option 2: Power BI Data Preparation
```bash
python data_preparation_powerbi.py
```
Prepares and exports all data for Power BI consumption.

### Option 3: Interactive Web Dashboard
```bash
streamlit run app.py
```
Launches the Streamlit web application for interactive analysis.

### Option 4: Alternative Dashboard
```bash
streamlit run marketing_dashboard.py
```
Runs an alternative dashboard interface.

## 📈 Analysis Capabilities

### Customer Analytics
- **Segmentation**: K-means clustering with silhouette analysis
- **Statistical Validation**: ANOVA tests between segments
- **Profile Analysis**: Demographic and behavioral profiling
- **Regional Analysis**: Geographic customer distribution

### Campaign Analytics
- **Performance Metrics**: CTR, conversion rate, CPA, ROI
- **Channel Analysis**: Performance comparison across channels
- **Statistical Testing**: T-tests, correlation analysis
- **Confidence Intervals**: Uncertainty quantification

### Sales Analytics
- **Time Series Analysis**: Stationarity testing, trend analysis
- **Forecasting**: Linear regression, ARIMA, exponential smoothing
- **Seasonal Decomposition**: Trend, seasonal, and residual components
- **Accuracy Metrics**: R², adjusted R²

## 📊 Power BI Integration

1. **Run data preparation**:
   ```bash
   python data_preparation_powerbi.py
   ```

2. **Import CSV files** from the `powerbi_data/` directory into Power BI

3. **Follow the setup guide** in `PowerBI_Dashboard_Setup.md`

4. **Create relationships** between data tables

5. **Build dashboards** with pre-calculated measures

## 📋 Generated Outputs

### Data Files
- `powerbi_data/customers.csv` - Customer data with segments
- `powerbi_data/campaigns.csv` - Campaign performance data
- `powerbi_data/sales.csv` - Sales transaction data
- `powerbi_data/sales_forecast.csv` - Forecasted sales data

### Reports
- `statistical_report.txt` - Key statistical findings
- `comprehensive_statistical_report.md` - Detailed analysis report

### Visualizations
- `customer_analysis.png` - Customer segmentation plots
- `campaign_analysis.png` - Campaign performance visualizations
- `sales_analysis.png` - Sales forecasting and analysis
- `reference_plots.png` - Summary visualizations

## 🔬 Statistical Methods

### Hypothesis Testing
- **ANOVA**: Compare means across customer segments
- **T-tests**: Compare campaign performance between channels
- **Stationarity Tests**: Augmented Dickey-Fuller for time series
- **Correlation Tests**: Pearson correlation coefficients

### Predictive Modeling
- **Linear Regression**: Sales forecasting and trend analysis
- **ARIMA**: Advanced time series forecasting
- **K-means Clustering**: Customer segmentation
- **Confidence Intervals**: Prediction uncertainty

### Validation Metrics
- **Silhouette Score**: Clustering quality assessment
- **R² Score**: Model goodness of fit
- **RMSE/MAE**: Forecast accuracy measures
- **Cross-validation**: Model validation techniques

## 📈 Key Metrics

### Customer Metrics
- Customer lifetime value (CLV)
- Purchase frequency and recency
- Segment characteristics and profiles
- Regional distribution and preferences

### Campaign Metrics
- Return on ad spend (ROAS)
- Cost per acquisition (CPA)
- Click-through rate (CTR)
- Conversion rate optimization

### Sales Metrics
- Monthly/quarterly growth rates
- Seasonal patterns and trends
- Forecast accuracy and bias
- Customer acquisition cost

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add statistical validation for new features
5. Update documentation
6. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built for marketing analytics education and practical application
- Incorporates industry-standard statistical methods
- Designed for integration with modern BI tools
- Focus on data-driven marketing decisions

## 📞 Support

For questions or issues:
1. Check the statistical_report.txt for analysis details
2. Review PowerBI_Dashboard_Setup.md for BI integration
3. Examine the comprehensive_statistical_report.md for methodology
4. Run advanced_analytics.py for detailed diagnostics

---

**Empowering data-driven marketing decisions through advanced analytics**