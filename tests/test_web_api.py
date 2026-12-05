import json
import threading
import unittest
from functools import partial
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from trophies_repository import TrophiesRepository
from web_server import TrophyRequestHandler, WEB_DIRECTORY


class QuietTrophyRequestHandler(TrophyRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        pass


class TrophyWebApiTests(unittest.TestCase):
    def setUp(self) -> None:
        handler = partial(
            QuietTrophyRequestHandler,
            directory=WEB_DIRECTORY,
            repository=TrophiesRepository(),
        )
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base_url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def request(self, path: str, method: str = "GET", payload: object = None):
        body = json.dumps(payload).encode("utf-8") if payload is not None else None
        request = Request(self.base_url + path, data=body, method=method)
        if body is not None:
            request.add_header("Content-Type", "application/json")
        try:
            with urlopen(request) as response:
                return response.status, json.loads(response.read())
        except HTTPError as error:
            return error.code, json.loads(error.read())

    def test_serves_interface_and_trophy_collection(self) -> None:
        with urlopen(self.base_url) as response:
            page = response.read().decode("utf-8")
        self.assertIn("Trophy cabinet", page)

        status, trophies = self.request("/api/trophies?sort=year")
        self.assertEqual(200, status)
        self.assertEqual(5, len(trophies))
        self.assertEqual(
            sorted(trophy["year"] for trophy in trophies),
            [trophy["year"] for trophy in trophies],
        )

    def test_create_update_delete_and_validate_trophies(self) -> None:
        status, error = self.request(
            "/api/trophies",
            "POST",
            {"competition": "Cup", "year": 2025},
        )
        self.assertEqual(400, status)
        self.assertIn("Year", error["error"])

        status, trophy = self.request(
            "/api/trophies",
            "POST",
            {"competition": "Chess", "year": 2024},
        )
        self.assertEqual(201, status)
        self.assertEqual(6, trophy["id"])

        status, updated = self.request(
            f"/api/trophies/{trophy['id']}",
            "PUT",
            {"competition": "Updated chess", "year": 2020},
        )
        self.assertEqual(200, status)
        self.assertEqual("Updated chess", updated["competition"])

        status, removed = self.request(
            f"/api/trophies/{trophy['id']}",
            "DELETE",
        )
        self.assertEqual(200, status)
        self.assertEqual(trophy["id"], removed["id"])

        status, error = self.request("/api/trophies/999", "DELETE")
        self.assertEqual(404, status)
        self.assertIn("not be found", error["error"])
