# User Guide - Anomaly Detection System

## Overview

The Anomaly Detection System is designed to help organizations monitor their weekly sales data and automatically identify unusual patterns or outliers that may require attention. The system uses advanced statistical algorithms to detect anomalies and provides a user-friendly interface for managing sales data and responding to detected anomalies.

## Getting Started

### Logging In

1. Navigate to the application URL (e.g., http://localhost:3000)
2. Click on the login form
3. Enter your credentials:
   - **Email**: Your registered email address
   - **Password**: Your password
4. Click "Sign in"

**Default Admin Credentials** (for initial setup):
- Email: `admin@example.com`
- Password: `admin123`

### Creating an Account

If you don't have an account:
1. Click "create a new account" on the login page
2. Fill in your details:
   - Full Name
   - Email Address
   - Password (minimum 6 characters)
   - Confirm Password
3. Click "Create account"
4. You'll be redirected to the login page after successful registration

## Main Features

### Dashboard

The Dashboard provides an overview of your sales data and anomaly detection status.

#### Key Metrics
- **Total Sales**: Sum of all sales in the selected time period
- **Average Sales**: Average weekly sales amount
- **Active Anomalies**: Number of unresolved anomalies
- **Total Anomalies**: Total number of detected anomalies

#### Visualizations
- **Sales Trend Chart**: Line chart showing sales over time
- **Sales by Region**: Bar chart breaking down sales by geographic region
- **Anomaly Types**: Pie chart showing distribution of anomaly types

#### Controls
- **Time Range Filter**: Select from last 7, 30, or 90 days
- **Run Detection**: Manually trigger anomaly detection on current data

### Sales Data Management

#### Viewing Sales Data
1. Navigate to "Sales Data" from the sidebar
2. View all sales records in a table format
3. Use filters to narrow down data:
   - **Region**: Filter by specific geographic region
   - **Start Date**: Show data from a specific date onwards
   - **End Date**: Show data up to a specific date

#### Adding Sales Data
1. Click the "Add Sales Data" button
2. Fill in the required information:
   - **Week Ending Date**: The last day of the sales week
   - **Sales Amount**: Total sales for that week (in dollars)
   - **Region**: Geographic region for the sales
   - **Product Category**: (Optional) Product category
3. Click "Add Sales Data"

#### Data Format
- **Week Ending**: Should be the Sunday of each week
- **Sales Amount**: Positive number, supports decimals
- **Region**: Text field for geographic identifier
- **Product Category**: Optional classification

### Anomaly Detection

#### Understanding Anomaly Types

The system detects several types of anomalies:

1. **High**: Sales significantly above normal levels
2. **Low**: Sales significantly below normal levels  
3. **Pattern**: Unusual patterns compared to historical seasonality
4. **Trend High**: Unusual upward trend changes
5. **Trend Low**: Unusual downward trend changes

#### Detection Process

The system uses multiple statistical methods:
- **Z-Score Analysis**: Identifies outliers based on standard deviations
- **Seasonal Analysis**: Compares current values to historical seasonal patterns
- **Trend Analysis**: Detects unusual changes in sales trends

#### Running Detection
1. Navigate to "Anomalies" from the sidebar
2. Set detection parameters (optional):
   - **Region**: Limit detection to specific region
   - **Start Date**: Only analyze data from this date
   - **End Date**: Only analyze data up to this date
3. Click "Run Detection"

#### Managing Anomalies

For each detected anomaly, you can:

1. **Acknowledge**: Mark that you've seen and reviewed the anomaly
2. **Resolve**: Mark the anomaly as resolved/handled

#### Anomaly Status Workflow
- **Active** → **Acknowledged** → **Resolved**
- You can skip "Acknowledged" and go directly to "Resolved"

#### Anomaly Information

Each anomaly shows:
- **Anomaly Type**: Category of the anomaly
- **Status**: Current handling status
- **Description**: Detailed explanation of what was detected
- **Anomaly Score**: Numerical measure of how unusual the data point is
- **Confidence**: System's confidence in the detection (0-100%)
- **Detection Date**: When the anomaly was identified
- **Related Sales Data**: The specific sales record that triggered the anomaly

## Best Practices

### Data Entry
1. **Consistent Timing**: Enter data for the same day each week
2. **Complete Data**: Ensure all regions are represented
3. **Accurate Amounts**: Double-check sales figures before entry
4. **Regular Updates**: Add new data weekly for best detection

### Anomaly Management
1. **Prompt Review**: Check for new anomalies regularly
2. **Investigation**: Research the cause of each anomaly
3. **Documentation**: Keep notes on anomaly causes and resolutions
4. **Pattern Recognition**: Look for recurring anomaly patterns

### Detection Settings
1. **Regular Runs**: Run detection weekly after new data entry
2. **Historical Analysis**: Periodically run detection on historical data
3. **Regional Focus**: Use region filters for targeted analysis

## Interpreting Results

### Anomaly Scores
- **Score > 3.0**: Very high confidence anomaly
- **Score 2.0-3.0**: High confidence anomaly  
- **Score 1.5-2.0**: Moderate confidence anomaly
- **Score < 1.5**: Low confidence (may be false positive)

### Confidence Levels
- **>90%**: Very reliable detection
- **70-90%**: Reliable detection
- **50-70%**: Moderate reliability
- **<50%**: Low reliability (investigate carefully)

### Common Anomaly Causes
1. **Seasonal Events**: Holidays, sales events, weather
2. **Market Changes**: New competitors, economic conditions
3. **Operational Issues**: Supply chain problems, staffing changes
4. **Data Errors**: Incorrect data entry, system issues

## Troubleshooting

### Common Issues

#### No Anomalies Detected
- Ensure you have enough data (minimum 4 data points)
- Check if sales amounts vary significantly
- Verify data is from different time periods

#### Too Many False Positives
- Review data for entry errors
- Consider if business conditions have changed
- Check for unusual one-time events

#### Missing Data
- Verify all regions are entering data consistently
- Check for gaps in weekly data entry
- Ensure date formats are correct

### Getting Help

1. **Check the logs**: System administrators can review application logs
2. **Verify data**: Ensure sales data is accurate and complete
3. **Contact support**: Reach out to your system administrator

## Security and Privacy

### Data Protection
- All data is encrypted in transit and at rest
- User authentication is required for all access
- Audit logs track all user actions

### User Responsibilities
1. **Secure Passwords**: Use strong, unique passwords
2. **Account Security**: Don't share login credentials
3. **Data Accuracy**: Ensure all entered data is accurate
4. **Regular Logout**: Log out when finished using the system

## Advanced Features

### Data Export
- Sales data can be exported through the API
- Anomaly reports can be generated programmatically
- Integration with business intelligence tools is possible

### API Access
- RESTful API available for integration
- Authentication required for all API calls
- Full documentation available at `/docs` endpoint

### Customization
- Anomaly detection thresholds can be adjusted
- Additional data fields can be configured
- Custom reporting capabilities available

## Frequently Asked Questions

**Q: How often should I run anomaly detection?**
A: Weekly, after adding new sales data, or whenever you suspect unusual activity.

**Q: What should I do when an anomaly is detected?**
A: Investigate the cause, document findings, and mark as acknowledged or resolved.

**Q: Can I delete or modify sales data?**
A: Contact your system administrator for data modifications to maintain audit integrity.

**Q: How far back does the system analyze data?**
A: The system analyzes all available historical data for pattern recognition.

**Q: What happens if I don't acknowledge anomalies?**
A: They remain active but don't affect system functionality - acknowledgment is for tracking purposes.