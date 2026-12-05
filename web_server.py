import argparse
import json
from dataclasses import asdict
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from trophies_repository import TrophiesRepository
from trophy import Trophy


WEB_DIRECTORY = Path(__file__).parent / "web"


class TrophyRequestHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, directory=None, repository=None, **kwargs):
        self.repository = repository or TrophiesRepository()
        super().__init__(*args, directory=str(directory or WEB_DIRECTORY), **kwargs)

    def do_GET(self) -> None:
        path = urlsplit(self.path).path
        if path == "/api/trophies":
            self._get_trophies()
        elif path.startswith("/api/"):
            self._send_json({"error": "Not found"}, 404)
        else:
            super().do_GET()

    def do_POST(self) -> None:
        if urlsplit(self.path).path != "/api/trophies":
            self._send_json({"error": "Not found"}, 404)
            return

        try:
            trophy = self._read_trophy()
            trophy.validate()
            self._send_json(asdict(self.repository.add(trophy)), 201)
        except ValueError as error:
            self._send_json({"error": str(error)}, 400)

    def do_PUT(self) -> None:
        trophy_id = self._trophy_id()
        if trophy_id is None:
            return

        try:
            trophy = self._read_trophy(trophy_id)
            trophy.validate()
            updated = self.repository.update(trophy_id, trophy)
            self._send_json(asdict(updated))
        except ValueError as error:
            self._send_json({"error": str(error)}, 400)
        except KeyError as error:
            self._send_json({"error": error.args[0]}, 404)

    def do_DELETE(self) -> None:
        trophy_id = self._trophy_id()
        if trophy_id is None:
            return

        try:
            removed = self.repository.remove(trophy_id)
            self._send_json(asdict(removed))
        except KeyError as error:
            self._send_json({"error": error.args[0]}, 404)

    def _get_trophies(self) -> None:
        query = parse_qs(urlsplit(self.path).query)
        try:
            year_values = query.get("year")
            year = int(year_values[0]) if year_values and year_values[0] else None
        except ValueError:
            self._send_json({"error": "Year must be a whole number."}, 400)
            return

        sort = query.get("sort", [""])[0]
        trophies = self.repository.get(
            year=year,
            sort_by_competition=sort == "competition",
            sort_by_year=sort == "year",
        )
        self._send_json([asdict(trophy) for trophy in trophies])

    def _read_trophy(self, trophy_id: int = 0) -> Trophy:
        try:
            content_length = int(self.headers.get("Content-Length", "0"))
        except ValueError as error:
            raise ValueError("Invalid request body.") from error

        if content_length <= 0 or content_length > 16_384:
            raise ValueError("Request body must be valid JSON under 16 KB.")

        try:
            payload = json.loads(self.rfile.read(content_length))
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise ValueError("Request body must be valid JSON.") from error

        if not isinstance(payload, dict):
            raise ValueError("Request body must be a JSON object.")

        competition = payload.get("competition")
        year = payload.get("year")
        if not isinstance(competition, str) or type(year) is not int:
            raise ValueError("Competition must be text and year must be a whole number.")

        return Trophy(trophy_id, competition, year)

    def _trophy_id(self) -> int | None:
        path = urlsplit(self.path).path
        prefix = "/api/trophies/"
        value = path[len(prefix):] if path.startswith(prefix) else ""
        try:
            if not value or "/" in value:
                raise ValueError
            return int(value)
        except ValueError:
            self._send_json({"error": "Invalid trophy ID."}, 400)
            return None

    def _send_json(self, payload: object, status: int = 200) -> None:
        encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(encoded)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Trophy Manager web app.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    repository = TrophiesRepository()
    handler = partial(
        TrophyRequestHandler,
        directory=WEB_DIRECTORY,
        repository=repository,
    )
    server = ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Trophy Manager is running at http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Trophy Manager.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
