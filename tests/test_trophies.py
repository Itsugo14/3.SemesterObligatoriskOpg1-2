import unittest

from trophy import Trophy
from trophies_repository import TrophiesRepository


class TrophyTests(unittest.TestCase):
    def test_validate_accepts_boundary_years(self) -> None:
        Trophy(1, "Cup", 1970).validate()
        Trophy(2, "Cup", 2024).validate()

    def test_validate_rejects_missing_or_short_competition(self) -> None:
        for competition in (None, "Fo"):
            with self.subTest(competition=competition):
                with self.assertRaises(ValueError):
                    Trophy(1, competition, 2000).validate_competition()

    def test_validate_rejects_year_outside_allowed_range(self) -> None:
        for year in (1969, 2025):
            with self.subTest(year=year):
                with self.assertRaises(ValueError):
                    Trophy(1, "Cup", year).validate_year()


class TrophiesRepositoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = TrophiesRepository()

    def test_get_filters_sorts_and_returns_copies(self) -> None:
        self.assertEqual(5, len(self.repository.get()))
        self.assertEqual([1999], [t.year for t in self.repository.get(year=1999)])

        competition_sorted = self.repository.get(sort_by_competition=True)
        self.assertEqual(
            sorted(t.competition.casefold() for t in competition_sorted),
            [t.competition.casefold() for t in competition_sorted],
        )

        sorted_trophies = self.repository.get(sort_by_year=True)
        self.assertEqual(
            sorted(t.year for t in sorted_trophies),
            [t.year for t in sorted_trophies],
        )

        sorted_trophies[0].competition = "Changed"
        self.assertNotEqual("Changed", self.repository.get()[0].competition)

    def test_add_update_remove_and_missing_ids(self) -> None:
        added = self.repository.add(Trophy(0, "Roning", 2002))
        self.assertEqual(6, added.id)

        updated = self.repository.update(added.id, Trophy(0, "Updated", 2003))
        self.assertEqual(("Updated", 2003), (updated.competition, updated.year))

        removed = self.repository.remove(added.id)
        self.assertEqual(added.id, removed.id)

        with self.assertRaises(KeyError):
            self.repository.get_by_id(added.id)
        with self.assertRaises(KeyError):
            self.repository.remove(999)


if __name__ == "__main__":
    unittest.main()
