import requests

import rss_collector

SAMPLE_RSS = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Sample Feed</title>
    <item>
      <title>First Article</title>
      <link>https://example.com/first</link>
      <description>First description</description>
    </item>
    <item>
      <title>Second Article</title>
      <link>https://example.com/second</link>
    </item>
  </channel>
</rss>
"""


def test_parse_rss_feed_extracts_articles():
    articles = rss_collector.parse_rss_feed(SAMPLE_RSS.encode("utf-8"))

    assert len(articles) == 2
    assert articles[0] == {
        "title": "First Article",
        "link": "https://example.com/first",
        "description": "First description",
    }
    assert articles[1]["description"] == "No Description"


def test_parse_rss_feed_returns_empty_list_for_invalid_input():
    assert rss_collector.parse_rss_feed(None) == []
    assert rss_collector.parse_rss_feed(b"") == []


def test_fetch_rss_feed_handles_network_errors(monkeypatch):
    def raise_error(*args, **kwargs):
        raise requests.exceptions.ConnectionError("offline")

    monkeypatch.setattr(rss_collector.requests, "get", raise_error)

    assert rss_collector.fetch_rss_feed("https://example.com/feed") is None


def test_get_configured_feeds_parses_env_value(monkeypatch):
    monkeypatch.setenv("RSS_FEEDS", "Example=https://example.com/rss, News=https://news.example/rss")

    feeds = rss_collector.get_configured_feeds()

    assert feeds == {
        "Example": "https://example.com/rss",
        "News": "https://news.example/rss",
    }


def test_get_configured_feeds_falls_back_to_defaults(monkeypatch):
    monkeypatch.setenv("RSS_FEEDS", "invalid-entry-without-equals")

    feeds = rss_collector.get_configured_feeds()

    assert feeds == rss_collector.DEFAULT_FEEDS


def test_collect_articles_adds_source_and_skips_failed_feeds(monkeypatch):
    def fake_fetch(url, timeout=30):
        if url == "https://example.com/fail":
            return None
        return SAMPLE_RSS.encode("utf-8")

    monkeypatch.setattr(rss_collector, "fetch_rss_feed", fake_fetch)

    articles = rss_collector.collect_articles(
        {"Good": "https://example.com/ok", "Bad": "https://example.com/fail"}
    )

    assert len(articles) == 2
    assert all(article["source"] == "Good" for article in articles)
