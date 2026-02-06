# ShopyStore AI Automation Assistant

A production-ready Windows desktop AI automation assistant with a modern GUI, modular architecture, encrypted secrets vault, and compliant automation workflows.

## Architecture Overview

**Layers & Responsibilities**

- **UI Layer (PySide6)**: `assistant_app/ui/` provides a modern dashboard and control panels for automation modules, configuration, and activity logs.
- **Core Layer**: `assistant_app/core/` handles application orchestration, configuration persistence, and dependency wiring.
- **Services Layer**: `assistant_app/services/` contains email automation, research, and trending topic services.
- **Content Pipeline**: `assistant_app/content/` encapsulates script generation, video production coordination, and subtitle generation.
- **Social Layer**: `assistant_app/social/` manages publishing workflows, approvals, and scheduling via official platform APIs.
- **Security Layer**: `assistant_app/security/` provides local encryption for API keys and tokens using PBKDF2 + Fernet.
- **Models**: `assistant_app/models/` centralizes structured configuration and data models.

**Security**

- All secrets are encrypted locally using a master password-derived key (PBKDF2 + Fernet).
- Encrypted vault and salts are stored under the user profile (`%USERPROFILE%/.shopy_assistant/`).

**Compliance & Safety**

- Human-in-the-loop controls are built into the UI for email replies and social publishing approvals.
- Automation modules are designed to respect official APIs, rate limits, and platform policies.

## UI Wireframe Description

**Dashboard**
- KPI cards for automation status, queue depth, last sync, and compliance.
- Human-in-the-loop toggles for email and social approvals.

**Automation**
- Email automation module (Gmail/Outlook toggles, classification, approval rules).
- Research and trending sources configuration.

**Content**
- Script generation, text-to-video toggles, subtitle language selection.
- Montage settings (intro/outro, music, captions).

**Social**
- Account connections for YouTube, TikTok, Instagram, Facebook.
- Scheduling options and manual validation requirements.

**Settings**
- API key management with encrypted vault storage.
- AI model selection, creativity level, output language, and editable prompts.

**Logs**
- Central activity history and operational logs.

## Installation (Windows 10/11)

1. **Install Python 3.10+**
   - Download from <https://www.python.org/downloads/windows/>
2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application**
   ```bash
   python -m assistant_app.main
   ```

## Production Build Notes

- Package with `PyInstaller` or `Nuitka` for Windows distribution.
- Integrate OAuth flows and official platform SDKs in `services/` and `social/` modules.
- Configure secure Windows Credential Manager storage if required by enterprise policies.

## Project Structure

```
src/assistant_app/
  core/
  ui/
  services/
  content/
  social/
  security/
  models/
  utils/
```
