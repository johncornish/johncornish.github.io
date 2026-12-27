from zoneinfo import ZoneInfo
import datetime as dt
import json
from pathlib import Path
import re

import yaml


def publish(now):
    start = (now - dt.timedelta(days=now.weekday())).replace(
        hour=14, minute=0, second=0, microsecond=0)
    if now < start:
        raise ValueError("Monday's slot hasn't opened yet")
    report = Path("_data/publication.json")
    if report.exists() and json.loads(report.read_text()).get("slot") == start.isoformat():
        print("Already published for this slot")
        return

    queue = {}
    for path in Path("_staged").iterdir():
        if path.name.startswith("."):
            continue
        prefix = re.match(r"([0-9]+)-?", path.name)
        slug = path.name[prefix.end():] if prefix else path.name
        if (not re.fullmatch(r"[\w][\w -]*\.(?:md|markdown|html)", slug)
                or path.is_symlink() or not path.is_file()):
            raise ValueError(f"Invalid staged article: {path}")
        order = (0, int(prefix[1])) if prefix else (1, slug.casefold())
        if order in queue:
            raise ValueError(f"Duplicate position: {order}")
        queue[order] = path, slug
    if not queue:
        print("::warning::No staged articles left")
        return
    source, slug = queue[min(queue)]
    local = now.astimezone(ZoneInfo("America/Denver"))
    target = Path("_posts") / f"{local.date()}-{slug}"
    raw = source.read_text()
    match = re.match(r"\A---\n(.*?)^---[ \t]*(?:\n|$)", raw, re.M | re.S)
    if not match:
        raise ValueError("Missing front matter")
    header = match[1]
    meta = yaml.safe_load(header)
    if not meta.get("title") or not meta.get("published", True) or not raw[match.end():].strip():
        raise ValueError("Check title, published flag and article body")
    stamp = local.strftime("date: %Y-%m-%d %H:%M:%S %z")
    if "date" in meta:
        header, count = re.subn(r"^date:.*$", stamp, header, flags=re.M)
        if count != 1:
            raise ValueError("Expected one top-level date")
    else:
        header += stamp + "\n"
    if yaml.safe_load(header)["date"] != stamp[6:]:
        raise ValueError("Invalid date")
    with target.open("x") as out:
        out.write("---\n" + header + raw[match.end(1):])
    source.unlink()
    report.write_text(json.dumps(dict(slot=start.isoformat(), published=local.isoformat(),
                                      remaining=len(queue)-1, article=target.name), indent=2) + "\n")
    print(report.read_text())


if __name__ == "__main__":
    publish(dt.datetime.now(dt.timezone.utc).replace(microsecond=0))
