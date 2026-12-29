"""Read a playbook effect and its shared constraints. No external packages."""

import argparse
import re
from pathlib import Path

REFERENCES = Path(__file__).resolve().parents[1] / "references"
EFFECT = re.compile(r"^### ((?:方向 )?\d{2,})(?:：| +)(.+)$")


def blocks(markdown):
    """Yield (id, title, original text). Outside numbered sections text is shared."""
    key = title = fence = ""
    lines = []
    for line in markdown.splitlines(keepends=True):
        fence_start = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(re.escape(fence[0]) + f"{{{len(fence)},}}", line.strip()):
                fence = ""
        elif fence_start:
            fence = fence_start.group(1)
        elif line.startswith(("# ", "## ", "### ")):
            if lines:
                yield key, title, "".join(lines)
            heading = EFFECT.match(line)
            key, title = heading.groups() if heading else ("", "")
            lines = []
        lines.append(line)
    if fence:
        raise ValueError("Markdown 代码块未闭合，请先检查原文。")
    if lines:
        yield key, title, "".join(lines)


def select(markdown, queries):
    try:
        parts = list(blocks(markdown))
    except ValueError:
        return markdown
    chosen = set()
    for query in queries:
        term = query.strip().casefold()
        matches = [
            k
            for k, name, _ in parts
            if k and (k == term or (not term.isdecimal() and term in name.casefold()))
        ]
        if not term or len(matches) != 1:
            return markdown
        chosen.add(matches[0])
    if not chosen:
        return markdown
    return "".join(chunk for k, _, chunk in parts if not k or k in chosen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("topic", help="专题文件名或唯一前缀")
    parser.add_argument("effects", nargs="*", help="标题关键词或编号，未命中回读全文")
    parser.add_argument("--list", action="store_true", help="只列标题")
    args = parser.parse_args()
    name = args.topic.removesuffix(".md")
    files = [p for p in REFERENCES.glob("[a-z]*.md") if p.stem.startswith(name)]
    exact = [p for p in files if p.stem == name]
    if len(exact or files) != 1:
        parser.error("请用索引中的唯一文件名。匹配到 " + ", ".join(sorted(p.stem for p in files)))
    markdown = (exact or files)[0].read_text(encoding="utf-8")
    if args.list:
        try:
            titles = [f"{k} {title}" for k, title, _ in blocks(markdown) if k]
        except ValueError as error:
            parser.error(str(error))
        print("\n".join(titles) if titles else "该专题按整篇读取。")
    else:
        print(select(markdown, args.effects), end="")


if __name__ == "__main__":
    main()
