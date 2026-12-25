import full_workflow


def test_run_workflow_dry_run_writes_files(monkeypatch, tmp_path):
    calls = {}

    def fake_collect(feeds=None):
        calls["feeds"] = feeds
        return [
            {
                "title": "Test Article",
                "link": "https://example.com/test",
                "description": "Test description",
                "source": "Example",
            }
        ]

    monkeypatch.setattr(full_workflow, "collect_articles", fake_collect)

    articles_file = tmp_path / "articles.json"
    report_file = tmp_path / "report.md"
    result = full_workflow.run_workflow(
        articles_file=str(articles_file),
        output_file=str(report_file),
        dry_run=True,
        feeds={"Example": "https://example.com/rss"},
        report_date="2026-01-15",
    )

    assert calls["feeds"] == {"Example": "https://example.com/rss"}
    assert result["article_count"] == 1
    assert result["dry_run"] is True
    assert articles_file.exists()
    assert report_file.exists()
    content = report_file.read_text(encoding="utf-8")
    assert "Test Article" in content
    assert "تاريخ التقرير: 2026-01-15" in content


def test_main_passes_dry_run_flag(monkeypatch, tmp_path):
    captured = {}

    def fake_run_workflow(
        articles_file=None, output_file=None, dry_run=False, feeds=None, report_date=None
    ):
        captured.update(
            {
                "articles_file": articles_file,
                "output_file": output_file,
                "dry_run": dry_run,
                "report_date": report_date,
            }
        )

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(full_workflow, "run_workflow", fake_run_workflow)

    full_workflow.main(
        ["--dry-run", "--articles-file", "a.json", "--output", "r.md", "--date", "2026-01-15"]
    )

    assert captured == {
        "articles_file": "a.json",
        "output_file": "r.md",
        "dry_run": True,
        "report_date": "2026-01-15",
    }
