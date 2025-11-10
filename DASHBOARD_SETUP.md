# Dashboard Setup Guide

This guide will help you configure Databricks dashboards in your app.

## Overview

Your app now supports:
- **AI Assistant Tab**: Chat with your ingredient expert agent
- **Up to 4 Dashboard Tabs**: Embed Databricks dashboards for analytics and insights

## Quick Setup

### Step 1: Get Dashboard Embed URLs

1. Go to your Databricks workspace
2. Navigate to **Dashboards** in the left sidebar
3. Open the dashboard you want to embed
4. Click the **Share** button (top-right)
5. Select **Embed** option
6. Click **Copy embed link**

The URL should look like:
```
https://your-workspace.cloud.databricks.com/embed/dashboardsv3/01ef1234abcd5678
```

### Step 2: Configure app.yaml

Edit your `app.yaml` file and add the dashboard URLs:

```yaml
env:
  - name: "DASHBOARD_1_URL"
    value: "https://your-workspace.cloud.databricks.com/embed/dashboardsv3/YOUR-DASHBOARD-ID-1"
  
  - name: "DASHBOARD_1_NAME"
    value: "Ingredient Analytics"  # Customize the tab name
  
  - name: "DASHBOARD_2_URL"
    value: "https://your-workspace.cloud.databricks.com/embed/dashboardsv3/YOUR-DASHBOARD-ID-2"
  
  - name: "DASHBOARD_2_NAME"
    value: "Product Insights"
```

### Step 3: Local Development

For local testing, create a `.env` file:

```bash
# .env file
SERVING_ENDPOINT=your-endpoint-name
DASHBOARD_1_URL=https://your-workspace.cloud.databricks.com/embed/dashboardsv3/dashboard-id-1
DASHBOARD_1_NAME=Ingredient Analytics
DASHBOARD_2_URL=https://your-workspace.cloud.databricks.com/embed/dashboardsv3/dashboard-id-2
DASHBOARD_2_NAME=Product Insights
```

### Step 4: Deploy

Deploy your app to Databricks:

```bash
databricks apps deploy your-app-name
```

## Features

### Dynamic Tab Loading
- Only configured dashboards appear as tabs
- Empty dashboard URLs show helpful setup instructions
- Professional error handling

### Responsive Design
- Dashboards automatically resize to fit the screen
- Mobile-friendly navigation
- Smooth tab transitions

### Loading States
- Spinner displays while dashboards load
- Lazy loading for better performance
- `allow="fullscreen"` attribute for full-screen dashboard viewing

### Security
- Proper iframe sandboxing
- CSP-compliant embedding
- Respects Databricks authentication

## Dashboard Recommendations

### For Ingredient Analytics:
- Product ingredient breakdowns
- Allergen distribution charts
- Nutritional analysis

### For Product Insights:
- Sales trends
- Product category analysis
- Geographic distribution

### For Allergen Reports:
- Allergen tracking across products
- Compliance metrics
- Alert summaries

### For Compliance Dashboard:
- Regulatory status
- Audit trails
- Certification tracking

## Customization

### Change Tab Names
Edit the `DASHBOARD_X_NAME` environment variables in `app.yaml`

### Change Tab Icons
Edit the `icon_map` in `app.py`:

```python
icon_map = {
    'dashboard_1': '📊',  # Your custom emoji
    'dashboard_2': '📈',
    'dashboard_3': '💡',
    'dashboard_4': '📋',
}
```

### Adjust Dashboard Height
Edit the iframe height in `app.py`:

```python
'height': 'calc(100vh - 200px)',  # Adjust the 200px value
```

## Troubleshooting

### Dashboard Not Loading?
1. **Check URL**: Ensure you copied the embed URL, not the regular dashboard URL
2. **Permissions**: Verify you have view access to the dashboard
3. **Authentication**: Make sure you're logged into Databricks
4. **Network**: Check for firewall or proxy issues

### Tab Not Appearing?
- Verify the `DASHBOARD_X_URL` environment variable is set
- Check for typos in the environment variable name
- Restart the app after updating `app.yaml`

### Iframe Blocked?
- Some corporate networks block iframes
- Check your browser console for CSP errors
- Contact your IT team if needed

## Advanced Configuration

### Add More Dashboards
1. Add new environment variables in `app.yaml`:
   ```yaml
   - name: "DASHBOARD_5_URL"
     value: "your-url"
   ```

2. Update `dashboard_urls` dict in `app.py`:
   ```python
   dashboard_urls = {
       'dashboard_1': os.getenv('DASHBOARD_1_URL'),
       'dashboard_2': os.getenv('DASHBOARD_2_URL'),
       'dashboard_3': os.getenv('DASHBOARD_3_URL'),
       'dashboard_4': os.getenv('DASHBOARD_4_URL'),
       'dashboard_5': os.getenv('DASHBOARD_5_URL'),  # Add new
   }
   ```

### Custom Styling
Edit the CSS in `app.py` within the `html.Style()` component

## Support

For more information:
- [Databricks Dashboard Documentation](https://docs.databricks.com/en/dashboards/index.html)
- [Databricks Apps Documentation](https://docs.databricks.com/en/dev-tools/databricks-apps/index.html)
- [Dash Documentation](https://dash.plotly.com/)

## Best Practices

1. **Keep URLs Secure**: Store sensitive dashboard URLs in environment variables
2. **Test Locally First**: Use `.env` file for local testing before deploying
3. **Monitor Performance**: Large dashboards may take time to load
4. **Use Filters**: Configure dashboard filters to improve load times
5. **Regular Updates**: Keep dashboard links updated if dashboards are renamed or moved

