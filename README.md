# Author: Lok Bahadur Chetri

# Simple Python Project

A lightweight Python script that fetches JSON data from a configurable API URL and processes the response. Currently configured to fetch public events from the **GitHub API**.

---

## What the App Does

1. Reads the target `API_URL` from a `.env` file
2. Makes an HTTP GET request to the URL using the `requests` library
3. Parses the JSON response and checks if it is a list
4. If valid, prints the number of events fetched and the `action` field from the first event's payload
5. Handles errors gracefully — prints a message and exits with a non-zero code on failure

---

## App Architecture

```
┌──────────────────────────────────────────────────────┐
│                     main.py                          │
│                                                      │
│  1. load_dotenv()  ──▶  reads API_URL from .env      │
│                                                      │
│  2. requests.get(api_url)  ──▶  HTTP GET request     │
│                                                      │
│  3. response.json()  ──▶  parse JSON                 │
│                                                      │
│  4. isinstance(data, list)                           │
│       ├── True  ──▶  print count + first action      │
│       └── False ──▶  print warning message           │
│                                                      │
│  5. RequestException  ──▶  print error, sys.exit(1)  │
└──────────────────────────────────────────────────────┘
```

### Key Files

| File | Purpose |
|---|---|
| `main.py` | Main script — fetches and processes API data |
| `.env` | Stores `API_URL` (never committed to Git) |
| `requirements.txt` | Python package dependencies |
| `.gitignore` | Excludes `.env` from version control |

---

## Prerequisites

- Python 3.8+

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd simple-python-project
```

### 2. Create and activate a virtual environment
```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure the API URL

Create a `.env` file in the project root:
```
API_URL=https://api.github.com/events
```

> You can replace the URL with any API endpoint that returns a JSON list.

---

## Running the App

```bash
python main.py
```

**Example output:**
```
Attempting to fetch data from: https://api.github.com/events
Successfully fetched 30 events.
First event payload snippet (action): N/A
```

---

## Dependencies

| Package | Purpose |
|---|---|
| `requests` | HTTP client for making API requests |
| `python-dotenv` | Load environment variables from `.env` |

---

## Configuration

| Variable | Location | Description |
|---|---|---|
| `API_URL` | `.env` | The API endpoint to fetch data from |