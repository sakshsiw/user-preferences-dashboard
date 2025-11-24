import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os
import re

# Page configuration
st.set_page_config(
    page_title="User Preferences Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# File path for CSV storage
CSV_FILE = "user_preferences.csv"

# Initialize CSV file if it doesn't exist
def initialize_csv():
    """Create CSV file with headers if it doesn't exist"""
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=[
            'timestamp', 'name', 'email', 'age', 'favorite_color',
            'favorite_food', 'favorite_city', 'favorite_movie', 'favorite_actor'
        ])
        df.to_csv(CSV_FILE, index=False)

# Email validation function
def is_valid_email(email):
    """Validate email format using regex"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Save form data to CSV
def save_to_csv(data):
    """Append form data to CSV file"""
    try:
        df = pd.read_csv(CSV_FILE)
        new_row = pd.DataFrame([data])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(CSV_FILE, index=False)
        return True
    except Exception as e:
        st.error(f"Error saving data: {str(e)}")
        return False

# Load data from CSV
def load_data():
    """Load data from CSV file"""
    try:
        if os.path.exists(CSV_FILE):
            df = pd.read_csv(CSV_FILE)
            if not df.empty:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                return df
        return pd.DataFrame()
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return pd.DataFrame()

# Form submission page
def show_form():
    """Display the data collection form"""
    st.title("📝 User Preferences Form")
    st.write("Please fill out the form below to submit your preferences.")
    
    with st.form("user_preferences_form", clear_on_submit=True):
        st.subheader("Personal Information")
        
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Name *", placeholder="Enter your full name")
            email = st.text_input("Email *", placeholder="your.email@example.com")
            age = st.number_input("Age *", min_value=1, max_value=120, value=25)
        
        with col2:
            # Color picker for favorite color
            favorite_color = st.color_picker("Favorite Color *", "#FF5733")
            
        st.subheader("Preferences")
        
        col3, col4 = st.columns(2)
        
        with col3:
            favorite_food = st.text_input("Favorite Food *", placeholder="e.g., Pizza, Sushi")
            favorite_city = st.text_input("Favorite City *", placeholder="e.g., New York, Paris")
        
        with col4:
            favorite_movie = st.text_input("Favorite Movie *", placeholder="e.g., The Shawshank Redemption")
            favorite_actor = st.text_input("Favorite Actor *", placeholder="e.g., Morgan Freeman")
        
        st.markdown("---")
        submitted = st.form_submit_button("Submit", use_container_width=True, type="primary")
        
        if submitted:
            # Validate required fields
            if not name or not email or not favorite_food or not favorite_city or not favorite_movie or not favorite_actor:
                st.error("❌ Please fill in all required fields marked with *")
            elif not is_valid_email(email):
                st.error("❌ Please enter a valid email address")
            else:
                # Create data dictionary
                data = {
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'name': name,
                    'email': email,
                    'age': age,
                    'favorite_color': favorite_color,
                    'favorite_food': favorite_food,
                    'favorite_city': favorite_city,
                    'favorite_movie': favorite_movie,
                    'favorite_actor': favorite_actor
                }
                
                # Save to CSV
                if save_to_csv(data):
                    st.success("✅ Form submitted successfully!")
                    st.balloons()

# Dashboard page
def show_dashboard():
    """Display the interactive dashboard"""
    st.title("📊 User Preferences Dashboard")
    
    # Load data
    df = load_data()
    
    if df.empty:
        st.info("📭 No data available yet. Please submit the form first!")
        return
    
    # Refresh button
    col1, col2, col3 = st.columns([1, 1, 4])
    with col1:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    with col2:
        # Download CSV button
        csv_data = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download CSV",
            data=csv_data,
            file_name="user_preferences_export.csv",
            mime="text/csv",
            use_container_width=True
        )
    
    # Filters in sidebar
    st.sidebar.header("📌 Filters")
    
    # Age range filter
    if 'age' in df.columns and not df['age'].isna().all():
        age_min = int(df['age'].min())
        age_max = int(df['age'].max())
        # Only show slider if there's a range
        if age_min < age_max:
            age_range = st.sidebar.slider(
                "Age Range",
                min_value=age_min,
                max_value=age_max,
                value=(age_min, age_max)
            )
            df = df[(df['age'] >= age_range[0]) & (df['age'] <= age_range[1])]
        else:
            st.sidebar.info(f"All entries have age: {age_min}")
    
    # Date range filter
    if 'timestamp' in df.columns and not df['timestamp'].isna().all():
        date_min = df['timestamp'].min().date()
        date_max = df['timestamp'].max().date()
        date_range = st.sidebar.date_input(
            "Date Range",
            value=(date_min, date_max),
            min_value=date_min,
            max_value=date_max
        )
        
        if len(date_range) == 2:
            df = df[(df['timestamp'].dt.date >= date_range[0]) & 
                   (df['timestamp'].dt.date <= date_range[1])]
    
    # KPI Metrics
    st.subheader("📈 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Submissions", len(df))
    with col2:
        avg_age = df['age'].mean()
        st.metric("Average Age", f"{avg_age:.1f}")
    with col3:
        unique_users = df['email'].nunique()
        st.metric("Unique Users", unique_users)
    with col4:
        if not df.empty:
            latest_submission = df['timestamp'].max()
            st.metric("Latest Submission", latest_submission.strftime('%Y-%m-%d'))
    
    st.markdown("---")
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Age Distribution
        st.subheader("🎂 Age Distribution")
        if not df['age'].isna().all():
            fig_age = px.histogram(
                df,
                x='age',
                nbins=20,
                title="Distribution of User Ages",
                labels={'age': 'Age', 'count': 'Number of Users'},
                color_discrete_sequence=['#636EFA']
            )
            fig_age.update_layout(showlegend=False)
            st.plotly_chart(fig_age, use_container_width=True)
        else:
            st.info("No age data available")
    
    with col2:
        # Top 5 Favorite Colors
        st.subheader("🎨 Top 5 Favorite Colors")
        if not df['favorite_color'].isna().all():
            color_counts = df['favorite_color'].value_counts().head(5)
            fig_colors = go.Figure(data=[
                go.Bar(
                    x=color_counts.values,
                    y=color_counts.index,
                    orientation='h',
                    marker=dict(color=color_counts.index)
                )
            ])
            fig_colors.update_layout(
                title="Most Popular Colors",
                xaxis_title="Count",
                yaxis_title="Color",
                showlegend=False
            )
            st.plotly_chart(fig_colors, use_container_width=True)
        else:
            st.info("No color data available")
    
    # Second row of charts
    col3, col4 = st.columns(2)
    
    with col3:
        # Top 5 Favorite Foods
        st.subheader("🍕 Top 5 Favorite Foods")
        if not df['favorite_food'].isna().all():
            food_counts = df['favorite_food'].value_counts().head(5)
            fig_food = px.bar(
                x=food_counts.values,
                y=food_counts.index,
                orientation='h',
                title="Most Popular Foods",
                labels={'x': 'Count', 'y': 'Food'},
                color_discrete_sequence=['#EF553B']
            )
            fig_food.update_layout(showlegend=False)
            st.plotly_chart(fig_food, use_container_width=True)
        else:
            st.info("No food data available")
    
    with col4:
        # Top 5 Favorite Cities
        st.subheader("🏙️ Top 5 Favorite Cities")
        if not df['favorite_city'].isna().all():
            city_counts = df['favorite_city'].value_counts().head(5)
            fig_city = px.bar(
                x=city_counts.values,
                y=city_counts.index,
                orientation='h',
                title="Most Popular Cities",
                labels={'x': 'Count', 'y': 'City'},
                color_discrete_sequence=['#00CC96']
            )
            fig_city.update_layout(showlegend=False)
            st.plotly_chart(fig_city, use_container_width=True)
        else:
            st.info("No city data available")
    
    # Third row of charts
    col5, col6 = st.columns(2)
    
    with col5:
        # Top 5 Favorite Movies
        st.subheader("🎬 Top 5 Favorite Movies")
        if not df['favorite_movie'].isna().all():
            movie_counts = df['favorite_movie'].value_counts().head(5)
            fig_movie = px.pie(
                values=movie_counts.values,
                names=movie_counts.index,
                title="Most Popular Movies",
                color_discrete_sequence=px.colors.sequential.RdBu
            )
            st.plotly_chart(fig_movie, use_container_width=True)
        else:
            st.info("No movie data available")
    
    with col6:
        # Top 5 Favorite Actors
        st.subheader("🎭 Top 5 Favorite Actors")
        if not df['favorite_actor'].isna().all():
            actor_counts = df['favorite_actor'].value_counts().head(5)
            fig_actor = px.pie(
                values=actor_counts.values,
                names=actor_counts.index,
                title="Most Popular Actors",
                color_discrete_sequence=px.colors.sequential.Viridis
            )
            st.plotly_chart(fig_actor, use_container_width=True)
        else:
            st.info("No actor data available")
    
    st.markdown("---")
    
    # Recent Submissions Table
    st.subheader("📋 Recent Submissions (Last 10)")
    if not df.empty:
        recent_df = df.sort_values('timestamp', ascending=False).head(10)
        # Format timestamp for display
        display_df = recent_df.copy()
        display_df['timestamp'] = display_df['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No submissions yet")

# Main application
def main():
    """Main application logic"""
    # Initialize CSV file
    initialize_csv()
    
    # Sidebar navigation
    st.sidebar.title("🧭 Navigation")
    page = st.sidebar.radio(
        "Select a page:",
        ["Submit Form", "View Dashboard"],
        index=0
    )
    
    st.sidebar.markdown("---")
    st.sidebar.info(
        "**About this app:**\n\n"
        "This application collects user preferences through a form "
        "and displays interactive visualizations on the dashboard.\n\n"
        "📝 Submit your preferences\n"
        "📊 Explore the data insights"
    )
    
    # Display selected page
    if page == "Submit Form":
        show_form()
    else:
        show_dashboard()
    
    # Footer
    st.sidebar.markdown("---")
    st.sidebar.caption("Made with ❤️ using Streamlit")

if __name__ == "__main__":
    main()
