import json

import report_generator

ARTICLES = [
    {
        "title": "AI Release",
        "link": "https://example.com/ai",
        "description": "A new AI model.",
        "source": "Example",
    },
    {
        "title": "Security Update",
        "link": "https://example.com/security",
        "description": "A security update.",
        "source": "Example",
    },
    {
        "title": "Weekly Recap",
        "link": "https://example.com/recap",
        "description": "A recap.",
        "source": "Other",
    },
]


def test_build_report_groups_articles_by_source_and_uses_date():
    report = report_generator.build_report(ARTICLES, report_date="2026-01-15")

    assert "تاريخ التقرير: 2026-01-15" in report
    assert "### من Example" in report
    assert "### من Other" in report
    assert report.index("AI Release") < report.index("Security Update")
    assert "[AI Release](https://example.com/ai)" in report


def test_build_report_handles_missing_fields():
    report = report_generator.build_report([{"source": "Example"}], report_date="2026-01-15")

    assert "No Title" in report
    assert "(#)" in report


def test_generate_report_reads_json_and_writes_utf8(tmp_path):
    articles_file = tmp_path / "articles.json"
    output_file = tmp_path / "report.md"
    articles_file.write_text(json.dumps(ARTICLES, ensure_ascii=False), encoding="utf-8")

    result = report_generator.generate_report(
        str(articles_file), str(output_file), report_date="2026-01-15"
    )

    assert result == str(output_file)
    content = output_file.read_text(encoding="utf-8")
    assert "تقرير أخبار التقنية" in content
    assert "AI Release" in content
