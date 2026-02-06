from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class SectionHeader(QLabel):
    def __init__(self, text: str) -> None:
        super().__init__(text)
        self.setAlignment(Qt.AlignLeft)
        self.setStyleSheet("font-size: 20px; font-weight: 600; color: #f8fafc;")


class InfoCard(QWidget):
    def __init__(self, title: str, value: str, subtitle: str) -> None:
        super().__init__()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(4)

        title_label = QLabel(title)
        title_label.setStyleSheet("color: #94a3b8; font-size: 12px;")
        value_label = QLabel(value)
        value_label.setStyleSheet("font-size: 24px; font-weight: 600;")
        subtitle_label = QLabel(subtitle)
        subtitle_label.setStyleSheet("color: #64748b; font-size: 11px;")

        layout.addWidget(title_label)
        layout.addWidget(value_label)
        layout.addWidget(subtitle_label)

        self.setStyleSheet(
            """
            QWidget {
                background-color: #111827;
                border: 1px solid #1f2937;
                border-radius: 8px;
            }
            """
        )
