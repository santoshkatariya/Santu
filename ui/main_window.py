from brain.command_router import CommandRouter
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QLineEdit,
    QPushButton,
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Create the command router
        self.router = CommandRouter()

        self.setWindowTitle("SANTU AI")
        self.resize(1000, 700)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()

        title = QLabel("🤖 SANTU AI")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
            padding:15px;
        """)

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)
        self.chat.append("👋 Welcome to SANTU AI")
        self.chat.append("Type a command below.\n")

        self.input = QLineEdit()
        self.input.setPlaceholderText("Ask SANTU anything...")

        self.button = QPushButton("Send")

        layout.addWidget(title)
        layout.addWidget(self.chat)
        layout.addWidget(self.input)
        layout.addWidget(self.button)

        central.setLayout(layout)

        self.button.clicked.connect(self.send_message)
        self.input.returnPressed.connect(self.send_message)

    def send_message(self):
        text = self.input.text().strip()

        if not text:
            return

        self.chat.append(f"🧑 You: {text}")

        response = self.router.process(text)

        self.chat.append(f"🤖 SANTU: {response}\n")

        self.input.clear()