#!/usr/bin/env python3
# Usage: python source_extracter.py news2016zh.json usable_source_content.csv

import json
import csv
import argparse
import sys

SOURCES = {
    "移动中金在线",
    "中国新闻网",
    "中国证券网·上海证券报",
    "新华网",
    "光明网",
    "主流媒体-媒体平台入驻自媒体",
    "新闻-手机主流媒体-",
    "主流媒体-媒体平台",
    "主流媒体-体育",
    "主流媒体-娱乐",
    "移动中金在线",
    "中国新闻网",
    "新华网", 
    "中国证券网·上海证券报",
    "光明网", 
    "全景网", 
    "IT168网", 
    "中国文明网", 
    "央广网", 
    "21世纪网", 
    "国际在线", 
    "广州日报", 
    "环球网", 
    "环球外汇", 
    "环球外汇网", #online version of above 
    "中国证券报",
    "京华时报", 
    "南方都市报", 
    "东北新闻网", 
    "vivijk微微健康网", 
    "中国经济网", 
    "湖北日报", 
    "北极星电力网", 
    "信息时报", 
    "肆客足球App", 
    "昆明日报", 
    "山西新闻网", 
    "楚天都市报", 
    "第一财经日报", 
    "人民网-人民日报", 
    "山西晚报"
}


def extract_source_content(input_path: str, output_path: str) -> None:
    """
    Stream over a large jsonl file, filter by source, and write a CSV with
    columns: source, content.
    """
    # Open input as text and output as CSV
    with open(input_path, "r", encoding="utf-8") as infile, open(
        output_path, "w", encoding="utf-8", newline=""
    ) as outfile:
        writer = csv.writer(outfile)
        writer.writerow(["source", "content"])

        for line_num, line in enumerate(infile, start=1):
            line = line.strip()
            if not line:
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError as e:
                # If a single line is corrupt, skip it and continue
                print(
                    f"Warning: could not parse JSON on line {line_num}: {e}",
                    file=sys.stderr,
                )
                continue

            source = record.get("source")
            content = record.get("content")

            if source in SOURCES and content is not None:
                # csv.writer will take care of quoting and newlines in content
                writer.writerow([source, content])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract source and content from a large jsonl news file."
    )
    parser.add_argument(
        "input",
        help="Path to input jsonl file (one JSON object per line).",
    )
    parser.add_argument(
        "output",
        help="Path to output CSV file.",
    )

    args = parser.parse_args()
    extract_source_content(args.input, args.output)


if __name__ == "__main__":
    main()