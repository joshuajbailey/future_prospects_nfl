from flask import Flask, jsonify
from flask_cors import CORS
import datetime
import random # Used to simulate data changes

# This is a placeholder for your real data-fetching and processing logic.
# In a real-world application, this function would make several API calls.
def get_player_data(player_name, rank):
    """
    Fetches and generates data for a single player.
    This function is a MOCK. It simulates fetching data from external sources.
    """
    positions = ["QB", "S", "DT", "EDGE", "OT", "RB"]
    schools = ["Alabama", "Ohio State", "Texas", "Clemson", "LSU", "Georgia"]
    
    # Simulate fetching a real image URL
    # Replace these with real URLs you find for each player
    photo_urls = {
        "Caleb Downs": "https://ohiostatebuckeyes.com/wp-content/uploads/2023/12/Caleb-Downs-HS.jpg",
        "Peter Woods": "https://clemsontigers.com/wp-content/uploads/2023/06/Woods_Peter-1.jpg",
        "LaNorris Sellers": "https://gamecocksonline.com/wp-content/uploads/2023/12/Sellers-LaNorris-1.jpg"
        # Add more real URLs here for other players
    }

    return {
        "rank": rank,
        "name": player_name,
        "position": random.choice(positions),
        "school": random.choice(schools),
        "photoUrl": photo_urls.get(player_name, "https://via.placeholder.com/250"), # Default placeholder
        "summary": f"This is a dynamically generated AI summary for {player_name}, who is making a strong case as a top prospect due to his recent performances.",
        "stats": {
            "Stat 1": f"{random.randint(10, 100)}",
            "Stat 2": f"{random.randint(1, 20)}",
            "Stat 3": f"{random.randint(200, 1000)}"
        },
        "draftProjection": f"Round {random.randint(1, 3)}"
    }

# Initialize the Flask application
app = Flask(__name__)

# Configure CORS for a specific origin and allow credentials
# The origin must not be a wildcard (*)
CORS(app)

@app.route('/api/prospects')
def get_prospects():
    """
    This is the main API endpoint. It gets the latest player list and returns it as JSON.
    """
    # In a real app, this list would be fetched from a database or by scraping a website.
    # We will simulate a changing list to show the dynamic capabilities.
    all_players = [
        "Caleb Downs", "Peter Woods", "LaNorris Sellers", "Spencer Fano", 
        "Keldric Faulk", "T.J. Parker", "Garrett Nussmeier", 
        "Kadyn Proctor", "Jeremiyah Love", "Carson Beck", "Arch Manning"
    ]
    # Simulate a changing Top 10 by shuffling and picking 10 players
    random.shuffle(all_players)
    latest_top_10_names = all_players[:10]

    prospect_data = []
    for i, name in enumerate(latest_top_10_names):
        prospect_data.append(get_player_data(name, i + 1))

    response = {
        "lastRefreshed": datetime.datetime.now().strftime("%B %d, %Y, %I:%M %p ET"),
        "prospects": prospect_data
    }
    
    return jsonify(response)

# This allows you to run the app by executing "python app.py"
if __name__ == '__main__':
    app.run(debug=True)


