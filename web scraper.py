import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
URL = "https://quotes.toscrape.com/"

try:
    # Send GET request
    response = requests.get(URL)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all quote containers
    quotes = soup.find_all("div", class_="quote")

    # Store data
    data = []

    for quote in quotes:
        text = quote.find("span", class_="text").get_text(strip=True)
        author = quote.find("small", class_="author").get_text(strip=True)

        tags = quote.find_all("a", class_="tag")
        tag_list = [tag.get_text(strip=True) for tag in tags]

        data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tag_list)
        })

    # Create DataFrame
    df = pd.DataFrame(data)

    # Save to CSV
    df.to_csv("quotes_dataset.csv", index=False, encoding="utf-8")

    # Display output
    print("\n========== WEB SCRAPING COMPLETED ==========\n")
    print(df)
    print("\nTotal Quotes Scraped:", len(df))
    print("\nDataset saved as 'quotes_dataset.csv'")

except requests.exceptions.RequestException as e:
    print("Error while connecting to the website:")
    print(e)

except Exception as e:
    print("Unexpected Error:")
    print(e)
