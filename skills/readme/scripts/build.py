#!/usr/bin/env python3
"""Print a README skeleton made from templates and components.

build.py web-app                    a template
build.py title clip example prompt  components, in this order
build.py docs/readme.template.md    your own template file
build.py --list                     every template and component

A template is Markdown. A line {{name heading="..." note="..."}} puts a component there.
"heading" replaces the component's heading, and "note" adds a hint for the writer.
"""
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
CALL = re.compile(r'^\{\{([\w-]+)((?:\s+(?:heading|note)="[^"]*")*)\s*\}\}$')


def names(kind):
    return sorted(p.stem for p in (ASSETS / kind).glob("*.md"))


def component(name, heading=None, note=None):
    path = ASSETS / "components" / f"{name}.md"
    if not path.is_file():
        sys.exit(f"No component named '{name}'. Components: {', '.join(names('components'))}")
    use, body = path.read_text().split("\n", 1)
    if heading:
        body, found = re.subn(r"^## .*", lambda _: f"## {heading}", body, count=1, flags=re.M)
        if not found:
            sys.exit(f"Component '{name}' has no heading to replace.")
    if note:
        use = use.replace(" -->", f" {note} -->")
    return f"{use}\n{body.strip()}"


def expand(path):
    out = []
    for line in path.read_text().splitlines():
        call = CALL.match(line.strip())
        if call:
            line = component(call[1], **dict(re.findall(r'(\w+)="([^"]*)"', call[2])))
        elif line.strip().startswith("{{"):
            sys.exit(f"{path.name}: cannot read this line: {line}")
        out.append(line)
    return "\n".join(out).strip()


def build(name):
    template = ASSETS / "templates" / f"{name}.md"
    if template.is_file():
        return expand(template)
    if name.endswith(".md"):
        if not Path(name).is_file():
            sys.exit(f"No file at {name}")
        return expand(Path(name))
    return component(name)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
    elif args == ["--list"]:
        for name in names("templates"):
            build(name)  # stops here when a template is broken
        print("Templates:", ", ".join(names("templates")))
        print("Components:")
        for name in names("components"):
            print(f"  {name}: {component(name).splitlines()[0][5:-4]}")
    else:
        print("\n\n".join(build(name) for name in args))
