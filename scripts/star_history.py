"""Record one public GitHub star count per UTC day and render the README chart."""
from datetime import date, datetime, timezone
from json import dumps, loads
from pathlib import Path
from urllib.request import Request, urlopen

REPO = "xiaokangxxs/xiaokangxxs-miniature-city-atlas"
ASSETS = Path(__file__).resolve().parents[1] / "assets"


def sample():
    request = Request("https://api.github.com/repos/" + REPO,
                      headers={"Accept": "application/vnd.github+json",
                               "User-Agent": "Miniature-City-Atlas"})
    with urlopen(request, timeout=20) as response:
        data = loads(response.read())
    if data.get("full_name") != REPO:
        raise ValueError("Unexpected repository in GitHub response.")
    return data["stargazers_count"]


def draw(history):
    """One point for a single sample. Dates and counts use linear scales."""
    if not isinstance(history, dict) or not history:
        raise ValueError("Expected at least one dated observation.")
    items = []
    for key, count in sorted(history.items()):
        day = date.fromisoformat(key)
        if day.isoformat() != key or type(count) is not int or count < 0:
            raise ValueError("Expected YYYY-MM-DD with a non-negative star count.")
        items.append((day, count))
    first, (last, total) = items[0][0], items[-1]
    peak = max(1, max(value for _, value in items))
    span = (last - first).days
    points = [((448 + (day-first).days / span * 668) if span else 782,
               177 - 109 * value / peak) for day, value in items]
    line = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    x, y = points[-1]
    labels = (f'<text x="448" y="222">{first}</text><text x="1116" y="222" text-anchor="end">{last}</text>'
              if span else f'<text x="782" y="222" text-anchor="middle">{last}</text>')
    status = "UTC SNAPSHOTS" if span else "FIRST SNAPSHOT"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="262" viewBox="0 0 1200 262" role="img" aria-labelledby="name note">
  <title id="name">Star History · {REPO}</title>
  <desc id="note">{total} GitHub stars on {last} UTC. {len(items)} recorded dates.</desc>
  <rect width="1200" height="262" fill="#0d302c"/>
  <rect x="13" y="13" width="1174" height="236" fill="none" stroke="#a69262" opacity=".68"/>
  <path d="M351 42V220" stroke="#dabc81" opacity=".5"/>
  <g font-family="Georgia,serif" fill="#fff2d9">
    <text x="55" y="82" font-size="46" font-style="italic">Star History</text>
    <text x="54" y="174" font-size="72">{total:,}</text>
  </g>
  <g font-family="monospace" font-size="20" fill="#d7bd89">
    <text x="58" y="213" letter-spacing="3">GITHUB STARS</text>
    <text x="1116" y="48" text-anchor="end" font-size="16" letter-spacing="2">{status}</text>
    <text x="429" y="75" text-anchor="end">{peak}</text>
    <text x="429" y="184" text-anchor="end">0</text>
    {labels}
  </g>
  <g fill="none">
    <path stroke="#afbfaa" opacity=".3" stroke-dasharray="4 7" d="M448 68H1116"/>
    <path stroke="#afbfaa" opacity=".6" d="M448 177H1116"/>
    <polyline points="{line}" stroke="#ebc483" stroke-linejoin="round" stroke-width="4"/>
  </g>
  <circle cx="{x:.2f}" cy="{y:.2f}" r="15" fill="#e3b569" opacity=".23"/>
  <circle cx="{x:.2f}" cy="{y:.2f}" r="7" fill="#ffe0a3" stroke="#0d302c" stroke-width="2"/>
</svg>
'''


def main():
    path = ASSETS / "stars.json"
    history = loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    count = sample()
    today = datetime.now(timezone.utc).date().isoformat()
    history[today] = count
    svg = draw(history)
    path.write_text(dumps(history, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (ASSETS / "star-history.svg").write_text(svg, encoding="utf-8")
    print(f"{REPO}: {count} stars · {today} UTC")


if __name__ == "__main__":
    main()
