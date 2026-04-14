import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

def send_email(to_email: str, subject: str, body: str) -> bool:
    """Sends an email using SMTP. Returns True if successful, False otherwise."""
    sender_email = os.getenv("SENDER_EMAIL")
    sender_password = os.getenv("SENDER_PASSWORD")
    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))

    if not sender_email or not sender_password or sender_email == "your_email@gmail.com":
        print("\n" + "="*60)
        print("             📥 HERE IS YOUR EMAIL")
        print("       Just copy and paste it into your email!")
        print("="*60)
        print(f"To:      {to_email}")
        print(f"Subject: {subject}")
        print("-" * 60)
        print(body)
        print("="*60 + "\n")
        
        # Save as a Mock Draft File
        import time
        if not os.path.exists("drafts"):
            os.makedirs("drafts")
        timestamp = time.strftime("%Y%m%d-%H%M%S")
        filename = f"drafts/email_{timestamp}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"To: {to_email}\nSubject: {subject}\n\n{body}")
        print(f"[Mock Action completed] Email successfully saved to: {filename}")
        
        return True

    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = to_email
        msg['Subject'] = subject

        # Attach body
        msg.attach(MIMEText(body, 'plain'))

        # Set up SMTP server
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(sender_email, sender_password)
        
        # Send
        text = msg.as_string()
        server.sendmail(sender_email, to_email, text)
        server.quit()
        return True
    except Exception as e:
        print(f"SMTP Error: {e}")
        return False
