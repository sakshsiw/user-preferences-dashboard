"""
Script to populate sample data into the user preferences database
Run this to quickly add test data for demonstration purposes
"""

import sqlite3
import random
from datetime import datetime, timedelta

# Sample data for realistic entries
NAMES = [
    "John Smith", "Emma Johnson", "Michael Brown", "Sophia Davis", "James Wilson",
    "Olivia Martinez", "Robert Anderson", "Ava Taylor", "William Thomas", "Isabella Garcia",
    "David Rodriguez", "Mia Lopez", "Richard Lee", "Charlotte Walker", "Joseph Hall",
    "Amelia Allen", "Thomas Young", "Harper King", "Charles Wright", "Evelyn Scott",
    "Christopher Green", "Abigail Adams", "Daniel Baker", "Emily Nelson", "Matthew Carter",
    "Elizabeth Mitchell", "Anthony Roberts", "Sofia Turner", "Mark Phillips", "Avery Campbell",
    "Donald Parker", "Ella Evans", "Steven Edwards", "Scarlett Collins", "Andrew Stewart",
    "Grace Morris", "Joshua Rogers", "Chloe Reed", "Kenneth Cook", "Aria Morgan",
    "Kevin Bell", "Lily Murphy", "Brian Bailey", "Zoey Rivera", "George Cooper",
    "Hannah Richardson", "Timothy Cox", "Nora Howard", "Ronald Ward", "Lillian Torres",
    "Jason Peterson", "Ellie Gray", "Jeffrey Ramirez", "Penelope James", "Ryan Watson",
    "Layla Brooks", "Jacob Kelly", "Stella Sanders", "Gary Price", "Hazel Bennett",
    "Nicholas Wood", "Violet Barnes", "Eric Ross", "Aurora Henderson", "Jonathan Coleman",
    "Savannah Jenkins", "Stephen Perry", "Brooklyn Powell", "Larry Long", "Bella Patterson",
    "Justin Hughes", "Lucy Flores", "Scott Washington", "Paisley Butler", "Brandon Simmons",
    "Skylar Foster", "Raymond Gonzales", "Claire Bryant", "Frank Alexander", "Natalie Russell",
    "Benjamin Griffin", "Audrey Hayes", "Gregory Myers", "Madelyn Ford", "Samuel Hamilton",
    "Ruby Graham", "Patrick Sullivan", "Eleanor Wallace", "Alexander Woods", "Alice Cole",
    "Jack West", "Sadie Jordan", "Dennis Owens", "Sophie Reynolds", "Jerry Fisher",
    "Anna Ellis", "Tyler Gibson", "Genesis Marshall", "Aaron Wells", "Willow McDonald"
]

FOODS = [
    "Pizza", "Sushi", "Pasta", "Tacos", "Burgers", "Steak", "Ramen", "Curry",
    "Salad", "Fried Chicken", "Biryani", "Dumplings", "Pho", "Pad Thai", "BBQ Ribs",
    "Ice Cream", "Chocolate", "Falafel", "Shawarma", "Fish and Chips", "Lasagna",
    "Momos", "Samosas", "Spring Rolls", "Burritos", "Nachos", "Mac and Cheese"
]

CITIES = [
    "New York", "London", "Tokyo", "Paris", "Dubai", "Sydney", "Singapore",
    "Los Angeles", "Mumbai", "Barcelona", "Amsterdam", "Rome", "Bangkok",
    "San Francisco", "Toronto", "Berlin", "Hong Kong", "Madrid", "Seattle",
    "Chicago", "Boston", "Miami", "Vancouver", "Melbourne", "Vienna"
]

MOVIES = [
    "The Shawshank Redemption", "The Godfather", "The Dark Knight", "Inception",
    "Pulp Fiction", "Forrest Gump", "The Matrix", "Interstellar", "Gladiator",
    "Titanic", "Avatar", "The Avengers", "Jurassic Park", "Star Wars", "Harry Potter",
    "The Lion King", "Toy Story", "Finding Nemo", "The Notebook", "La La Land",
    "Parasite", "Joker", "Oppenheimer", "Everything Everywhere All at Once", "Top Gun"
]

ACTORS = [
    "Leonardo DiCaprio", "Tom Hanks", "Meryl Streep", "Denzel Washington",
    "Robert De Niro", "Scarlett Johansson", "Morgan Freeman", "Brad Pitt",
    "Jennifer Lawrence", "Christian Bale", "Emma Stone", "Ryan Gosling",
    "Anne Hathaway", "Matthew McConaughey", "Natalie Portman", "Will Smith",
    "Cate Blanchett", "Johnny Depp", "Sandra Bullock", "Tom Cruise",
    "Angelina Jolie", "Robert Downey Jr.", "Chris Hemsworth", "Margot Robbie"
]

