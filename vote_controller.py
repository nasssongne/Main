from PyQt6.QtWidgets import *
from vote_view import *
import csv
import os

class VoteWindow(QMainWindow):
    def __init__(self):
        """Initialise the voting application."""""
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        #Make the background gray color.
        self.setStyleSheet("background-color: #F2F2F2;")

        # Add some color on the submit button
        self.ui.submitButton.setStyleSheet("""
            QPushButton {
                background-color: #0A3D62;
                color: white;
                border-radius: 6px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #9B5FCC;
            }
        """)

        # Add some color on the exit button
        self.ui.exitButton.setStyleSheet("""
            QPushButton {
                background-color: #D9534F;  
                color: white;
                border-radius: 6px;
                padding: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #C9302C;  
            }
        """)
        self.votes = {}

        # Connect buttons
        self.ui.submitButton.clicked.connect(self.record_vote)
        self.ui.exitButton.clicked.connect(self.close)

    def record_vote(self):
        """Recording the vote submission with the conditions."""
        voter_id = self.ui.idInput.text().strip()

        # Invalid ID
        if len(voter_id) != 6 or not voter_id.isdigit():
            self.set_status("Invalid ID — Enter a 6-digit number", "red")
            return

        # Vote already recorded, not allowed multiple votes
        if voter_id in self.votes:
            self.set_status("Already Voted", "purple")
            return

        # Determine candidate
        if self.ui.radioJohn.isChecked():
            vote = "John"
        elif self.ui.radioJane.isChecked():
            vote = "Jane"
        elif self.ui.radioNeutral.isChecked():
            vote = "Neutral"
        else:
            self.set_status("Please choose a candidate", "red")
            return

        # Save vote
        self.votes[voter_id] = vote
        self.save_csv(voter_id, vote)

        # Recorded of the vote following the condition
        self.set_status("Vote Recorded. Thank you!", "green")

    def set_status(self, text, color):
        """Updates the label inside the window."""
        self.ui.statusLabel.setText(text)
        self.ui.statusLabel.setStyleSheet(f"color: {color}; font-size: 16px;")

    def save_csv(self, voter_id, vote):
        """"Save the vote in the csv file."""""
        file_exists = os.path.isfile("results.csv")

        with open("results.csv", "a", newline="") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["Voter ID", "Candidate"])
            writer.writerow([voter_id, vote])