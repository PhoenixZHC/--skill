#!/usr/bin/env python3
"""Create a lightweight index and keyword analysis for downloaded Mao texts."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path


CATEGORIES: dict[str, list[str]] = {
    "实事求是与调查研究": ["实事求是", "调查", "研究", "本本主义", "主观主义", "客观"],
    "实践论与认识论": ["实践", "认识", "经验", "理论", "检验", "知和行"],
    "矛盾分析": ["矛盾", "主要矛盾", "矛盾的主要方面", "对立", "统一"],
    "群众路线": ["群众", "人民", "从群众中来", "到群众中去", "为人民服务"],
    "战略战术": ["战略", "战术", "持久战", "阶段", "形势", "任务"],
    "组织领导": ["领导", "党委", "纪律", "团结", "批评", "作风", "方法"],
    "统一战线": ["统一战线", "联合", "团结", "政策", "独立自主"],
    "建设时期": ["建设", "工业", "农业", "社会主义", "人民内部矛盾", "十大关系"],
}


def load_manifest(path: Path) -> list[dict[str, object]]:
    return json.loads(path.read_text(encoding="utf-8"))


def portable_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def extract_date(text: str) -> str:
    head = text[:800]
    patterns = [
        r"（([一二三四五六七八九〇零\d]{4}年[^）]{0,20})）",
        r"\(([0-9]{4}[^)]{0,20})\)",
    ]
    for pattern in patterns:
        match = re.search(pattern, head)
        if match:
            return match.group(1)
    return ""


def count_terms(text: str) -> dict[str, int]:
    result: dict[str, int] = {}
    for category, terms in CATEGORIES.items():
        result[category] = sum(text.count(term) for term in terms)
    return result


def top_keywords(text: str, limit: int) -> list[tuple[str, int]]:
    words = re.findall(r"[\u4e00-\u9fff]{2,6}", text)
    stop = {"我们", "他们", "这个", "一个", "问题", "中国", "不是", "就是", "应该", "可以", "没有"}
    counts = Counter(word for word in words if word not in stop)
    return counts.most_common(limit)


def write_markdown(path: Path, items: list[dict[str, object]]) -> None:
    lines = [
        "# 语料分析索引",
        "",
        "用途：由 `scripts/analyze_mao_sources.py` 生成，帮助 Skill 快速知道哪些原文和哪些方法主题相关。",
        "",
        "## 总览",
        "",
        f"- 已分析文本数：{len(items)}",
        "",
        "## 主题命中最高的文本",
        "",
    ]
    for category in CATEGORIES:
        ranked = sorted(items, key=lambda item: item["category_counts"][category], reverse=True)[:8]
        lines.append(f"### {category}")
        lines.append("")
        for item in ranked:
            count = item["category_counts"][category]
            if not count:
                continue
            lines.append(f"- {item['title']}：{count} 次，文件 `{item['text_file']}`")
        lines.append("")

    lines.extend(["## 文本清单", ""])
    for item in items:
        date = f"（{item['date']}）" if item["date"] else ""
        lines.append(f"- {item['title']}{date}：`{item['text_file']}`")
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="sources/originals/manifest.json")
    parser.add_argument("--out-json", default="analysis/mao_source_analysis.json")
    parser.add_argument(
        "--out-md",
        default="skills/seek-truth-from-facts/references/corpus-index.md",
    )
    parser.add_argument("--top-keywords", type=int, default=20)
    args = parser.parse_args()

    manifest_path = Path(args.manifest)
    items = []
    for item in load_manifest(manifest_path):
        if item.get("status") not in {"ok", "cached"} or not item.get("text_file"):
            continue
        text_path = Path(str(item["text_file"]))
        if not text_path.exists():
            continue
        text = text_path.read_text(encoding="utf-8", errors="replace")
        items.append(
            {
                "title": item["title"],
                "url": item["url"],
                "text_file": portable_path(text_path),
                "date": extract_date(text),
                "characters": len(text),
                "category_counts": count_terms(text),
                "top_keywords": top_keywords(text, args.top_keywords),
            }
        )

    out_json = Path(args.out_json)
    out_md = Path(args.out_md)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_markdown(out_md, items)
    print(f"Analyzed {len(items)} texts")
    print(f"Wrote {out_json}")
    print(f"Wrote {out_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
