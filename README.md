# Traffic TomTom - Demo App

Simple Flask app that displays an interactive TomTom map.

## Features
- Renders TomTom Maps in the browser
- Clean Flask setup with Jinja template

## Requirements
- Python 3.8+
- Packages: `flask`
- TomTom Maps API key

Install packages:
```bash
pip install flask
```

## Setup
1. Set your TomTom API key:
   - Edit `app.py` and set `TOMTOM_API_KEY`
   - The key is passed into the template as `api_key`

2. Run the app:
```bash
python app.py
```

The app will start at `http://127.0.0.1:5000/`.

## Files
- `app.py`: Flask server
- `templates/map.html`: Map page (uses the provided API key)



