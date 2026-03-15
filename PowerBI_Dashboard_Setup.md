# Marketing Analytics Power BI Dashboard Setup

This guide will help you create a comprehensive Marketing Analytics dashboard in Power BI using the data prepared by the Python scripts.

## Prerequisites

- Power BI Desktop (free download from Microsoft)
- Python environment with required packages installed
- Generated data files from `data_preparation_powerbi.py`

## Step 1: Run Data Preparation

First, execute the data preparation script:

```bash
python data_preparation_powerbi.py
```

This will create a `powerbi_data/` directory with all necessary CSV files.

## Step 2: Create Power BI File

1. Open Power BI Desktop
2. Click "Get data" → "Text/CSV"
3. Navigate to the `powerbi_data/` folder
4. Import all CSV files:
   - customers.csv
   - campaigns.csv
   - sales.csv
   - customer_segments.csv
   - campaign_metrics.csv
   - sales_forecast.csv
   - customer_summary.csv
   - campaign_channel_summary.csv
   - monthly_sales_summary.csv

## Step 3: Create Data Model

### Set Up Relationships

1. In the Model view, create the following relationships:
   - `customers[customer_id]` → `customer_segments[customer_id]`
   - `campaigns[campaign_id]` → `campaign_metrics[campaign_id]`
   - `sales[date]` → `monthly_sales_summary[month]` (create date table if needed)

### Create Date Table

```dax
Date Table =
CALENDAR(
    DATE(2023, 1, 1),
    DATE(2025, 12, 31)
)
```

Add columns:
```dax
Year = YEAR('Date Table'[Date])
Month = FORMAT('Date Table'[Date], "MMMM")
Month Number = MONTH('Date Table'[Date])
Quarter = "Q" & FORMAT('Date Table'[Date], "Q")
Week = WEEKNUM('Date Table'[Date])
```

## Step 4: Create Measures

### Customer Metrics
```dax
Total Customers = COUNTROWS(customers)

Average Age = AVERAGE(customers[age])

Average Income = AVERAGE(customers[income])

Customer Lifetime Value = SUM(customers[total_spent])
```

### Campaign Metrics
```dax
Total Budget = SUM(campaign_metrics[budget])

Total Revenue = SUM(campaign_metrics[revenue])

Overall ROI % = DIVIDE(([Total Revenue] - [Total Budget]), [Total Budget]) * 100

Average CTR % = AVERAGE(campaign_metrics[ctr])

Average Conversion Rate % = AVERAGE(campaign_metrics[conversion_rate])
```

### Sales Metrics
```dax
Total Sales = SUM(sales[sales])

Average Daily Sales = AVERAGE(sales[sales])

Sales Growth % = DIVIDE(([Total Sales] - CALCULATE([Total Sales], DATEADD('Date Table'[Date], -1, YEAR))), CALCULATE([Total Sales], DATEADD('Date Table'[Date], -1, YEAR))) * 100

Forecast Accuracy % = 1 - DIVIDE(ABS([Total Sales] - SUM(sales_forecast[forecasted_sales])), [Total Sales])
```

## Step 5: Create Dashboard Pages

### 1. Executive Overview
- KPI cards: Total Customers, Total Revenue, Overall ROI %, Total Sales
- Line chart: Sales trend over time
- Bar chart: Revenue by channel
- Pie chart: Customer distribution by region

### 2. Customer Analysis
- Scatter plot: Age vs Income by segment
- Bar chart: Customer count by segment
- Table: Segment profiles (avg age, income, purchase frequency, total spent)
- Map: Customer distribution by region

### 3. Campaign Performance
- KPI cards: Total Budget, Total Revenue, ROI %, CTR %
- Bar chart: ROI by channel
- Scatter plot: Budget vs Revenue (bubble size = conversions)
- Line chart: Campaign performance over time
- Table: Campaign metrics with conditional formatting

### 4. Sales Forecasting
- Line chart: Historical sales + forecast with confidence intervals
- KPI cards: Forecast accuracy, growth rate
- Waterfall chart: Sales variance analysis
- Trend analysis with statistical significance indicators

### 5. Statistical Insights
- Distribution plots for key metrics
- Correlation matrix heatmap
- Statistical test results
- Confidence intervals visualization

## Step 6: Add Visual Enhancements

### Conditional Formatting
- ROI %: Green > 20%, Yellow 10-20%, Red < 10%
- CTR %: Green > 2%, Yellow 1-2%, Red < 1%
- Sales growth: Green > 5%, Red < -5%

### Tooltips
Add rich tooltips showing:
- Statistical significance
- Confidence intervals
- Year-over-year comparisons
- Segment characteristics

### Slicers
- Date range slicer
- Channel filter
- Region filter
- Customer segment filter

## Step 7: Advanced Analytics

### Statistical Analysis
1. Create measures for statistical tests:
```dax
Correlation Age Income = CORRELATION(customers[age], customers[income])

T-Test Segments = T.TEST(customer_segments[total_spent], customer_segments[cluster] = 1, customer_segments[cluster] = 2)
```

### Predictive Analytics
1. Use Power BI's built-in forecasting
2. Add trend lines to scatter plots
3. Create what-if parameters for budget allocation

## Step 8: Publish and Share

1. Publish to Power BI Service
2. Set up data refresh schedule
3. Share with stakeholders
4. Create mobile-optimized views

## Data Refresh

To update the dashboard with new data:

1. Run `python data_preparation_powerbi.py` again
2. The CSV files in `powerbi_data/` will be updated
3. Refresh the Power BI dataset

## Customization

### Color Scheme
- Primary: #1f77b4 (blue)
- Secondary: #ff7f0e (orange)
- Success: #2ca02c (green)
- Warning: #d62728 (red)

### Icons and Images
- Use marketing-related icons from Power BI's icon library
- Add company logo to report header

## Troubleshooting

### Common Issues
1. **Data not loading**: Check file paths and CSV formatting
2. **Relationships not working**: Verify key columns have matching data types
3. **Measures showing errors**: Check for null values and division by zero
4. **Performance issues**: Consider aggregating data or using summarized tables

### Performance Optimization
- Use summarized tables for large datasets
- Limit date ranges in visuals
- Avoid complex calculated columns
- Use measures instead of calculated columns where possible

## Additional Resources

- [Power BI Documentation](https://docs.microsoft.com/en-us/power-bi/)
- [DAX Reference](https://docs.microsoft.com/en-us/dax/)
- [Power BI Community](https://community.powerbi.com/)

---

*Generated for Marketing Analytics Capstone Project*