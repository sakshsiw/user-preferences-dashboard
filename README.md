# User Preferences Form and Dashboard

A comprehensive Streamlit application for collecting user preferences through an interactive form and visualizing the data through an analytics dashboard.

## Features

### 📝 Form Collection
- Collects 8 user preference fields:
  - Name (required)
  - Email (required, with validation)
  - Age (required, numeric input)
  - Favorite Color (color picker)
  - Favorite Food (required)
  - Favorite City (required)
  - Favorite Movie (required)
  - Favorite Actor (required)
- Real-time form validation
- Success notifications with balloons animation
- Auto-clear form after submission
- Timestamp recording for each submission

### 📊 Interactive Dashboard
- **Key Metrics Display:**
  - Total submissions count
  - Average age calculation
  - Unique users count
  - Latest submission date

- **Visualizations:**
  - Age Distribution (histogram)
  - Top 5 Favorite Colors (horizontal bar chart with actual colors)
  - Top 5 Favorite Foods (horizontal bar chart)
  - Top 5 Favorite Cities (horizontal bar chart)
  - Top 5 Favorite Movies (pie chart)
  - Top 5 Favorite Actors (pie chart)
  - Recent submissions table (last 10 entries)

- **Filters:**
  - Age range slider
  - Date range selector
  - Real-time data refresh
  - CSV export functionality

### 🔧 Technical Features
- Automatic CSV file creation
- Data persistence across sessions
- Error handling for file operations
- Email format validation using regex
- Responsive layout with wide mode
- Sidebar navigation between pages
- Plotly interactive charts
- Modern UI with emojis and icons

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```bash
   cd path/to/project
   ```

3. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

1. **Start the Streamlit server**
   ```bash
   streamlit run app.py
   ```

2. **Access the application**
   - The application will automatically open in your default browser
   - If not, navigate to: `http://localhost:8501`

### Using the Form

1. Click on **"Submit Form"** in the sidebar navigation
2. Fill in all required fields (marked with *)
3. Select your favorite color using the color picker
4. Click **"Submit"** button
5. You'll see a success message and balloon animation

### Viewing the Dashboard

1. Click on **"View Dashboard"** in the sidebar navigation
2. Explore various visualizations and metrics
3. Use filters in the sidebar to narrow down data:
   - Adjust age range using the slider
   - Select date range for submissions
4. Click **"🔄 Refresh Data"** to reload the latest data
5. Click **"📥 Download CSV"** to export all data

## File Structure

```
.
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                # Documentation (this file)
└── user_preferences.csv     # Data storage (auto-created)
```

## Data Storage

- Data is stored in `user_preferences.csv`
- The file is automatically created on first submission
- Each submission includes a timestamp
- Data persists across application restarts
- CSV format allows easy data import/export

## CSV File Format

```csv
timestamp,name,email,age,favorite_color,favorite_food,favorite_city,favorite_movie,favorite_actor
2024-01-01 12:00:00,John Doe,john@example.com,25,#FF5733,Pizza,New York,Inception,Leonardo DiCaprio
```

## Customization

### Modifying Form Fields
Edit the `show_form()` function in `app.py` to add or remove fields.

### Changing Visualizations
Modify the `show_dashboard()` function to customize charts and metrics.

### Adjusting Colors
Update the `color_discrete_sequence` parameter in Plotly charts.

## Troubleshooting

### Common Issues

1. **Module not found error**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

2. **Port already in use**
   ```bash
   streamlit run app.py --server.port 8502
   ```

3. **CSV file locked**
   - Close any Excel or CSV editors
   - Restart the application

4. **Email validation failing**
   - Ensure email follows format: `user@domain.com`
   - Check for spaces or special characters

## Dependencies

- **streamlit** (1.29.0): Web application framework
- **pandas** (2.1.3): Data manipulation and analysis
- **plotly** (5.18.0): Interactive visualizations

## Best Practices

1. **Regular Backups**: Backup `user_preferences.csv` regularly
2. **Data Privacy**: Protect the CSV file containing user data
3. **Testing**: Test form validation with various inputs
4. **Updates**: Keep dependencies updated for security patches

## Future Enhancements

Potential features to add:
- User authentication
- Database integration (SQLite/PostgreSQL)
- Email notifications
- Data export in multiple formats (Excel, JSON)
- Advanced analytics (trends, predictions)
- Multi-language support
- Custom themes

## License

This project is provided as-is for educational and commercial use.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments in `app.py`
3. Verify all dependencies are installed correctly

## Version History

- **v1.0.0** (2024): Initial release
  - Form collection with 8 fields
  - Interactive dashboard with 7 visualizations
  - CSV data storage
  - Filters and export functionality

---

Made with ❤️ using Streamlit
