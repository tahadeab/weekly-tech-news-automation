"""Generate a Markdown weekly tech-news report from collected articles."""

import json
import os
from datetime import UTC, datetime


def build_report(articles, report_date=None):
    """Build the Markdown report string for a list of articles."""
    if report_date is None:
        report_date = datetime.now(UTC).strftime("%Y-%m-%d")

    lines = [
        "# تقرير أخبار التقنية والذكاء الاصطناعي الأسبوعي",
        "",
        f"تاريخ التقرير: {report_date}",
        "",
        "---",
        "",
        "## ملخص لأهم الأخبار",
        "",
    ]

    articles_by_source = {}
    for article in articles:
        source = article.get("source") or "مصادر أخرى"
        articles_by_source.setdefault(source, []).append(article)

    for source, source_articles in articles_by_source.items():
        lines.append(f"### من {source}")
        lines.append("")
        for article in source_articles:
            title = article.get("title") or "No Title"
            link = article.get("link") or "#"
            description = article.get("description") or ""
            lines.append(f"- **[{title}]({link})**")
            lines.append(f"  {description}")
            lines.append("")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def generate_report(articles_file, output_file, report_date=None):
    """Read articles from JSON and write the Markdown report file."""
    with open(articles_file, "r", encoding="utf-8") as handle:
        articles = json.load(handle)

    if not isinstance(articles, list):
        raise TypeError("articles JSON must contain a list of articles")

    report_content = build_report(articles, report_date=report_date)
    with open(output_file, "w", encoding="utf-8") as handle:
        handle.write(report_content)

    print(f"Report generated successfully at {output_file}")
    return output_file


def main():
    output_file = generate_report(
        os.getenv("ARTICLES_OUTPUT", "articles.json"),
        os.getenv("REPORT_OUTPUT", "weekly_tech_report.md"),
    )
    print(f"Saved report to {output_file}")


if __name__ == "__main__":
    main()
