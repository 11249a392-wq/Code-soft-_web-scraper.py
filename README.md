# CodeSoft Internship - Task 1: Web Scraping

## Project Overview
This project demonstrates web scraping using Python. The program collects quotes, authors, and tags from a public website and stores the extracted data in a CSV file.

## Objective
The objective of this project is to understand HTML structure, extract data from a public website, and create a custom dataset using Python.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas

## Website Used
https://quotes.toscrape.com/

## Libraries Used

### Requests
Used to send an HTTP request to the website and retrieve the webpage content.

### BeautifulSoup
Used to parse the HTML content and extract quotes, authors, and tags.

### Pandas
Used to organize the extracted data into a DataFrame and save it as a CSV file.

## Working Process
1. Import the required libraries.
2. Send an HTTP request to the website.
3. Parse the HTML using BeautifulSoup.
4. Extract quotes, authors, and tags.
5. Store the extracted data in a Pandas DataFrame.
6. Save the data into a CSV file named `quotes_dataset.csv`.

## Output
The project generates a CSV file named `quotes_dataset.csv` containing the scraped data.
