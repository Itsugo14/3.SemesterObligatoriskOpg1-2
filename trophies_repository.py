from dataclasses import replace

from trophy import Trophy


class TrophiesRepository:
    def __init__(self) -> None:
        self._trophies = [
            Trophy(1, "Fodbold", 1999),
            Trophy(2, "Badminton", 2002),
            Trophy(3, "Svømning", 2020),
            Trophy(4, "Længdespring", 1976),
            Trophy(5, "HotdogSpisning", 1987),
        ]
        self._next_id = 6

    def get(
        self,
        year: int | None = None,
        sort_by_competition: bool = False,
        sort_by_year: bool = False,
    ) -> list[Trophy]:
        trophies = [replace(trophy) for trophy in self._trophies]

        if year is not None:
            trophies = [trophy for trophy in trophies if trophy.year == year]

        if sort_by_competition:
            trophies.sort(key=lambda trophy: (trophy.competition or "").casefold())
        elif sort_by_year:
            trophies.sort(key=lambda trophy: trophy.year)

        return trophies

    def get_by_id(self, trophy_id: int) -> Trophy:
        trophy = self._find(trophy_id)
        return replace(trophy)

    def add(self, trophy: Trophy) -> Trophy:
        added = replace(trophy, id=self._next_id)
        self._next_id += 1
        self._trophies.append(added)
        return replace(added)

    def remove(self, trophy_id: int) -> Trophy:
        trophy = self._find(trophy_id)
        self._trophies.remove(trophy)
        return replace(trophy)

    def update(self, trophy_id: int, new_values: Trophy) -> Trophy:
        trophy = self._find(trophy_id)
        trophy.competition = new_values.competition
        trophy.year = new_values.year
        return replace(trophy)

    def _find(self, trophy_id: int) -> Trophy:
        for trophy in self._trophies:
            if trophy.id == trophy_id:
                return trophy
        raise KeyError("The given Trophy Id could not be found")
