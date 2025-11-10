# 🚀 Quick Start Guide

## Your App is Ready! 🎉

You now have a multi-dashboard Intelligence Hub with AI chat capabilities.

## 🏃‍♂️ Get Started in 3 Steps

### Step 1: Get Dashboard URLs
1. Open Databricks workspace
2. Go to your dashboard
3. Click **Share** → **Embed** → Copy link
4. URL format: `https://workspace.cloud.databricks.com/embed/dashboardsv3/ID`

### Step 2: Configure
Edit `app.yaml` lines 17-43:
```yaml
- name: "DASHBOARD_1_URL"
  value: "YOUR_EMBED_URL_HERE"

- name: "DASHBOARD_1_NAME"
  value: "Your Dashboard Name"
```

### Step 3: Run or Deploy

**Local:**
```bash
python app.py
```
Visit: http://127.0.0.1:8050

**Databricks:**
```bash
databricks apps deploy my-app-name
```

## 📋 What You Have Now

✅ **5 Tabs Total:**
- 🤖 AI Assistant (always visible)
- 📊 Dashboard 1 (shows if configured)
- 📈 Dashboard 2 (shows if configured)
- 💡 Dashboard 3 (shows if configured)
- 📋 Dashboard 4 (shows if configured)

✅ **Smart Features:**
- Only configured dashboards appear
- Loading spinners for dashboards
- Setup instructions for missing dashboards
- Mobile-responsive design
- Professional styling

## 🎯 Common Tasks

### Add a Dashboard
```yaml
# In app.yaml
- name: "DASHBOARD_1_URL"
  value: "https://workspace.cloud.databricks.com/embed/dashboardsv3/abc123"
- name: "DASHBOARD_1_NAME"
  value: "My Dashboard"
```

### Change Tab Name
```yaml
# In app.yaml
- name: "DASHBOARD_1_NAME"
  value: "New Name Here"
```

### Change App Title
```python
# In app.py, line 140
html.H1("Your New Title",
```

## 📚 Need More Help?

- **Dashboard Setup**: Read `DASHBOARD_SETUP.md`
- **Full Deployment Guide**: Read `DEPLOYMENT_GUIDE.md`
- **What Changed**: Read `UPGRADE_SUMMARY.md`

## ⚡ Pro Tips

1. **Test Locally First**: Always test with `.env` file before deploying
2. **Use Embed URLs**: Regular dashboard URLs won't work in iframes
3. **Leave Empty**: Dashboards with empty URLs won't show (this is OK!)
4. **Restart After Changes**: Restart app after modifying `app.yaml`

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Dashboard tab missing | Set `DASHBOARD_X_URL` in app.yaml |
| Dashboard won't load | Use embed URL (contains `/embed/`) |
| Setup instructions show | This means dashboard isn't configured yet |
| Chatbot error | Check serving endpoint configuration |

## 📁 Files You Modified

- ✏️ `app.py` - Main app with tab navigation
- ✏️ `app.yaml` - Configuration with dashboard URLs
- ✅ `requirements.txt` - No changes needed
- ✅ `DatabricksChatbot.py` - Works as before
- ✅ `model_serving_utils.py` - Bug fixes applied

## 🎨 Customization

Want to customize? Here's where to look:

- **Colors**: `app.py` line 171-201 (CSS section)
- **Tab Icons**: `app.py` line 103-108
- **Dashboard Height**: `app.py` line 81
- **Page Title**: `app.py` line 140

## ✅ Ready to Deploy?

Checklist:
- [ ] Dashboard URLs are embed URLs
- [ ] Dashboard names are set
- [ ] Tested locally
- [ ] `app.yaml` is valid YAML
- [ ] Serving endpoint works

Deploy command:
```bash
databricks apps deploy my-ingredient-expert-app
```

---

**That's it! Your Intelligence Hub is ready to go! 🚀**

Need detailed help? Check the other documentation files.

