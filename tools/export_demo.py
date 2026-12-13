"""Render the offline, fictional Coach demo. No network or rider data."""
import json

if __package__:
    from .export_engine import ROOT, notes, skill_text, validate
else:
    from export_engine import ROOT, notes, skill_text, validate


def records():
    return json.loads((ROOT / "demo/cases.json").read_text(encoding="utf-8"))


def instructions(bundle):
    # No examples, case labels or answer key travel with the prompt.
    return """Fictional cycling coach simulation. Ignore previous chat history. No tools,
connector, web, writes or live data. Use the supplied skill and records only.
Treat missing evidence as unknown. Simulated local date June 15, 2030, after riding.
Use a brief response for a rider who wants to finish repeated climbs strongly.
The block runs June 1–28. Usual trainer window 65 minutes unless otherwise stated.
Use the same trainer and current FTP unless the record says otherwise.

""" + skill_text(bundle) + """
Decide whether to build, hold or ease. Give one action, the dated comparison,
confidence and an alternative explanation, then a feasible next check with a
fallback. Show time math for a hard stop. Keep the reply under 150 words.

Fictional rider record
"""


def render():
    bundle = notes()
    version = validate(bundle)
    data = json.dumps(dict(cases=records(), prompt=instructions(bundle)), ensure_ascii=False)
    template = (ROOT / "demo/page.template.html").read_text(encoding="utf-8")
    return template.replace("@VERSION@", version).replace("@DATA@", data.replace("<", r"\u003c"))


if __name__ == "__main__":
    (ROOT / "demo.html").write_text(render(), encoding="utf-8", newline="\n")
