# Databricks App Deployment Guide

## 🎉 Your Enhanced App Features

Your Databricks App now includes:

### ✅ Multi-Tab Interface
- **AI Assistant Tab**: Chat with your ingredient expert agent
- **Dashboard Tabs**: Up to 4 embedded Databricks dashboards
- **Dynamic Navigation**: Tabs only appear when configured

### ✅ Professional UI/UX
- Responsive iframe embedding
- Loading spinners for dashboards
- Error handling with helpful instructions
- Mobile-friendly design
- Smooth tab transitions

### ✅ Configuration Management
- Environment variable-based configuration
- Separate dashboard URLs and names
- Easy customization per environment

## 📁 File Structure

```
my-first-databricks-app/
├── app.py                    # Main application with tab navigation
├── app.yaml                  # Deployment configuration
├── DatabricksChatbot.py      # Chatbot component
├── model_serving_utils.py    # Endpoint utilities
├── requirements.txt          # Python dependencies
├── DASHBOARD_SETUP.md        # Dashboard configuration guide
└── DEPLOYMENT_GUIDE.md       # This file
```

## 🚀 Quick Start

### 1. Local Development Setup

Create a `.env` file:

```bash
# .env
SERVING_ENDPOINT=your-endpoint-name
DASHBOARD_1_URL=https://workspace.databricks.com/embed/dashboardsv3/dashboard-id
DASHBOARD_1_NAME=My Dashboard
```

Run locally:

```bash
python app.py
```

Access at: `http://127.0.0.1:8050`

### 2. Configure Dashboards

Edit `app.yaml` and add your dashboard URLs:

```yaml
env:
  - name: "DASHBOARD_1_URL"
    value: "https://your-workspace.cloud.databricks.com/embed/dashboardsv3/YOUR-ID"
  
  - name: "DASHBOARD_1_NAME"
    value: "Ingredient Analytics"
```

### 3. Deploy to Databricks

```bash
# Login to Databricks
databricks auth login

# Deploy your app
databricks apps deploy my-ingredient-expert-app

# View app logs
databricks apps logs my-ingredient-expert-app

# Open app in browser
databricks apps open my-ingredient-expert-app
```

## 🎨 Customization Guide

### Change Main Title

Edit line 140 in `app.py`:

```python
html.H1("Ingredient Expert Intelligence Hub",  # Your custom title
```

### Change Tab Icons

Edit lines 103-108 in `app.py`:

```python
icon_map = {
    'dashboard_1': '📊',  # Your emoji here
    'dashboard_2': '📈',
    'dashboard_3': '💡',
    'dashboard_4': '📋',
}
```

### Adjust Dashboard Height

Edit line 81 in `app.py`:

```python
'height': 'calc(100vh - 200px)',  # Adjust 200px as needed
```

### Add More Dashboards

1. Add to `dashboard_urls` (line 25-30 in `app.py`):
```python
'dashboard_5': os.getenv('DASHBOARD_5_URL'),
```

2. Add to `dashboard_names` (line 33-38):
```python
'dashboard_5': os.getenv('DASHBOARD_5_NAME', 'Dashboard 5'),
```

3. Add to `app.yaml`:
```yaml
- name: "DASHBOARD_5_URL"
  value: "your-url"
```

## 🔧 Configuration Reference

### Environment Variables

| Variable | Required | Description | Example |
|----------|----------|-------------|---------|
| `SERVING_ENDPOINT` | Yes | AI model endpoint name | `my-agent-endpoint` |
| `DASHBOARD_1_URL` | No | First dashboard embed URL | `https://workspace.cloud.databricks.com/embed/dashboardsv3/abc123` |
| `DASHBOARD_1_NAME` | No | First dashboard tab name | `Ingredient Analytics` |
| `DASHBOARD_2_URL` | No | Second dashboard embed URL | `https://workspace.cloud.databricks.com/embed/dashboardsv3/def456` |
| `DASHBOARD_2_NAME` | No | Second dashboard tab name | `Product Insights` |
| `DASHBOARD_3_URL` | No | Third dashboard embed URL | `https://workspace.cloud.databricks.com/embed/dashboardsv3/ghi789` |
| `DASHBOARD_3_NAME` | No | Third dashboard tab name | `Allergen Reports` |
| `DASHBOARD_4_URL` | No | Fourth dashboard embed URL | `https://workspace.cloud.databricks.com/embed/dashboardsv3/jkl012` |
| `DASHBOARD_4_NAME` | No | Fourth dashboard tab name | `Compliance Dashboard` |

### app.yaml Resources

```yaml
resources:
  - name: serving_endpoint
    serving_endpoint:
      name: your-endpoint-name
      permission: CAN_QUERY
```

## 📊 Dashboard Setup Instructions

### Getting Dashboard Embed URLs

1. **Navigate to Dashboard**
   - Open Databricks workspace
   - Go to Dashboards section
   - Select your dashboard

2. **Get Embed Link**
   - Click "Share" button (top-right)
   - Select "Embed" option
   - Click "Copy embed link"

3. **Verify URL Format**
   - Should contain `/embed/`
   - Should end with dashboard ID
   - Format: `https://workspace.cloud.databricks.com/embed/dashboardsv3/ID`

### Common Dashboard URL Issues

❌ **Wrong**: `https://workspace.cloud.databricks.com/sql/dashboards/abc123`

✅ **Correct**: `https://workspace.cloud.databricks.com/embed/dashboardsv3/abc123`

## 🐛 Troubleshooting

### Issue: Dashboard Not Showing

**Symptoms**: Tab appears but shows setup instructions

**Solutions**:
1. Check `DASHBOARD_X_URL` is set in `app.yaml`
2. Verify URL is the embed URL (contains `/embed/`)
3. Ensure no trailing spaces in URL
4. Restart the app after changing `app.yaml`

