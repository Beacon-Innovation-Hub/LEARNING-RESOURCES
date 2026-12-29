"""Bounded local readiness and API probes; never contact external systems."""
import argparse
import json
import time
from urllib.error import HTTPError
from urllib.request import urlopen


def fetch(port, path):
    try:
        with urlopen(f"http://127.0.0.1:{port}{path}", timeout=6) as response:
            return response.status, json.load(response)
    except HTTPError as error:
        with error:
            return error.code, json.load(error)


def require_equal(actual, expected):
    if actual != expected:
        raise ValueError("Unexpected response contract")


def verify(port, mode):
    require_equal(fetch(port, "/health/live/"), (200, {"status": "alive"}))
    if mode == "unready":
        require_equal(fetch(port, "/health/ready/"), (503, {"status": "not_ready"}))
        require_equal(
            fetch(port, "/api/v1/items/"), (503, {"detail": "Service temporarily unavailable"})
        )
        return
    require_equal(fetch(port, "/health/ready/"), (200, {"status": "ready"}))
    require_equal(fetch(port, "/api/v1/items/"), (200, {
        "items": [
            {"sku": "DEMO-01", "name": "Notebook", "stock": 12},
            {"sku": "DEMO-02", "name": "Cable", "stock": 8},
            {"sku": "DEMO-03", "name": "Pencil", "stock": 20},
        ],
        "count": 3,
    }))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=18080)
    parser.add_argument("--mode", choices=["healthy", "unready"], default="healthy")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be valid")
    for _ in range(30):
        try:
            verify(args.port, args.mode)
        except (OSError, ValueError):
            time.sleep(1)
        else:
            print(f"DeployLab {args.mode} HTTP contract verified")
            return
    raise SystemExit(f"DeployLab did not reach expected {args.mode} state")


if __name__ == "__main__":
    main()