COLORS = [
    "#FF5733", "#3357FF", "#33FF57", "#FF33A8", "#FFD700", "#8B4513",
    "#4B0082", "#00CED1", "#FF1493", "#32CD32", "#FF4500", "#9370DB",
    "#00FA9A", "#DC143C", "#1E90FF", "#FF69B4", "#20B2AA", "#FFA500"
]

SPORTS = [
    "Football", "Basketball", "Tennis", "Cricket", "Baseball", "Soccer",
    "Swimming", "Running", "Golf", "Volleyball", "Boxing", "Cycling",
    "Table Tennis", "Badminton", "Hockey", "Rugby", "Skiing", "Surfing"
]

BOOKS = [
    "Harry Potter", "1984", "The Great Gatsby", "To Kill a Mockingbird",
    "The Lord of the Rings", "Pride and Prejudice", "The Catcher in the Rye",
    "The Hobbit", "Fahrenheit 451", "Animal Farm", "Brave New World",
    "The Chronicles of Narnia", "The Alchemist", "The Da Vinci Code",
    "Gone with the Wind", "Moby Dick", "War and Peace", "The Odyssey"
]

MUSIC_GENRES = [
    "Rock", "Pop", "Jazz", "Classical", "Hip Hop", "Electronic",
    "Country", "R&B", "Metal", "Indie"
]

HOBBIES = [
    "Reading", "Gaming", "Cooking", "Photography", "Painting", "Writing",
    "Gardening", "Traveling", "Dancing", "Singing", "Drawing", "Yoga",
    "Hiking", "Fishing", "Camping", "Collecting", "Blogging", "Crafting"
]

COUNTRIES = [
    "USA", "India", "UK", "Canada", "Australia", "Germany", "France",
    "Japan", "China", "Brazil", "Mexico", "Italy", "Spain", "Russia",
    "South Korea", "Netherlands", "Sweden", "Switzerland", "Singapore"
]

def generate_sample_data(num_records=100):
    """Generate sample user preference data"""
    data = []
    
    # Generate records with timestamps spread over the last 30 days
    base_date = datetime.now()
    
    for i in range(num_records):
        # Random timestamp within last 30 days
        days_ago = random.randint(0, 30)
        hours_ago = random.randint(0, 23)
        minutes_ago = random.randint(0, 59)
        timestamp = base_date - timedelta(days=days_ago, hours=hours_ago, minutes=minutes_ago)
        
        record = {
            'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S'),
            'name': random.choice(NAMES),
            'email': f"user{i+1}@example.com",
            'age': random.randint(18, 65),
            'favorite_color': random.choice(COLORS),
            'favorite_food': random.choice(FOODS),
            'favorite_city': random.choice(CITIES),
            'favorite_movie': random.choice(MOVIES),
            'favorite_actor': random.choice(ACTORS),
            'favorite_sport': random.choice(SPORTS),
            'favorite_book': random.choice(BOOKS),
            'favorite_music_genre': random.choice(MUSIC_GENRES),
            'hobby': random.choice(HOBBIES),
            'country': random.choice(COUNTRIES)
        }
        data.append(record)
    
    return data

def populate_database(num_records=100):
    """Populate the database with sample data"""
    print(f"Generating {num_records} sample records...")
    sample_data = generate_sample_data(num_records)
    
    print("Connecting to database...")
    conn = sqlite3.connect('user_preferences.db')
    cursor = conn.cursor()
    
    # Create table if it doesn't exist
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
    
    # Create indexes
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_timestamp ON user_preferences(timestamp)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_email ON user_preferences(email)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_age ON user_preferences(age)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_created_at ON user_preferences(created_at)')
    
    print("Inserting records into database...")
    
    # Insert data
    for record in sample_data:
        cursor.execute('''
            INSERT INTO user_preferences 
            (timestamp, name, email, age, favorite_color, favorite_food, 
             favorite_city, favorite_movie, favorite_actor, favorite_sport,
             favorite_book, favorite_music_genre, hobby, country)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            record['timestamp'], record['name'], record['email'], record['age'],
            record['favorite_color'], record['favorite_food'], record['favorite_city'],
            record['favorite_movie'], record['favorite_actor'], record['favorite_sport'],
            record['favorite_book'], record['favorite_music_genre'], record['hobby'],
            record['country']
        ))
    
    conn.commit()
    
    # Get total count
    cursor.execute("SELECT COUNT(*) FROM user_preferences")
    total = cursor.fetchone()[0]
    
    conn.close()
    
    print(f"\n✅ Successfully populated database!")
    print(f"📊 Total records in database: {total}")
    print(f"\n🚀 You can now view the dashboard at: http://localhost:8502")
    print(f"   The dashboard will show all {total} records with visualizations.")

if __name__ == "__main__":
    # You can change this number to populate more or fewer records
    NUM_RECORDS = 100
    
    print("=" * 60)
    print("User Preferences - Sample Data Population Script")
    print("=" * 60)
    
    populate_database(NUM_RECORDS)
    
    print("\n" + "=" * 60)
    print("Done! Refresh your browser to see the updated data.")
    print("=" * 60)
