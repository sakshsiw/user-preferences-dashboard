"""
Script to populate sample data into the CSV file
Run this to quickly add test data for the CSV version
"""

import pandas as pd
import random
from datetime import datetime, timedelta
import os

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
            'favorite_actor': random.choice(ACTORS)
        }
        data.append(record)
    
    return data

def populate_csv(num_records=100):
    """Populate the CSV file with sample data"""
    csv_file = 'user_preferences.csv'
    
    print(f"Generating {num_records} sample records...")
    sample_data = generate_sample_data(num_records)
    
    # Create DataFrame
    df_new = pd.DataFrame(sample_data)
    
    # Check if CSV already exists
    if os.path.exists(csv_file):
        print(f"Found existing CSV file with data...")
        df_existing = pd.read_csv(csv_file)
        df = pd.concat([df_existing, df_new], ignore_index=True)
        print(f"Appending {num_records} new records to existing data...")
    else:
        print("Creating new CSV file...")
        df = df_new
    
    # Save to CSV
    df.to_csv(csv_file, index=False)
    
    print(f"\n✅ Successfully populated CSV file!")
    print(f"📊 Total records in CSV: {len(df)}")
    print(f"📁 File location: {os.path.abspath(csv_file)}")
    print(f"\n🚀 You can now view the CSV dashboard at: http://localhost:8501")
    print(f"   The dashboard will show all {len(df)} records with visualizations.")

if __name__ == "__main__":
    # You can change this number to populate more or fewer records
    NUM_RECORDS = 100
    
    print("=" * 60)
    print("User Preferences - CSV Data Population Script")
    print("=" * 60)
    
    populate_csv(NUM_RECORDS)
    
    print("\n" + "=" * 60)
    print("Done! Refresh your browser to see the updated data.")
    print("=" * 60)
