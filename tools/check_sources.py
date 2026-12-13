"""Optional Europe PMC check. Prints abstracts for manual review, never writes files."""
import json
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import urlopen


LEDGER = Path(__file__).resolve().parents[1] / "science/references.md"
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def sources():
    for line in LEDGER.read_text(encoding="utf-8").splitlines():
        if line.startswith("**"):
            match = re.match(r"\*\*([A-Z])\*\* · (\S+).*?https://doi.org/(10\.\d{4,9}/[-a-zA-Z0-9._]+)\)", line)
            if not match:
                raise ValueError(f"Check source format: {line}")
            key, author, doi = match.groups()
            yield key, author.rstrip(','), doi


def lookup(author, doi):
    query = urlencode(dict(query=f'DOI:"{doi}"', format="json", resultType="core"))
    with urlopen(f"{API}?{query}", timeout=15) as response:
        rows = json.load(response)["resultList"]["result"]
    articles = [r for r in rows if r.get("doi", "").lower() == doi.lower()
                and r.get("authorString", "").casefold().startswith(author.casefold())]
    if not articles or not articles[0].get("abstractText"):
        raise ValueError("Check DOI, first author or missing abstract")
    return articles[0]


if __name__ == "__main__":
    failed = False
    for key, author, doi in sources():
        print(key, author, doi)
        try:
            article = lookup(author, doi)
            print(article["title"], article["pubYear"], article["abstractText"], sep="\n")
        except (OSError, KeyError, ValueError) as exc:
            failed = True
            print("Unverified:", exc)
    raise SystemExit(int(failed))
