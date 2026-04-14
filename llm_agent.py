import os
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure the Gemini API
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def generate_email(context: str, tone: str, recipient_name: str, sender_name: str) -> str:
    """Generates an email based on context and tone."""
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        return "[MOCK EMAIL] Please provide a valid GEMINI_API_KEY in the .env file to generate real emails.\n\n" \
               f"Subject: Regarding {context[:20]}...\n\n" \
               f"Dear {recipient_name},\n\n" \
               f"This is a {tone.lower()} mock email generated because no valid API key was found.\n" \
               f"Context provided: {context}\n\n" \
               f"Best regards,\n{sender_name}"

    prompt = (f"Write an email for the following context:\n{context}\n\n"
              f"Tone: {tone}\n"
              f"Recipient Name: {recipient_name}\n"
              f"Sender Name: {sender_name}\n\n"
              f"Please provide ONLY the email content. Ensure the first line is the subject line formatted EXACTLY as 'Subject: <subject>'. "
              f"Do not include any placeholders indicating user input is needed.")
    
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error generating email: {e}"

def generate_follow_up_email(original_email: str, tone: str) -> str:
    """Generates a follow-up email based on an original communication."""
    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        return f"Subject: Follow up\n\n[MOCK FOLLOW-UP] Following up on the previous email. (Set GEMINI_API_KEY in .env for real responses.)"
        
    prompt = (f"Write a {tone} follow-up email based on the following previous communication:\n"
              f"--- Original Communication ---\n{original_email}\n--------------------------\n\n"
              f"Please provide ONLY the relevant follow up email. Ensure the first line is the subject line formatted EXACTLY as 'Subject: <subject>'.")
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error generating follow-up email: {e}"
