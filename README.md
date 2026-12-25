# Weekly Tech News Automation

نظام أتمتة يجمع أخبار التقنية والذكاء الاصطناعي من خلاصات RSS، ثم يبني تقريراً أسبوعياً بصيغة Markdown.

[![CI](https://github.com/tahadeab/weekly-tech-news-automation/actions/workflows/ci.yml/badge.svg)](https://github.com/tahadeab/weekly-tech-news-automation/actions/workflows/ci.yml)
[![CodeQL](https://github.com/tahadeab/weekly-tech-news-automation/actions/workflows/codeql.yml/badge.svg)](https://github.com/tahadeab/weekly-tech-news-automation/actions/workflows/codeql.yml)

## المكونات

| الملف | الوظيفة |
|---|---|
| `rss_collector.py` | جلب خلاصات RSS وتحويلها إلى قائمة مقالات |
| `report_generator.py` | توليد تقرير Markdown مجمّع حسب المصدر |
| `full_workflow.py` | تشغيل سير العمل كاملاً مع دعم `--dry-run` |
| `tests/` | اختبارات وحدات بدون اتصال بالإنترنت |

## المتطلبات

- Python 3.10 أو أحدث (يُختبر على Python 3.11)
- الحزم مثبّتة في `requirements.txt`

## التشغيل المحلي

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
cp .env.example .env   # اختياري: تخصيص المصادر ومسارات المخرجات
python full_workflow.py --dry-run
```

المخرجات:

- `articles.json`: المقالات المجمّعة.
- `weekly_tech_report.md`: التقرير النهائي.

## متغيرات البيئة

انسخ `.env.example` إلى `.env` وعدّل القيم عند الحاجة:

| المتغير | الوصف | الافتراضي |
|---|---|---|
| `RSS_FEEDS` | مصادر بصيغة `Name=URL` مفصولة بفواصل | WIRED Top Stories |
| `ARTICLES_OUTPUT` | مسار ملف المقالات | `articles.json` |
| `REPORT_OUTPUT` | مسار التقرير | `weekly_tech_report.md` |

## الاختبارات والفحص

```bash
pip install -r requirements-dev.txt
ruff check .
pytest -q
```

## الترخيص

هذا المشروع مرخص بموجب رخصة MIT — انظر [LICENSE](LICENSE).
