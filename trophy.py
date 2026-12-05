from dataclasses import dataclass


@dataclass
class Trophy:
    id: int
    competition: str | None
    year: int

    def validate_competition(self) -> None:
        if self.competition is None:
            raise ValueError("Competition name cannot be null")
        if len(self.competition) < 3:
            raise ValueError("Competition name needs to be at least 3 characters long")

    def validate_year(self) -> None:
        if not 1970 <= self.year <= 2024:
            raise ValueError("Year is invalid")

    def validate(self) -> None:
        self.validate_competition()
        self.validate_year()

    def __str__(self) -> str:
        return f"Trophy Id: {self.id}, Competition: {self.competition}, Year: {self.year}"
