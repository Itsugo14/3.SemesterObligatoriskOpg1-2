# Trophy Manager

A small Python application for managing trophies, available as both a console
program and a JavaScript-powered web interface. The server uses only the
Python standard library.

## Requirements

- Python 3.10 or later
- For VS Code debugging, the Microsoft Python extension

## Run the application

From the project root, run:

```powershell
python main.py
```

In VS Code, open the project folder, select a Python interpreter with
**Python: Select Interpreter**, then start **Python: Run trophies app** from
**Run and Debug**.

## Run the web interface

Start the local web server from the project root:

```powershell
python web_server.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in a browser. In VS Code,
you can start **Python: Run trophy web app** from **Run and Debug** or use
**Terminal > Run Task > run web**. Stop the server with `Ctrl+C`.

The web interface supports searching, filtering by year, sorting, and adding,
editing, and removing trophies. It communicates with a local JSON API served
by the Python application. The app binds to `127.0.0.1` by default; use
`python web_server.py --host 127.0.0.1 --port 8000` to choose another port.

## Features

Use the menu to:

1. List all trophies
2. Filter trophies by year
3. Sort by competition
4. Sort by year
5. Find a trophy by ID
6. Add a trophy
7. Update a trophy
8. Remove a trophy

Competition names must contain at least three characters. Years must be
between 1970 and 2024, inclusive. The app starts with five sample trophies.
Data is stored in memory, so changes are lost when the application exits or
the web server restarts.

## Run the tests

Run the test suite from the project root:

```powershell
python -m unittest discover -s tests -v
```

In VS Code, use **Terminal > Run Task > test**.

## Project layout

- `main.py` — interactive console menu
- `web_server.py` — local web server and JSON API
- `web/` — JavaScript interface and styles
- `trophy.py` — trophy model and validation
- `trophies_repository.py` — in-memory filtering and CRUD operations
- `tests/test_trophies.py` — unit tests
- `tests/test_web_api.py` — web API tests
- `.vscode/` — VS Code run, build, and test configurations
