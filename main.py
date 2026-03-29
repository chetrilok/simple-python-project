import os
import requests
import sys
from dotenv import load_dotenv

# 1. Load variables from the .env file
load_dotenv()

def main():
    
    # 2. Get the API URL from environment variables
    api_url = os.getenv("API_URL")

    print(f"Attempting to fetch data from: {api_url}")

    if not api_url:
        print("Error: API_URL not found in .env file.")
        return

    try:
        response = requests.get(api_url)
        response.raise_for_status()

        data = response.json()
        
        # GitHub events return a list; we check if it's not empty
        if isinstance(data, list) and len(data) > 0:
            print(f"Successfully fetched {len(data)} events.")
            # Note: Not all events have an 'action' key, using .get() for safety
            action = data[0].get('payload', {}).get('action', 'N/A')
            print(f"First event payload snippet (action): {action}")
        else:
            print("Fetched data, but it wasn't in the expected list format.")

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()