### Issue: Dashboard Won't Load

**Symptoms**: Blank iframe or loading spinner persists

**Solutions**:
1. Verify you have access to the dashboard
2. Check if you're logged into Databricks
3. Try opening the dashboard URL directly in browser
4. Check browser console for errors
5. Verify network/firewall allows iframe embedding

### Issue: Tab Missing

**Symptoms**: Dashboard tab doesn't appear in navigation

**Solutions**:
1. Confirm `DASHBOARD_X_URL` environment variable is set
2. Check for typos in variable name
3. Ensure value is not empty string
4. Restart app after configuration changes

### Issue: Chatbot Errors

**Symptoms**: Original `as_dict` error returns

**Solutions**:
1. Verify endpoint is properly configured
2. Check endpoint type is supported
3. Review `model_serving_utils.py` for correct response parsing
4. Check server logs for detailed error messages

## 📱 Responsive Design

The app automatically adapts to different screen sizes:

- **Desktop**: Full tab navigation with large dashboards
- **Tablet**: Responsive tabs with adjusted spacing
- **Mobile**: Stacked tabs with optimized font sizes

CSS media query (line 195-199 in `app.py`):

```css
@media (max-width: 768px) {
    .nav-tabs .nav-link {
        font-size: 0.85rem;
        padding: 0.5rem 0.75rem;
    }
}
```

## 🔒 Security Considerations

### iframe Security
- `allow="fullscreen"` attribute for full-screen viewing
- `loading="lazy"` for performance
- CSP-compliant embedding

### Authentication
- Dashboards inherit Databricks authentication
- Users must be logged into Databricks workspace
- Respects dashboard-level permissions

### Environment Variables
- Stored securely in Databricks Apps
- Not exposed to client-side
- Separate configuration per environment

## 📈 Performance Optimization

### Dashboard Loading
- Lazy loading with spinner
- Only active tab's dashboard loads
- Inactive tabs don't consume resources

### Application Performance
- Bootstrap CSS CDN for fast loading
- Minimal JavaScript overhead
- Efficient tab switching with CSS display

## 🎯 Best Practices

1. **Use Descriptive Tab Names**
   - Clear, concise names
   - Relevant emojis for visual appeal
   - Consider your audience

2. **Optimize Dashboard Performance**
   - Use dashboard filters
   - Limit initial data load
   - Consider caching strategies

3. **Test Before Deploying**
   - Always test locally first
   - Verify all dashboard URLs
   - Check responsive design

4. **Monitor Application**
   - Check app logs regularly
   - Monitor dashboard load times
   - Track user engagement

5. **Keep Documentation Updated**
   - Document custom configurations
   - Note dashboard purposes
   - Update URLs when dashboards move

## 🆘 Getting Help

### Resources
- [Databricks Apps Documentation](https://docs.databricks.com/en/dev-tools/databricks-apps/index.html)
- [Dashboard Embedding Guide](https://docs.databricks.com/en/dashboards/index.html)
- [Dash Framework Docs](https://dash.plotly.com/)

### Support Channels
- Databricks Community Forums
- Databricks Support Portal
- Your organization's Databricks admin

## 🔄 Updates and Maintenance

### Adding New Features
1. Test locally with `.env`
2. Update `app.yaml` with new configurations
3. Deploy to Databricks
4. Verify in production
5. Update documentation

### Updating Dependencies
```bash
pip install --upgrade dash dash-bootstrap-components
pip freeze > requirements.txt
```

### Version Control
- Commit `app.py`, `app.yaml`, `requirements.txt`
- Don't commit `.env` (add to `.gitignore`)
- Use meaningful commit messages
- Tag releases

## 📝 Example Configurations

### Simple Setup (1 Dashboard)
```yaml
env:
  - name: "DASHBOARD_1_URL"
    value: "https://workspace.cloud.databricks.com/embed/dashboardsv3/abc123"
  - name: "DASHBOARD_1_NAME"
    value: "Main Dashboard"
```

### Full Setup (4 Dashboards)
```yaml
env:
  - name: "DASHBOARD_1_URL"
    value: "https://workspace.cloud.databricks.com/embed/dashboardsv3/abc123"
  - name: "DASHBOARD_1_NAME"
    value: "Ingredient Analytics"
  - name: "DASHBOARD_2_URL"
    value: "https://workspace.cloud.databricks.com/embed/dashboardsv3/def456"
  - name: "DASHBOARD_2_NAME"
    value: "Product Insights"
  - name: "DASHBOARD_3_URL"
    value: "https://workspace.cloud.databricks.com/embed/dashboardsv3/ghi789"
  - name: "DASHBOARD_3_NAME"
    value: "Allergen Reports"
  - name: "DASHBOARD_4_URL"
    value: "https://workspace.cloud.databricks.com/embed/dashboardsv3/jkl012"
  - name: "DASHBOARD_4_NAME"
    value: "Compliance Dashboard"
```

## ✅ Deployment Checklist

Before deploying:

- [ ] All dashboard URLs are embed URLs (contain `/embed/`)
- [ ] Dashboard names are descriptive
- [ ] Local testing completed successfully
- [ ] `requirements.txt` is up to date
- [ ] `app.yaml` is properly formatted
- [ ] Serving endpoint is accessible
- [ ] Documentation is updated
- [ ] Team is notified of deployment

After deploying:

- [ ] App is accessible via Databricks
- [ ] All tabs appear correctly
- [ ] Dashboards load properly
- [ ] Chatbot responds correctly
- [ ] No console errors
- [ ] Mobile view works
- [ ] Performance is acceptable

---

**Congratulations! 🎉**

Your Databricks App is now a comprehensive Intelligence Hub with AI assistance and multiple dashboard views!

