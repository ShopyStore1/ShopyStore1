import sys

from PySide6.QtWidgets import QApplication

from assistant_app.core.app import AssistantApplication


def main() -> int:
    app = QApplication(sys.argv)
    assistant = AssistantApplication()
    assistant.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
