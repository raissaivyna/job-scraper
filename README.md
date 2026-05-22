# Job Scraper

A Python web scraper that extracts job listings from Fake Python Jobs site.

## What it does

- Fetches job listings from https://realpython.github.io/fake-jobs/
- Extracts title, company, location and apply URL for each job
- Saves results to a CSV file
- Handles missing fields and request errors

## Requirements

    pip install -r requirements.txt

## Usage

    python3 scraper.py

## Output example

    title,company,location,url
    Senior Python Developer,Payne Roberts and Davis,Stewartbury AA,...
    Energy engineer,Vasquez-Davidson,Christopherville AA,...

## Technologies

- Python 3
- requests
- BeautifulSoup4
- csv (built-in)
