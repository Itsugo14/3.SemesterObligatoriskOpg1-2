from trophy import Trophy
from trophies_repository import TrophiesRepository


def main() -> None:
    repository = TrophiesRepository()

    while True:
        print(
            "\nTrophies\n"
            "========\n"
            "1. List trophies\n"
            "2. Filter trophies by year\n"
            "3. Sort trophies by competition\n"
            "4. Sort trophies by year\n"
            "5. Find trophy by ID\n"
            "6. Add trophy\n"
            "7. Update trophy\n"
            "8. Remove trophy\n"
            "0. Exit"
        )

        try:
            option = input("\nChoose an option: ").strip()
        except EOFError:
            return

        try:
            if option == "0":
                return
            if option == "1":
                _print_trophies(repository.get())
            elif option == "2":
                year = _read_int("Year: ")
                _print_trophies(repository.get(year=year))
            elif option == "3":
                _print_trophies(repository.get(sort_by_competition=True))
            elif option == "4":
                _print_trophies(repository.get(sort_by_year=True))
            elif option == "5":
                print(repository.get_by_id(_read_int("Trophy ID: ")))
            elif option == "6":
                trophy = _read_trophy()
                trophy.validate()
                print(f"Added: {repository.add(trophy)}")
            elif option == "7":
                trophy_id = _read_int("Trophy ID to update: ")
                trophy = _read_trophy(trophy_id)
                trophy.validate()
                print(f"Updated: {repository.update(trophy_id, trophy)}")
            elif option == "8":
                print(f"Removed: {repository.remove(_read_int('Trophy ID to remove: '))}")
            else:
                print("Unknown option.")
        except EOFError:
            return
        except (ValueError, KeyError) as error:
            message = error.args[0] if isinstance(error, KeyError) else str(error)
            print(f"Error: {message}")

        try:
            input("\nPress Enter to continue...")
        except EOFError:
            return


def _read_int(prompt: str) -> int:
    value = input(prompt).strip()
    try:
        return int(value)
    except ValueError as error:
        raise ValueError("Please enter a valid number.") from error


def _read_trophy(trophy_id: int = 0) -> Trophy:
    competition = input("Competition: ")
    year = _read_int("Year: ")
    return Trophy(trophy_id, competition, year)


def _print_trophies(trophies: list[Trophy]) -> None:
    if not trophies:
        print("No trophies found.")
        return
    for trophy in trophies:
        print(trophy)


if __name__ == "__main__":
    main()
