
import json

def generate_report(articles_file, output_file):
    with open(articles_file, 'r', encoding='utf-8') as f:
        articles = json.load(f)

    report_content = "# تقرير أخبار التقنية والذكاء الاصطناعي الأسبوعي\n\n"
    report_content += "تاريخ التقرير: 12 يونيو 2026\n\n"
    report_content += "--- \n\n"
    report_content += "## ملخص لأهم الأخبار\n\n"

    # Group articles by source for better organization in the report
    articles_by_source = {}
    for article in articles:
        source = article['source']
        if source not in articles_by_source:
            articles_by_source[source] = []
        articles_by_source[source].append(article)

    for source, source_articles in articles_by_source.items():
        report_content += f"### من {source}\n\n"
        for article in source_articles:
            report_content += f"- **[{article['title']}]({article['link']})**\n"
            report_content += f"  {article['description']}\n\n"
        report_content += "\n"

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(report_content)

    print(f"Report generated successfully at {output_file}")

if __name__ == '__main__':
    generate_report('articles.json', 'weekly_tech_report.md')
