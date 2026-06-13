
import requests
from bs4 import BeautifulSoup

def fetch_rss_feed(url):
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()  # Raise an exception for HTTP errors
        return response.content
    except requests.exceptions.RequestException as e:
        print(f"Error fetching RSS feed from {url}: {e}")
        return None

def parse_rss_feed(xml_content):
    if not xml_content:
        return []
    soup = BeautifulSoup(xml_content, 'xml')
    articles = []
    for item in soup.find_all('item'):
        title = item.find('title').text if item.find('title') else 'No Title'
        link = item.find('link').text if item.find('link') else 'No Link'
        description = item.find('description').text if item.find('description') else 'No Description'
        articles.append({'title': title, 'link': link, 'description': description})
    return articles

def main():
    rss_feeds = {
        'WIRED Top Stories': 'https://www.wired.com/feed/rss',



    }

    all_articles = []
    for source, url in rss_feeds.items():
        print(f"Fetching articles from {source} ({url})...")
        xml_content = fetch_rss_feed(url)
        if xml_content:
            articles = parse_rss_feed(xml_content)
            for article in articles:
                article['source'] = source
            all_articles.extend(articles)
            print(f"Successfully fetched {len(articles)} articles from {source}.")
    
    # For demonstration, print the first few articles
    import json
    with open('articles.json', 'w', encoding='utf-8') as f:
        json.dump(all_articles, f, ensure_ascii=False, indent=4)

if __name__ == '__main__':
    main()
