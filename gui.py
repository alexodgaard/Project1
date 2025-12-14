from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QRadioButton,
    QMessageBox
)

from models import Election
from storage import VoteStorage


class VotingWindow(QWidget):
    """
    Main GUI window for the voting application.
    """

    def __init__(self) -> None:
        super().__init__()
        self._election: Election = Election()
        self._storage: VoteStorage = VoteStorage("votes.csv")
        self._initialize_ui()

    def _initialize_ui(self) -> None:
        """Initializes the GUI layout and widgets."""
        self.setWindowTitle("Voting System")
        self.setFixedSize(300, 250)

        self.label = QLabel("Select a candidate:")

        self.radio_isabella = QRadioButton("Isabella")
        self.radio_genji = QRadioButton("Genji")
        self.radio_hannah = QRadioButton("Hannah")

        self.vote_button = QPushButton("Vote")
        self.exit_button = QPushButton("Exit")

        self.vote_button.clicked.connect(self._handle_vote)
        self.exit_button.clicked.connect(self._handle_exit)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.radio_isabella)
        layout.addWidget(self.radio_genji)
        layout.addWidget(self.radio_hannah)
        layout.addWidget(self.vote_button)
        layout.addWidget(self.exit_button)

        self.setLayout(layout)

    def _handle_vote(self) -> None:
        """Processes a vote selection."""
        try:
            if self.radio_isabella.isChecked():
                self._election.vote(1)
            elif self.radio_genji.isChecked():
                self._election.vote(2)
            elif self.radio_hannah.isChecked():
                self._election.vote(3)
            else:
                QMessageBox.warning(self, "Input Error", "Please select a candidate.")
                return

            QMessageBox.information(self, "Success", "Vote recorded successfully.")
        except ValueError as error:
            QMessageBox.critical(self, "Error", str(error))

    def _handle_exit(self) -> None:
        """Saves results and exits the application."""
        try:
            self._storage.save(self._election.results())
        except RuntimeError as error:
            QMessageBox.critical(self, "Error", str(error))
        self.close()
