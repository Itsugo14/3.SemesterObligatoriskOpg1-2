# Trophy Manager

A small, menu-driven Python console application for managing trophies. The
project uses only the Python standard library.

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
**Run and Debug**. You can also use **Terminal > Run Task > run**.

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
Data is stored in memory, so changes are lost when the application exits.

## Run the tests

Run the test suite from the project root:

```powershell
python -m unittest discover -s tests -v
```

In VS Code, use **Terminal > Run Task > test**.

## Project layout

- `main.py` — interactive console menu
- `trophy.py` — trophy model and validation
- `trophies_repository.py` — in-memory filtering and CRUD operations
- `tests/test_trophies.py` — unit tests
- `.vscode/` — VS Code run, build, and test configurations
