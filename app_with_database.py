import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import sqlite3
import re
from contextlib import contextmanager

# Page configuration
st.set_page_config(
    page_title="User Preferences Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Database file path
DB_FILE = "user_preferences.db"

# Database context manager for safe connections
@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

# Initialize database
def initialize_database():
    """Create database table if it doesn't exist with indexes for performance"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        # Create table with proper data types
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME NOT NULL,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                age INTEGER NOT NULL,
                favorite_color TEXT NOT NULL,
                favorite_food TEXT NOT NULL,
                favorite_city TEXT NOT NULL,
                favorite_movie TEXT NOT NULL,
                favorite_actor TEXT NOT NULL,
                favorite_sport TEXT NOT NULL,
                favorite_book TEXT NOT NULL,
                favorite_music_genre TEXT NOT NULL,
                hobby TEXT NOT NULL,
                country TEXT NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create indexes for faster queries
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_timestamp ON user_preferences(timestamp)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_email ON user_preferences(email)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_age ON user_preferences(age)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_created_at ON user_preferences(created_at)')

# Email validation function
def is_valid_email(email):
    """Validate email format using regex"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Save form data to database
def save_to_database(data):
    """Insert form data into database"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO user_preferences 
                (timestamp, name, email, age, favorite_color, favorite_food, 
                 favorite_city, favorite_movie, favorite_actor, favorite_sport,
                 favorite_book, favorite_music_genre, hobby, country)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data['timestamp'], data['name'], data['email'], data['age'],
                data['favorite_color'], data['favorite_food'], data['favorite_city'],
                data['favorite_movie'], data['favorite_actor'], data['favorite_sport'],
                data['favorite_book'], data['favorite_music_genre'], data['hobby'],
                data['country']
            ))
        return True
    except Exception as e:
        st.error(f"Error saving data: {str(e)}")
        return False

# Load data from database with optional filters
def load_data(age_min=None, age_max=None, date_start=None, date_end=None, limit=None):
    """Load data from database with optional filters for better performance"""
    try:
        with get_db_connection() as conn:
            query = "SELECT * FROM user_preferences WHERE 1=1"
            params = []
            
            # Add filters
            if age_min is not None and age_max is not None:
                query += " AND age BETWEEN ? AND ?"
                params.extend([age_min, age_max])
            
            if date_start and date_end:
                query += " AND DATE(timestamp) BETWEEN ? AND ?"
                params.extend([date_start, date_end])
            
            query += " ORDER BY timestamp DESC"
            
            if limit:
                query += " LIMIT ?"
                params.append(limit)
            
            df = pd.read_sql_query(query, conn, params=params)
            
            if not df.empty:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
            
            return df
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        return pd.DataFrame()

# Get statistics without loading all data
def get_statistics():
    """Get key statistics efficiently without loading full dataset"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Total count
            cursor.execute("SELECT COUNT(*) as count FROM user_preferences")
            total_count = cursor.fetchone()[0]
            
            # Average age
            cursor.execute("SELECT AVG(age) as avg_age FROM user_preferences")
            avg_age = cursor.fetchone()[0] or 0
            
            # Unique users
            cursor.execute("SELECT COUNT(DISTINCT email) as unique_users FROM user_preferences")
            unique_users = cursor.fetchone()[0]
            
            # Latest submission
            cursor.execute("SELECT MAX(timestamp) as latest FROM user_preferences")
            latest = cursor.fetchone()[0]
            
            # Age range for filter
            cursor.execute("SELECT MIN(age) as min_age, MAX(age) as max_age FROM user_preferences")
            age_range = cursor.fetchone()
            
            return {
                'total_count': total_count,
                'avg_age': avg_age,
                'unique_users': unique_users,
                'latest_submission': latest,
                'age_min': age_range[0] if age_range[0] else 0,
                'age_max': age_range[1] if age_range[1] else 0
            }
    except Exception as e:
        st.error(f"Error getting statistics: {str(e)}")
        return None

# Get top N items for a column
def get_top_n(column, n=5):
    """Get top N most frequent values for a column"""
    try:
        with get_db_connection() as conn:
            query = f"""
                SELECT {column}, COUNT(*) as count 
                FROM user_preferences 
                GROUP BY {column} 
                ORDER BY count DESC 
                LIMIT ?
            """
            df = pd.read_sql_query(query, conn, params=[n])
            return df
    except Exception as e:
        st.error(f"Error getting top items: {str(e)}")
        return pd.DataFrame()

# Export to CSV
def export_to_csv():
    """Export all data to CSV"""
    try:
        with get_db_connection() as conn:
            df = pd.read_sql_query("SELECT * FROM user_preferences", conn)
            return df.to_csv(index=False).encode('utf-8')
    except Exception as e:
        st.error(f"Error exporting data: {str(e)}")
        return None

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
            favorite_color = st.color_picker("Favorite Color *", "#FF5733")
            
        st.subheader("Preferences")
        
        col3, col4 = st.columns(2)
        
        with col3:
            favorite_food = st.text_input("Favorite Food *", placeholder="e.g., Pizza, Sushi")
            favorite_city = st.text_input("Favorite City *", placeholder="e.g., New York, Paris")
        
        with col4:
            favorite_movie = st.text_input("Favorite Movie *", placeholder="e.g., The Shawshank Redemption")
            favorite_actor = st.text_input("Favorite Actor *", placeholder="e.g., Morgan Freeman")
        
        st.subheader("Additional Preferences")
        
        col5, col6 = st.columns(2)
        
        with col5:
            favorite_sport = st.text_input("Favorite Sport *", placeholder="e.g., Football, Basketball")
            favorite_book = st.text_input("Favorite Book *", placeholder="e.g., Harry Potter, 1984")
            hobby = st.text_input("Hobby *", placeholder="e.g., Reading, Gaming")
        
        with col6:
            favorite_music_genre = st.selectbox(
                "Favorite Music Genre *",
                ["Rock", "Pop", "Jazz", "Classical", "Hip Hop", "Electronic", "Country", "R&B", "Metal", "Indie"]
            )
            country = st.text_input("Country *", placeholder="e.g., USA, India, UK")
        
        st.markdown("---")
        submitted = st.form_submit_button("Submit", width="stretch", type="primary")
        
        if submitted:
            if not name or not email or not favorite_food or not favorite_city or not favorite_movie or not favorite_actor or not favorite_sport or not favorite_book or not hobby or not country:
                st.error("❌ Please fill in all required fields marked with *")
            elif not is_valid_email(email):
                st.error("❌ Please enter a valid email address")
            else:
                data = {
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'name': name,
                    'email': email,
                    'age': age,
                    'favorite_color': favorite_color,
                    'favorite_food': favorite_food,
                    'favorite_city': favorite_city,
                    'favorite_movie': favorite_movie,
                    'favorite_actor': favorite_actor,
                    'favorite_sport': favorite_sport,
                    'favorite_book': favorite_book,
                    'favorite_music_genre': favorite_music_genre,
                    'hobby': hobby,
                    'country': country
                }
                
                if save_to_database(data):
                    st.success("✅ Form submitted successfully!")
                    st.balloons()

# Dashboard page
def show_dashboard():
    """Display the interactive dashboard"""
    st.title("📊 User Preferences Dashboard")
    
    # Get statistics first (efficient - no full data load)
    stats = get_statistics()
    
    if not stats or stats['total_count'] == 0:
        st.info("📭 No data available yet. Please submit the form first!")
        return
    
    # Refresh and export buttons
    col1, col2, col3 = st.columns([1, 1, 4])
    with col1:
        if st.button("🔄 Refresh Data", width="stretch"):
            st.rerun()
    with col2:
        csv_data = export_to_csv()
        if csv_data:
            st.download_button(
                label="📥 Download CSV",
                data=csv_data,
                file_name="user_preferences_export.csv",
                mime="text/csv",
                width="stretch"
            )
    
    # Filters in sidebar
    st.sidebar.header("📌 Filters")
    
    # Age range filter
    age_min = stats['age_min']
    age_max = stats['age_max']
    
    if age_min < age_max:
        age_range = st.sidebar.slider(
            "Age Range",
            min_value=int(age_min),
            max_value=int(age_max),
            value=(int(age_min), int(age_max))
        )
    else:
        age_range = (int(age_min), int(age_max))
        st.sidebar.info(f"All entries have age: {age_min}")
    
    # Date range filter (simplified for performance)
    use_date_filter = st.sidebar.checkbox("Enable Date Filter")
    date_range = None
    if use_date_filter:
        date_range = st.sidebar.date_input(
            "Date Range",
            value=(datetime.now().date(), datetime.now().date())
        )
    
    # KPI Metrics (from pre-calculated stats)
    st.subheader("📈 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Submissions", f"{stats['total_count']:,}")
    with col2:
        st.metric("Average Age", f"{stats['avg_age']:.1f}")
    with col3:
        st.metric("Unique Users", stats['unique_users'])
    with col4:
        if stats['latest_submission']:
            latest_dt = datetime.fromisoformat(stats['latest_submission'])
            st.metric("Latest Submission", latest_dt.strftime('%Y-%m-%d'))
    
    st.markdown("---")
    
    # Load filtered data for visualizations (efficient query)
    date_start = date_range[0] if use_date_filter and len(date_range) == 2 else None
    date_end = date_range[1] if use_date_filter and len(date_range) == 2 else None
    df = load_data(age_range[0], age_range[1], date_start, date_end, limit=10000)
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎂 Age Distribution")
        if not df.empty and 'age' in df.columns:
            fig_age = px.histogram(
                df,
                x='age',
                nbins=20,
                title="Distribution of User Ages",
                labels={'age': 'Age', 'count': 'Number of Users'},
                color_discrete_sequence=['#636EFA']
            )
            fig_age.update_layout(showlegend=False)
            st.plotly_chart(fig_age, width="stretch")
        else:
            st.info("No age data available")
    
    with col2:
        st.subheader("🎨 Top 5 Favorite Colors")
        color_df = get_top_n('favorite_color', 5)
        if not color_df.empty:
            fig_colors = go.Figure(data=[
                go.Bar(
                    x=color_df['count'],
                    y=color_df['favorite_color'],
                    orientation='h',
                    marker=dict(color=color_df['favorite_color'])
                )
            ])
            fig_colors.update_layout(
                title="Most Popular Colors",
                xaxis_title="Count",
                yaxis_title="Color",
                showlegend=False
            )
            st.plotly_chart(fig_colors, width="stretch")
        else:
            st.info("No color data available")
    
    # Second row
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("🍕 Top 5 Favorite Foods")
        food_df = get_top_n('favorite_food', 5)
        if not food_df.empty:
            fig_food = px.bar(
                x=food_df['count'],
                y=food_df['favorite_food'],
                orientation='h',
                title="Most Popular Foods",
                labels={'x': 'Count', 'y': 'Food'},
                color_discrete_sequence=['#EF553B']
            )
            fig_food.update_layout(showlegend=False)
            st.plotly_chart(fig_food, width="stretch")
        else:
            st.info("No food data available")
    
    with col4:
        st.subheader("🏙️ Top 5 Favorite Cities")
        city_df = get_top_n('favorite_city', 5)
        if not city_df.empty:
            fig_city = px.bar(
                x=city_df['count'],
                y=city_df['favorite_city'],
                orientation='h',
                title="Most Popular Cities",
                labels={'x': 'Count', 'y': 'City'},
                color_discrete_sequence=['#00CC96']
            )
            fig_city.update_layout(showlegend=False)
            st.plotly_chart(fig_city, width="stretch")
        else:
            st.info("No city data available")
    
    # Third row
    col5, col6 = st.columns(2)
    
    with col5:
        st.subheader("🎬 Top 5 Favorite Movies")
        movie_df = get_top_n('favorite_movie', 5)
        if not movie_df.empty:
            fig_movie = px.pie(
                values=movie_df['count'],
                names=movie_df['favorite_movie'],
                title="Most Popular Movies",
                color_discrete_sequence=px.colors.sequential.RdBu
            )
            st.plotly_chart(fig_movie, width="stretch")
        else:
            st.info("No movie data available")
    
    with col6:
        st.subheader("🎭 Top 5 Favorite Actors")
        actor_df = get_top_n('favorite_actor', 5)
        if not actor_df.empty:
            fig_actor = px.pie(
                values=actor_df['count'],
                names=actor_df['favorite_actor'],
                title="Most Popular Actors",
                color_discrete_sequence=px.colors.sequential.Viridis
            )
            st.plotly_chart(fig_actor, width="stretch")
        else:
            st.info("No actor data available")
    
    # Fourth row - New columns visualizations
    col7, col8 = st.columns(2)
    
    with col7:
        st.subheader("⚽ Top 5 Favorite Sports")
        sport_df = get_top_n('favorite_sport', 5)
        if not sport_df.empty:
            fig_sport = px.bar(
                x=sport_df['count'],
                y=sport_df['favorite_sport'],
                orientation='h',
                title="Most Popular Sports",
                labels={'x': 'Count', 'y': 'Sport'},
                color_discrete_sequence=['#FFA15A']
            )
            fig_sport.update_layout(showlegend=False)
            st.plotly_chart(fig_sport, width="stretch")
        else:
            st.info("No sport data available")
    
    with col8:
        st.subheader("📚 Top 5 Favorite Books")
        book_df = get_top_n('favorite_book', 5)
        if not book_df.empty:
            fig_book = px.bar(
                x=book_df['count'],
                y=book_df['favorite_book'],
                orientation='h',
                title="Most Popular Books",
                labels={'x': 'Count', 'y': 'Book'},
                color_discrete_sequence=['#19D3F3']
            )
            fig_book.update_layout(showlegend=False)
            st.plotly_chart(fig_book, width="stretch")
        else:
            st.info("No book data available")
    
    # Fifth row
    col9, col10 = st.columns(2)
    
    with col9:
        st.subheader("🎵 Top 5 Music Genres")
        genre_df = get_top_n('favorite_music_genre', 5)
        if not genre_df.empty:
            fig_genre = px.pie(
                values=genre_df['count'],
                names=genre_df['favorite_music_genre'],
                title="Most Popular Music Genres",
                color_discrete_sequence=px.colors.sequential.Plasma
            )
            st.plotly_chart(fig_genre, width="stretch")
        else:
            st.info("No music genre data available")
    
    with col10:
        st.subheader("🎨 Top 5 Hobbies")
        hobby_df = get_top_n('hobby', 5)
        if not hobby_df.empty:
            fig_hobby = px.pie(
                values=hobby_df['count'],
                names=hobby_df['hobby'],
                title="Most Popular Hobbies",
                color_discrete_sequence=px.colors.sequential.Sunset
            )
            st.plotly_chart(fig_hobby, width="stretch")
        else:
            st.info("No hobby data available")
    
    # Sixth row
    st.subheader("🌍 Top 10 Countries")
    country_df = get_top_n('country', 10)
    if not country_df.empty:
        fig_country = px.bar(
            x=country_df['count'],
            y=country_df['country'],
            orientation='h',
            title="Most Represented Countries",
            labels={'x': 'Count', 'y': 'Country'},
            color_discrete_sequence=['#B6E880']
        )
        fig_country.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig_country, width="stretch")
    else:
        st.info("No country data available")
    
    st.markdown("---")
    
    # Recent Submissions Table (limited to 10 for performance)
    st.subheader("📋 Recent Submissions (Last 10)")
    recent_df = load_data(limit=10)
    if not recent_df.empty:
        display_df = recent_df.drop(columns=['id'], errors='ignore')
        display_df['timestamp'] = pd.to_datetime(display_df['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
        st.dataframe(display_df, width="stretch", hide_index=True)
    else:
        st.info("No submissions yet")
    
    # Performance info
    st.sidebar.markdown("---")
    st.sidebar.success(f"💡 **Performance Mode**\n\nUsing SQLite database for efficient handling of {stats['total_count']:,} records")

# Main application
def main():
    """Main application logic"""
    # Initialize database
    initialize_database()
    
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
        "This application uses SQLite database for efficient storage "
        "and can handle 100,000+ user submissions.\n\n"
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
    st.sidebar.caption("Made with ❤️ using Streamlit + SQLite")

if __name__ == "__main__":
    main()
