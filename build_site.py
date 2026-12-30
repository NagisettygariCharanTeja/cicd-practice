"""Build a one-page website into the site/ folder."""

from pathlib import Path

from bill import DEFAULT_TIP, split_bill

PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Bill splitter</title>
<h1>Bill splitter</h1>
<p>A bill of 120 split by 4 people with a {tip}% tip is <strong>{share}</strong> each.</p>
</html>
"""


def build(folder="site"):
    out = Path(folder)
    out.mkdir(exist_ok=True)
    page = out / "index.html"
    page.write_text(PAGE.format(tip=DEFAULT_TIP, share=split_bill(120, 4)), encoding="utf-8")
    return page


if __name__ == "__main__":
    print("Built", build())
