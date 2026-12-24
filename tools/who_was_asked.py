"""Has one of us written to these people already? Read-only. Standard library only, Python 3.11+, needs the network.

    python3 -I tools/who_was_asked.py NAME NAME PLACE ...

Give the family names of all authors, the place and the institute. Prints the lines with one of these words from the first
posts and the comments of #1062 and #26, where we note our requests. PR reviews are not searched. Case and accents do not
matter. A line may be a mere idea, so open the link. No line does not prove that nobody asked.
The rules are in AGENTS.md, "Writing to the people who hold the data"."""
import json
import re
import sys
import unicodedata
from urllib.request import urlopen

API = "https://api.github.com/repos/DenisSergeevitch/whales2human/issues"
THREADS = (1062, 26)


def plain(text):
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def said():
    """The first post and all comments of each thread."""
    for number in THREADS:
        yield json.load(urlopen(f"{API}/{number}", timeout=30))
        page = 1
        while comments := json.load(urlopen(f"{API}/{number}/comments?per_page=100&page={page}", timeout=30)):
            yield from comments
            page += 1


def mentions(words, posts):
    want = re.compile("|".join(rf"\b{re.escape(plain(w))}\b" for w in words), re.I)
    for post in posts:
        lines = [" ".join(line.split()) for line in (post["body"] or "").splitlines() if want.search(plain(line))]
        if lines:
            yield f"{post['created_at'][:10]} @{post['user']['login']} {post['html_url']}", lines


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit(__doc__)
    found = list(mentions(sys.argv[1:], said()))
    for head, lines in found:
        print(head, *("    " + line for line in lines), sep="\n")
    print(f"{len(found)} posts name one of: {', '.join(sys.argv[1:])}")
