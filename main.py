import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow


def load_stylesheet(app):
    try:
        with open("assets/style.qss", "r", encoding="utf-8") as file:
            app.setStyleSheet(file.read())
    except FileNotFoundError:
        print("Stylesheet not found.")


def main():
    app = QApplication(sys.argv)

    load_stylesheet(app)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()