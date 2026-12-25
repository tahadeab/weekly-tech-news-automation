"""End-to-end workflow: collect RSS articles, then generate the weekly report."""

import argparse
import os

from report_generator import generate_report
from rss_collector import collect_articles, save_articles


def load_env_file(path=".env"):
    """Load KEY=VALUE pairs from a local .env file without overriding env vars."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def run_workflow(
    articles_file=None,
    output_file=None,
    dry_run=False,
    feeds=None,
    report_date=None,
):
    """Collect articles and build the report.

    Network access is only used while collecting feeds. Email delivery is
    intentionally skipped in dry-run mode and not configured by default.
    """
    articles_file = articles_file or os.getenv("ARTICLES_OUTPUT", "articles.json")
    output_file = output_file or os.getenv("REPORT_OUTPUT", "weekly_tech_report.md")

    print("Starting Weekly Tech News Workflow...")
    print("Step 1: Collecting RSS feeds...")
    articles = collect_articles(feeds=feeds)
    save_articles(articles, articles_file)
    print(f"Collected {len(articles)} articles -> {articles_file}")

    print("Step 2: Generating report...")
    generate_report(articles_file, output_file, report_date=report_date)
    print(f"Report saved -> {output_file}")

    if dry_run:
        print("Step 3: Dry run enabled; skipping email delivery.")
    else:
        print("Step 3: Email delivery is not configured; skipping delivery.")

    print("Workflow completed successfully.")
    return {
        "article_count": len(articles),
        "articles_file": articles_file,
        "report_file": output_file,
        "dry_run": dry_run,
    }


def main(argv=None):
    load_env_file()
    parser = argparse.ArgumentParser(
        description="Collect tech news from RSS feeds and generate a weekly report."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Run collection and report generation without sending email.",
    )
    parser.add_argument(
        "--articles-file",
        default=os.getenv("ARTICLES_OUTPUT", "articles.json"),
        help="Path for the intermediate articles JSON file.",
    )
    parser.add_argument(
        "--output",
        default=os.getenv("REPORT_OUTPUT", "weekly_tech_report.md"),
        help="Path for the generated Markdown report.",
    )
    parser.add_argument(
        "--date",
        default=None,
        help="Report date (YYYY-MM-DD). Defaults to today's date in UTC.",
    )
    args = parser.parse_args(argv)
    return run_workflow(
        articles_file=args.articles_file,
        output_file=args.output,
        dry_run=args.dry_run,
        report_date=args.date,
    )


if __name__ == "__main__":
    main()
