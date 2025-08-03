#!/bin/bash
# Startup script for Render deployment

# Create database directory if it doesn't exist
mkdir -p database

# Run the seed script to populate the database
python seed_database.py

# Start the FastAPI application
uvicorn app.main:app --host 0.0.0.0 --port $PORT 