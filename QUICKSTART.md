# Quick Start Guide

## Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

### Step 3: Use the Application
1. **Submit Form Page**: Enter your preferences and click Submit
2. **Dashboard Page**: View analytics and visualizations

## First Time Setup

If you're running this for the first time:

1. The application will automatically create `user_preferences.csv`
2. Start by submitting at least one form entry
3. Then navigate to the dashboard to see visualizations

## Quick Test

To quickly test the application with sample data:

1. Run the app: `streamlit run app.py`
2. Fill in the form with test data:
   - Name: John Doe
   - Email: john@example.com
   - Age: 25
   - Pick any color
   - Favorite Food: Pizza
   - Favorite City: New York
   - Favorite Movie: Inception
   - Favorite Actor: Leonardo DiCaprio
3. Click Submit
4. Navigate to "View Dashboard" to see the data

## Keyboard Shortcuts in Streamlit

- `R` - Rerun the application
- `C` - Clear cache
- `Ctrl + S` - Save changes (if editing)

## Common Commands

```bash
# Run on a different port
streamlit run app.py --server.port 8502

# Run without opening browser
streamlit run app.py --server.headless true

# Enable development mode
streamlit run app.py --server.runOnSave true
```

## Troubleshooting

**App won't start?**
- Check if port 8501 is already in use
- Make sure all dependencies are installed
- Try running with `python -m streamlit run app.py`

**No data showing on dashboard?**
- Make sure you've submitted at least one form entry
- Click the "Refresh Data" button
- Check if `user_preferences.csv` exists in the directory

**Form won't submit?**
- Verify all required fields are filled
- Check email format is valid (e.g., user@domain.com)
- Ensure age is between 1 and 120

## Next Steps

- Explore the filters on the dashboard
- Download your data using the CSV export button
- Customize the visualizations in `app.py`
- Add more users to see richer analytics

---

For detailed documentation, see [README.md](README.md)
