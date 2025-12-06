import sys
from vote_controller import *

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VoteWindow()
    window.show()
    sys.exit(app.exec())