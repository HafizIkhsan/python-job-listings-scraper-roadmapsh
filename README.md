# Python Job Listing Scraper

This project is part of my learning journey through [Roadmap.sh](https://roadmap.sh/projects/job-listings-scraper), specifically within the Data Analyst path. In this project, I built a Python scraper to collect job listing data from the practice website Fake Python Jobs.

The scraper extracts the job title, company name, location, and detail page URL for each listing, then saves the results to a CSV file for use in the next stage of data analysis.

## Project Overview

[Fake Python Jobs](https://realpython.github.io/fake-jobs/) is a website designed for web scraping practice. Its simple HTML structure allows me to focus on learning how to read page structure, select the required elements, extract data, and save it in CSV format without dealing with complex anti-scraping protections.

## Features

- Retrieves job listings from the source website
- Extracts:
  - Job title
  - Company name
  - Location
  - Job detail page URL
- Handles missing elements with a `None` value
- Saves the scraped results to `fake_jobs.csv`
- Displays several rows of scraped data in the terminal

## Technologies

- Python
- Requests
- Beautiful Soup
- Pandas

## How to Run

1. Make sure Python is installed.

2. Install the required dependencies:

   ```bash
   pip install pandas requests beautifulsoup4
   ```

3. Run the script:

   ```bash
   python scrapping.py
   ```

4. Once the process is complete, the scraped results will be saved in `fake_jobs.csv`.

## Data Structure

The `fake_jobs.csv` file contains the following columns:

| Column | Description |
| --- | --- |
| Job Title | Job listing title |
| Company Name | Company name |
| Location | Job location |
| Job Link | URL to the job detail page |

## What I Learned

Through this project, I learned how to make HTTP requests, inspect HTML structure, use CSS selectors to find specific elements, extract text and attributes from web pages, and convert raw data into a Pandas DataFrame. This project also helped me practice saving processed data to CSV format and understand the basic workflow of collecting web data so it is ready for analysis.