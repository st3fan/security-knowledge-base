"""Regenerate the OKF catalog and repository tag index."""

import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

import yaml


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "practices"
DELIMITER = re.compile(r"^---$", re.MULTILINE)


def read_frontmatter(path):
    parts = DELIMITER.split(path.read_text(encoding="utf-8"), maxsplit=2)
    if len(parts) != 3 or parts[0]:
        raise ValueError(f"{path.name} needs YAML frontmatter")
    return parts[1]


def read_topics():
    instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    section = instructions.split("\n## Standard tags\n", 1)[1].split("\n## ", 1)[0]
    return {
        topic: sorted(re.findall(r"`([a-z0-9-]+)`", tags))
        for topic, tags in re.findall(r"^- \*\*(.+?)\*\* — (.+)$", section, re.MULTILINE)
    }


def markdown_link(title, target):
    label = re.sub(r"[\\\[\]]", lambda match: "\\" + match[0], title)
    return f"[{label}]({target})"


def main():
    topics = read_topics()
    by_tag = {tag: [] for tags in topics.values() for tag in tags}
    by_folder = defaultdict(list)
    entries = []
    for path in sorted(BUNDLE.rglob("*.md")):
        relative = path.relative_to(BUNDLE)
        if path.name in {"index.md", "log.md"} or any(part.startswith(".") for part in relative.parts):
            continue
        metadata = yaml.safe_load(read_frontmatter(path))
        tags = metadata["tags"]
        if len(relative.parts) != 2 or not tags or path.parent.name != tags[0]:
            raise ValueError(f"{path.relative_to(ROOT)} must be filed under its first tag")
        entries.append((path, metadata))

    entries.sort(key=lambda entry: (entry[1]["title"].casefold(), entry[0]))
    for path, metadata in entries:
        title = metadata["title"]
        relative_path = quote(path.relative_to(ROOT).as_posix())
        by_folder[path.parent.name].append(
            f"* {markdown_link(title, quote(path.name))} - {metadata['description']}\n"
        )
        for tag in metadata["tags"]:
            if tag not in by_tag:
                raise ValueError(f"{path.relative_to(ROOT)} uses an undeclared tag {tag!r}")
            by_tag[tag].append(f"- {markdown_link(title, relative_path)}\n")

    write_catalogs(topics, by_folder)
    write_tag_index(topics, by_tag)


def write_catalogs(topics, by_folder):
    index = BUNDLE / "index.md"
    lines = [f"---{read_frontmatter(index)}---\n\n# Security practices\n\n"]
    for topic, tags in topics.items():
        folders = [tag for tag in tags if tag in by_folder]
        if not folders:
            continue
        lines.append(f"## {topic}\n\n")
        for tag in folders:
            count = len(by_folder[tag])
            quantity = "1 practice" if count == 1 else f"{count} practices"
            lines.append(f"* [{tag}]({tag}/) - {quantity}\n")
        lines.append("\n")
    index.write_text("".join(lines).rstrip() + "\n", encoding="utf-8")

    for tag, entries in by_folder.items():
        (BUNDLE / tag / "index.md").write_text(f"# {tag}\n\n" + "".join(entries), encoding="utf-8")


def write_tag_index(topics, by_tag):
    index = ROOT / "INDEX.md"
    introduction = index.read_text(encoding="utf-8").split("| Topic | Tags |", 1)[0]
    lines = [introduction, "| Topic | Tags |\n| --- | --- |\n"]
    for topic, tags in topics.items():
        links = " · ".join(f"[{tag}](#{tag})" for tag in tags)
        lines.append(f"| {topic} | {links} |\n")

    for tag, entries in sorted(by_tag.items()):
        lines.append(f"\n## {tag}\n\n")
        lines.extend(entries)
    index.write_text("".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
