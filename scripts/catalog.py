"""Read current Giky API model schemas and prices from its public catalog."""

import argparse
import json
import sys
from urllib.error import URLError
from urllib.request import Request, urlopen

CATALOG = "https://gikyapi.com/api/catalog"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", help="Exact Giky API model slug.")
    parser.add_argument("--kind", choices=["image", "video"])
    parser.add_argument("--operation", help="Exact operation, such as image-to-video.")
    args = parser.parse_args()

    try:
        request = Request(CATALOG, headers={"Accept": "application/json", "User-Agent": "GikyAPI-Creative-Planner/0.1"})
        with urlopen(request, timeout=15) as response:
            catalog = json.load(response)
    except (URLError, TimeoutError, ValueError) as error:
        print(f"Unable to read the live catalog: {error}", file=sys.stderr)
        return 1

    models = [
        model for model in catalog["models"]
        if (args.model is None or model["slug"] == args.model)
        and (args.kind is None or model["kind"] == args.kind)
        and (args.operation is None or args.operation in model["capabilities"])
    ]

    if not models:
        print("No public catalog model matched those filters.", file=sys.stderr)
        return 2

    output = {"source": CATALOG, "currency": catalog["currency"], "models": models}
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
