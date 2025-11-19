import pandas as pd
from flask import Flask, jsonify, request
import gc

app = Flask(__name__)

# Global variable to store the data
overview_data = {}

def load_data():
    """Loads the CSV and converts it to a dictionary for fast, memory-efficient lookups."""
    global overview_data
    try:
        # Load only the necessary columns
        df = pd.read_csv('Overview.csv', usecols=['imdb_id', 'overview'])
        
        # Handle missing overviews
        df['overview'] = df['overview'].fillna("No overview available.")
        
        # Convert to a simple dictionary: { 'tt12345': 'Movie summary...' }
        # This is much faster and lighter than querying the dataframe every time
        overview_data = pd.Series(df.overview.values, index=df.imdb_id).to_dict()
        
        # Clean up the DataFrame to free memory
        del df
        gc.collect()
        
        print(f"Successfully loaded {len(overview_data)} overviews.")
    except FileNotFoundError:
        print("Error: Overview.csv not found.")
        overview_data = {}

# Load data immediately when app starts
load_data()

@app.route('/get_overview', methods=['GET'])
def get_overview():
    # Get the imdb_id from the query parameters
    imdb_id = request.args.get('imdb_id')

    if not imdb_id:
        return jsonify({"error": "imdb_id parameter is required"}), 400

    # Fast dictionary lookup
    overview_text = overview_data.get(imdb_id)

    if overview_text:
        return jsonify({
            "imdb_id": imdb_id,
            "overview": overview_text
        })
    else:
        return jsonify({"error": "IMDB ID not found"}), 404

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "active"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)