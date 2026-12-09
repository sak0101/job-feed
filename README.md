# job-feed-starter

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

## Run tests
    pip install pytest
    python -m pytest -q

## Run the API (no dependencies)
    python app.py
    open http://localhost:8000/jobs?city=Pune&q=analyst

Query params: `city` (aliases like Bangalore/Gurgaon work, case-insensitive), `q` (title contains), `fresher_only` (default true). JSON, newest first.

Live: <PASTE YOUR RENDER URL HERE>/jobs?city=Pune&q=analyst

See NOTES.md for what was fixed.
