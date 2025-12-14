from typing import Dict


class Candidate:
    """
    Represents a voting candidate.
    """

    def __init__(self, name: str) -> None:
        self._name: str = name
        self._votes: int = 0

    @property
    def name(self) -> str:
        return self._name

    @property
    def votes(self) -> int:
        return self._votes

    def add_vote(self) -> None:
        """Increment vote count."""
        self._votes += 1


class Election:
    """
    Handles election logic and candidate management.
    """

    def __init__(self) -> None:
        self._candidates: Dict[int, Candidate] = {
            1: Candidate("Isabella"),
            2: Candidate("Genji"),
            3: Candidate("Hannah")
        }

    def vote(self, candidate_id: int) -> None:
        """
        Records a vote for a candidate.
        """
        if candidate_id not in self._candidates:
            raise ValueError("Invalid candidate ID")
        self._candidates[candidate_id].add_vote()

    def results(self) -> Dict[str, int]:
        """
        Returns election results.
        """
        return {candidate.name: candidate.votes for candidate in self._candidates.values()}
