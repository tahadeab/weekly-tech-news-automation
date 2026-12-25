"""Collect tech news articles from RSS/Atom feeds."""

import json
import os

import requests
from bs4 import BeautifulSoup

DEFAULT_FEEDS = {
    "WIRED Top Stories": "https://www.wired.com/feed/rss",
}


def fetch_rss_feed(url, timeout=30):
    """Fetch raw feed content, returning None on network errors."""
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as exc:
        print(f"Error fetching RSS feed from {url}: {exc}")
        return None


def parse_rss_feed(xml_content):
    """Parse RSS XML into a list of article dictionaries."""
    if not xml_content:
        return []

    soup = BeautifulSoup(xml_content, "xml")
    articles = []
    for item in soup.find_all("item"):
        title = item.find("title").text.strip() if item.find("title") else "No Title"
        link = item.find("link").text.strip() if item.find("link") else "No Link"
        description = (
            item.find("description").text.strip()
            if item.find("description")
            else "No Description"
        )
        articles.append(
            {
                "title": title,
                "link": link,
                "description": description,
            }
        )
    return articles


def get_configured_feeds(raw_value=None):
    """Return feeds from RSS_FEEDS (Name=URL, comma separated) or defaults."""
    if raw_value is None:
        raw_value = os.getenv("RSS_FEEDS", "")
    raw_value = (raw_value or "").strip()
    if not raw_value:
        return dict(DEFAULT_FEEDS)

    feeds = {}
    for entry in raw_value.split(","):
        entry = entry.strip()
        if not entry or "=" not in entry:
            continue
        name, url = entry.split("=", 1)
        name, url = name.strip(), url.strip()
        if name and url:
            feeds[name] = url
    return feeds or dict(DEFAULT_FEEDS)


def collect_articles(feeds=None):
    """Fetch and parse every configured feed."""
    if feeds is None:
        feeds = get_configured_feeds()

    all_articles = []
    for source, url in feeds.items():
        print(f"Fetching articles from {source} ({url})...")
        xml_content = fetch_rss_feed(url)
        if not xml_content:
            continue
        articles = parse_rss_feed(xml_content)
        for article in articles:
            article["source"] = source
        all_articles.extend(articles)
        print(f"Successfully fetched {len(articles)} articles from {source}.")
    return all_articles


def save_articles(articles, output_file):
    """Write collected articles to a UTF-8 JSON file."""
    with open(output_file, "w", encoding="utf-8") as handle:
        json.dump(articles, handle, ensure_ascii=False, indent=4)
    return output_file


def main():
    articles = collect_articles()
    output_file = os.getenv("ARTICLES_OUTPUT", "articles.json")
    save_articles(articles, output_file)
    print(f"Saved {len(articles)} articles to {output_file}")


if __name__ == "__main__":
    main()
