import requests
from bs4 import BeautifulSoup

# BBC News URL
url = "https://www.bbc.com/news"

# Send request
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all h2 headings
    headlines = soup.find_all("h2")

    # Save headlines into text file
    with open("headlines.txt", "w", encoding="utf-8") as file:

        file.write("Top News Headlines\n")
        file.write("=" * 30 + "\n\n")

        for i, headline in enumerate(headlines, start=1):

            text = headline.get_text(strip=True)

            if text:
                file.write(f"{i}. {text}\n")

    print("Headlines saved to headlines.txt")

else:
    print("Failed to fetch webpage")