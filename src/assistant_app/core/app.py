from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication

from assistant_app.ui.main_window import MainWindow
from assistant_app.utils.logging import configure_logging


class AssistantApplication(MainWindow):
    """Main application window for the AI automation assistant."""

    def __init__(self) -> None:
        configure_logging()
        super().__init__()
        self._apply_theme()

    def _apply_theme(self) -> None:
        QApplication.setFont(QFont("Segoe UI", 10))
        self.setStyleSheet(
            """
            QMainWindow {
                background-color: #0f172a;
            }
            QLabel, QPushButton, QLineEdit, QTextEdit, QComboBox, QCheckBox {
                color: #e2e8f0;
                font-size: 13px;
            }
            QTabWidget::pane {
                border: 1px solid #1e293b;
                background: #111827;
            }
            QTabBar::tab {
                background: #1e293b;
                padding: 8px 16px;
                margin-right: 4px;
                border-radius: 6px;
            }
            QTabBar::tab:selected {
                background: #2563eb;
            }
            QGroupBox {
                border: 1px solid #1f2937;
                border-radius: 8px;
                margin-top: 12px;
                padding: 12px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 6px;
            }
            QPushButton {
                background-color: #2563eb;
                border-radius: 6px;
                padding: 6px 12px;
            }
            QPushButton::hover {
                background-color: #3b82f6;
            }
            QLineEdit, QTextEdit, QComboBox {
                background-color: #0b1120;
                border: 1px solid #1f2937;
                border-radius: 6px;
                padding: 6px;
            }
            """
        )
