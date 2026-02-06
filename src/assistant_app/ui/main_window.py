from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QTabWidget,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from assistant_app.ui.widgets import InfoCard, SectionHeader


class MainWindow(QMainWindow):
    """Main window with dashboard and control panels."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("ShopyStore AI Automation Assistant")
        self.setMinimumSize(1200, 800)
        self._build_ui()

    def _build_ui(self) -> None:
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        layout.addWidget(SectionHeader("AI Automation Control Panel"))

        tabs = QTabWidget()
        tabs.addTab(self._build_dashboard_tab(), "Dashboard")
        tabs.addTab(self._build_automation_tab(), "Automation")
        tabs.addTab(self._build_content_tab(), "Content")
        tabs.addTab(self._build_social_tab(), "Social")
        tabs.addTab(self._build_settings_tab(), "Settings")
        tabs.addTab(self._build_logs_tab(), "Logs")

        layout.addWidget(tabs)
        self.setCentralWidget(central_widget)

    def _build_dashboard_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)

        layout.addWidget(SectionHeader("System Overview"))
        metrics_layout = QHBoxLayout()
        metrics_layout.addWidget(InfoCard("Active Automations", "5", "Running tasks"))
        metrics_layout.addWidget(InfoCard("Queued Jobs", "12", "Pending actions"))
        metrics_layout.addWidget(InfoCard("Last Sync", "2 mins", "Email + social"))
        metrics_layout.addWidget(InfoCard("Compliance", "100%", "Human approvals"))
        layout.addLayout(metrics_layout)

        approvals = QGroupBox("Human-in-the-loop")
        approvals_layout = QVBoxLayout(approvals)
        approvals_layout.addWidget(
            QLabel(
                "Require approval before sending emails, publishing content, or executing high-impact tasks."
            )
        )
        approvals_layout.addWidget(QCheckBox("Require approval for outgoing emails"))
        approvals_layout.addWidget(QCheckBox("Require approval before posting to social"))
        approvals_layout.addWidget(QCheckBox("Pause automation outside business hours"))
        layout.addWidget(approvals)

        return widget

    def _build_automation_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)

        email_group = QGroupBox("Email Automation")
        email_layout = QVBoxLayout(email_group)
        email_layout.addWidget(QCheckBox("Enable Gmail monitoring"))
        email_layout.addWidget(QCheckBox("Enable Outlook monitoring"))
        email_layout.addWidget(QCheckBox("Auto-classify with AI"))
        email_layout.addWidget(QCheckBox("Require approval before sending replies"))
        email_layout.addWidget(QLabel("Approval rules"))
        email_layout.addWidget(QTextEdit("Example: Allow invoices under $200 without approval."))
        layout.addWidget(email_group)

        research_group = QGroupBox("Research & Trending Topics")
        research_layout = QVBoxLayout(research_group)
        research_layout.addWidget(QCheckBox("Enable web research summaries"))
        research_layout.addWidget(QCheckBox("Fetch trending topics daily"))
        research_layout.addWidget(QLabel("Topic sources"))
        sources = QLineEdit("Google Trends, Reddit, YouTube, News APIs")
        research_layout.addWidget(sources)
        layout.addWidget(research_group)

        return widget

    def _build_content_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)

        scripts_group = QGroupBox("Script & Video Generation")
        scripts_layout = QVBoxLayout(scripts_group)
        scripts_layout.addWidget(QCheckBox("Generate video scripts from topics"))
        scripts_layout.addWidget(QCheckBox("Enable text-to-video when API is available"))
        scripts_layout.addWidget(QCheckBox("Generate subtitles automatically"))
        scripts_layout.addWidget(QLabel("Preferred language"))
        scripts_layout.addWidget(QComboBox())
        layout.addWidget(scripts_group)

        montage_group = QGroupBox("Auto Editing & Montage")
        montage_layout = QVBoxLayout(montage_group)
        montage_layout.addWidget(QCheckBox("Auto add intro/outro"))
        montage_layout.addWidget(QCheckBox("Add background music"))
        montage_layout.addWidget(QCheckBox("Auto sync captions"))
        montage_layout.addWidget(QPushButton("Open Editing Templates"))
        layout.addWidget(montage_group)

        return widget

    def _build_social_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)

        connections_group = QGroupBox("Account Connections")
        connections_layout = QVBoxLayout(connections_group)
        connections_layout.addWidget(QCheckBox("YouTube"))
        connections_layout.addWidget(QCheckBox("TikTok"))
        connections_layout.addWidget(QCheckBox("Instagram"))
        connections_layout.addWidget(QCheckBox("Facebook"))
        connections_layout.addWidget(QPushButton("Connect Selected Accounts"))
        layout.addWidget(connections_group)

        schedule_group = QGroupBox("Scheduling & Approvals")
        schedule_layout = QVBoxLayout(schedule_group)
        schedule_layout.addWidget(QCheckBox("Enable scheduling"))
        schedule_layout.addWidget(QCheckBox("Require manual validation before posting"))
        schedule_layout.addWidget(QLabel("Default posting window"))
        schedule_layout.addWidget(QLineEdit("Weekdays 9:00 AM - 5:00 PM"))
        layout.addWidget(schedule_group)

        return widget

    def _build_settings_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)

        api_group = QGroupBox("API Key Management")
        api_layout = QVBoxLayout(api_group)
        api_layout.addWidget(QLabel("OpenAI / LLM key"))
        api_layout.addWidget(QLineEdit())
        api_layout.addWidget(QLabel("Video generation API key"))
        api_layout.addWidget(QLineEdit())
        api_layout.addWidget(QLabel("Email API key"))
        api_layout.addWidget(QLineEdit())
        api_layout.addWidget(QLabel("Social media API keys"))
        api_layout.addWidget(QTextEdit())
        api_layout.addWidget(QPushButton("Save Encrypted Vault"))
        layout.addWidget(api_group)

        ai_group = QGroupBox("AI Configuration")
        ai_layout = QVBoxLayout(ai_group)
        ai_layout.addWidget(QLabel("Model"))
        ai_layout.addWidget(QComboBox())
        ai_layout.addWidget(QLabel("Creativity level"))
        ai_layout.addWidget(QLineEdit("Balanced"))
        ai_layout.addWidget(QLabel("Output language"))
        ai_layout.addWidget(QComboBox())
        ai_layout.addWidget(QLabel("Prompt templates"))
        ai_layout.addWidget(QTextEdit("Editable prompt templates appear here."))
        layout.addWidget(ai_group)

        return widget

    def _build_logs_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(12)

        layout.addWidget(QLabel("Activity history"))
        logs = QTextEdit()
        logs.setReadOnly(True)
        logs.setPlainText("System ready. Waiting for tasks...")
        layout.addWidget(logs)

        return widget
