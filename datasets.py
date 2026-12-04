"""Global manufacturers, chain store locations and private fund investors from SpecStream's ready datasets.

    python datasets.py search "industrial machinery manufacturers germany"   no key, free: matching lists with rows and price
    python datasets.py sample /data/manufacturers/country/germany            no key, free: the 10 newest rows as CSV in ./samples
    python datasets.py starter                                               no key, free: one sample from each of the three datasets
    python datasets.py rows /data/investors/venture-capital-firms --max-cents 500
                                                                             with a key: rows by API, 5 cents a row the first time

Standard library only. The key comes from SPECSTREAM_API_KEY (Agents & API at https://specstream.ai/workspace).
"""

from __future__ import annotations

import csv
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.specstream.ai"
USER_AGENT = "specstream-datasets-starter/1.0"
STARTER = {
    "manufacturers": "/data/manufacturers/country/germany",
    "store_locations": "/data/global-store-locations/france/decathlon",
    "investors": "/data/investors/venture-capital-firms",
}


class ApiError(RuntimeError):
    pass


def call(path: str, params: dict, key: str | None = None) -> dict:
    url = f"{API}{path}?" + urllib.parse.urlencode({k: v for k, v in params.items() if v not in (None, "")})
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as reply:
            return json.load(reply)
    except urllib.error.HTTPError as error:
        body = error.read().decode(errors="replace")
        try:
            message = json.loads(body).get("error", {}).get("message") or body[:200]
        except (ValueError, AttributeError):
            message = body[:200]
        raise ApiError(f"HTTP {error.code} on {path}: {message}") from None


def search(query: str, limit: int = 10) -> list[dict]:
    """Ready lists that match a plain words query: title, page, rows and the price of the whole list."""
    return call("/v1/data/lists/search", {"q": query, "limit": limit})["lists"]


def sample(page: str) -> dict:
    """The 10 newest rows of one list, free and without a key."""
    return call("/v1/data/lists/sample", {"page": page})


def rows(page: str, key: str, max_cents: int, since: str = "", limit: int = 100) -> dict:
    """Rows by API: 5 cents a row the first time this account gets it, free after.

    max_cents=0 charges nothing and prices what waits (rows_waiting, new_rows_waiting, price_cents_all).
    Otherwise follows the cursor until max_cents is spent or the list ends."""
    params = {"page": page, "since": since, "limit": limit}
    if max_cents == 0:
        return call("/v1/data/lists/rows", {**params, "max_cents": 0}, key)
    out: dict = {"rows": [], "charged_rows": 0, "price_cents": 0}
    cursor = ""
    while out["price_cents"] < max_cents:
        try:
            reply = call("/v1/data/lists/rows", {**params, "max_cents": max_cents - out["price_cents"], "cursor": cursor}, key)
        except ApiError as error:
            if "HTTP 402" in str(error) and out["rows"]:  # the next page costs more than what is left
                break
            raise
        out.update(title=reply.get("title"), columns=reply.get("columns") or out.get("columns"))
        out["rows"] += [{k: v for k, v in r.items() if not k.startswith("_")} for r in reply.get("rows") or []]
        out["charged_rows"] += reply.get("charged_rows") or 0
        out["price_cents"] += reply.get("price_cents") or 0
        cursor = reply.get("next_cursor") or ""
        if not cursor:
            break
    return out


def save_csv(data: dict, name: str) -> Path:
    out = Path("samples")
    out.mkdir(exist_ok=True)
    path = out / f"{name}.csv"
    columns = data["columns"]
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        w.writeheader()
        w.writerows(data["rows"])
    return path


def _slug(page: str) -> str:
    return page.strip("/").replace("data/", "", 1).replace("/", "_")


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    try:
        if cmd == "search":
            for item in search(" ".join(args)):
                print(f"{item['rows']:>9,} rows  ${item['price_usd']:>9,.2f}  {item['title']}  https://specstream.ai{item['page']}")
        elif cmd == "sample":
            data = sample(args[0])
            path = save_csv(data, _slug(args[0]))
            print(f"{data['title']}: {data['total_rows']:,} rows, {len(data['rows'])} newest saved to {path}")
        elif cmd == "starter":
            for name, page in STARTER.items():
                data = sample(page)
                path = save_csv(data, name)
                print(f"{name:16} {data['title']}: {data['total_rows']:,} rows, whole list ${data['price_cents'] / 100:,.2f}; sample in {path}")
                print(f"{'':16} columns: {', '.join(data['columns'])}")
        elif cmd == "rows":
            key = os.environ.get("SPECSTREAM_API_KEY", "")
            if not key:
                print("Set SPECSTREAM_API_KEY. Create a key under Agents & API at https://specstream.ai/workspace", file=sys.stderr)
                return 2
            most = int(args[args.index("--max-cents") + 1]) if "--max-cents" in args else 0
            data = rows(args[0], key, most)
            if most == 0:
                print(json.dumps(data, indent=2))
                return 0
            print(f"{data.get('title')}: {len(data['rows'])} rows, {data['charged_rows']} charged, {data['price_cents']} cents spent")
            if data["rows"]:
                print(f"saved to {save_csv(data, _slug(args[0]) + '_rows')}")
        else:
            print(__doc__)
            return 2
    except ApiError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
