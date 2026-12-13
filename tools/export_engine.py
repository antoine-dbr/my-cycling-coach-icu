"""Build and validate the three plain-text notes and self-contained copy page."""
from html import escape
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "Training science principles": "methodology/training-principles.txt",
    "Workout prescription methodology": "methodology/workout-prescription.txt",
    "Cycling coach engine": "engine.txt",
}


def plain_text(source):
    return re.sub(r"^#{1,2} ", "", source, flags=re.MULTILINE)


def notes():
    return {name: plain_text((ROOT / "engine.md").read_text(encoding="utf-8"))
            if path == "engine.txt" else (ROOT / path).read_text(encoding="utf-8")
            for name, path in FILES.items()}


def validate(bundle):
    if set(bundle) != set(FILES):
        raise ValueError("Expected all three shared notes")
    version = bundle["Cycling coach engine"].split("\n")[0].split(" ")[-1]
    if not re.fullmatch(r"v\d+\.\d+", version):
        raise ValueError("Invalid engine version")
    for name, body in bundle.items():
        if not body.startswith(f"{name} {version}\n") or not body.partition("\n")[2].strip():
            raise ValueError(f"Missing or mismatched note: {name}")
        if len(body) > 5999:
            raise ValueError(f"Over 5,999 characters: {name}")
    return version


def copy_page(bundle):
    version = validate(bundle)
    fields = []
    for i, name in enumerate(FILES, 1):
        body = bundle[name]
        fields.append(f"""<section>
<label for="name{i}">{i} / 3 · {escape(name)}</label>
<div class="row"><input id="name{i}" readonly value="{escape(name)}"><button data-field="input">Copy name</button></div>
<label for="body{i}">Note body · {len(body)} characters</label>
<textarea readonly id="body{i}" spellcheck="false">{escape(body)}</textarea>
<button class="copy" data-field="textarea">Copy note text</button>
<div class="result" role="status"></div>
</section>""")
    template = (ROOT / "tools/copy.template.html").read_text(encoding="utf-8")
    return template.replace("@VERSION@", version).replace("@FIELDS@", "\n".join(fields))


if __name__ == "__main__":
    bundle = notes()
    page = copy_page(bundle)
    (ROOT / "engine.txt").write_text(bundle["Cycling coach engine"], encoding="utf-8", newline="\n")
    (ROOT / "copy-engine.html").write_text(page, encoding="utf-8", newline="\n")
    for name, body in bundle.items():
        print(f"{name} · {len(body)} characters")
