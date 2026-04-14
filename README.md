# AI Email Agent

An AI-powered Email Agent that automates email generation and sending using Python, designed for productivity and real-world communication tasks. 

## Key Features

- **Smart email generation** based on user-provided context
- **Tone control** (e.g., formal, casual, professional, friendly)
- **Automated follow-up emails** based on previous conversations or replies
- **Email preview & confirmation** before sending real emails
- **Logging system** to track sent and failed emails
- **Lightweight CLI** for efficient interaction and extreme ease of use

## Workflow

1. User provides context / intent.
2. AI generates an email draft via Google Gemini API.
3. User previews the draft on their terminal.
4. User confirms intent to send.
5. Email is sent securely using standard SMTP (such as Gmail).

## Prerequisites

- **Python 3.7+**
- **Google Gemini API Key** (Get yours from Google AI Studio)
- **Email App Password** (If using Gmail, generate an App Password in your Google Account Security Settings. Your regular login password won't work.)

## Installation & Setup

1. Clone or download the source code, then navigate to the project root:
   ```bash
   cd ai_email_agent
   ```
2. Install the required Python libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy the environment template and name it `.env`:
   ```bash
   cp .env.example .env
   # Or rename manually
   ```
4. Fill in your credentials inside the `.env` file!

## Usage

Simply run:
```bash
python main.py
```

The terminal will present an interactive menu allowing you to:
- **Draft a new email**
- **Draft a follow-up email**
- **View sent email logs**
- Exit the program

*Note: Without a proper `.env` filled in, the app will execute mock drafts and mock sending for safety and testing purposes.*
