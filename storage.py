import csv
from typing import Dict


class VoteStorage:
    """
    Manages saving voting results to a CSV file.
    """

    def __init__(self, filename: str) -> None:
        self._filename: str = filename

    def save(self, results: Dict[str, int]) -> None:
        """
        Saves voting results to a CSV file.
        """
        try:
            with open(self._filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Candidate", "Votes"])
                for name, votes in results.items():
                    writer.writerow([name, votes])
        except OSError as error:
            raise RuntimeError("Error saving vote data") from error
