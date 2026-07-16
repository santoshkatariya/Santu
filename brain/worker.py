from PySide6.QtCore import QObject, Signal, Slot

from brain.ai_engine import AIEngine


class AIWorker(QObject):
    finished = Signal(str)

    @Slot(str)
    def run(self, prompt):
        ai = AIEngine()
        response = ai.ask(prompt)
        self.finished.emit(response)