import os
import sys
from llm_agent import generate_email, generate_follow_up_email
from email_sender import send_email
from logger import log_email

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main_menu():
    while True:
        print("\n" + "="*40)
        print("AI Email Agent")
        print("="*40)
        print("1. Draft an Email")
        print("2. Draft a Follow-up Email")
        print("3. View Sent Emails Log")
        print("4. Clear Sent Emails Log")
        print("5. Exit")
        print("="*40)
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            draft_new_email()
        elif choice == '2':
            draft_follow_up()
        elif choice == '3':
            view_logs()
        elif choice == '4':
            clear_logs()
        elif choice == '5':
            print("Exiting AI Email Agent. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice, please try again.")

def handle_preview_and_send(generated_content: str):
    # Try to parse Subject from generated content
    lines = generated_content.split('\n')
    subject = "AI Generated Email"
    body = generated_content
    
    if lines and lines[0].lower().startswith("subject:"):
        subject = lines[0][8:].strip()
        # Remove the subject line from the body
        body = '\n'.join(lines[1:]).strip()
        
    print("\n" + "="*40)
    print("EMAIL PREVIEW")
    print("="*40)
    print(f"Subject: {subject}")
    print("-" * 40)
    print(body)
    print("="*40)
    
    confirm = input("\nDo you want to send this email? (y/n): ").strip().lower()
    if confirm == 'y':
        recipient_email = input("Enter recipient email address: ").strip()
        print("\nSending email...")
        success = send_email(recipient_email, subject, body)
        if success:
            print(f"Email successfully sent to {recipient_email}!")
            log_email(recipient_email, subject, "SUCCESS")
        else:
            print("Failed to send email. Check your SMTP credentials in .env file.")
            log_email(recipient_email, subject, "FAILURE")
    else:
        print("Email discarded.")

def draft_new_email():
    print("\n--- Draft a New Email ---")
    recipient_name = input("Recipient Name: ")
    sender_name = input("Your Name: ")
    context = input("Summarize what you want the email to say: ")
    tone = input("Choose a tone (e.g., Professional, Casual, Urgent, Friendly): ")
    
    print("\nGenerating email using AI...")
    generated_content = generate_email(context, tone, recipient_name, sender_name)
    
    if generated_content.startswith("Error"):
        print(f"Error: {generated_content}")
        return
        
    handle_preview_and_send(generated_content)

def draft_follow_up():
    print("\n--- Draft a Follow-up Email ---")
    print("Paste the original email/conversation below (type 'DONE' on a new line when finished):")
    
    original_lines = []
    while True:
        line = input()
        if line.strip().upper() == "DONE":
            break
        original_lines.append(line)
        
    original_email = "\n".join(original_lines)
    if not original_email.strip():
        print("Empty original email provided. Returning to menu.")
        return
        
    tone = input("Choose a tone for the follow-up (e.g., Polite, Persistent, Friendly): ")
    
    print("\nGenerating follow-up email using AI...")
    generated_content = generate_follow_up_email(original_email, tone)
    
    if generated_content.startswith("Error"):
        print(f"Error: {generated_content}")
        return
        
    handle_preview_and_send(generated_content)

def view_logs():
    print("\n--- Sent Emails Log ---")
    log_path = "sent_emails.log"
    if not os.path.exists(log_path):
        print("No log file found. You haven't sent any emails yet.")
        return
        
    with open(log_path, "r") as f:
        print("-" * 40)
        print(f.read().strip())
        print("-" * 40)
        
def clear_logs():
    import logging
    import shutil
    
    # 1. Clear sent_emails.log
    log_path = "sent_emails.log"
    log_cleared = False
    
    if os.path.exists(log_path):
        # Close the active logging file handlers to release the lock
        for handler in logging.root.handlers[:]:
            if isinstance(handler, logging.FileHandler):
                handler.close()
                logging.root.removeHandler(handler)
        try:
            os.remove(log_path)
            log_cleared = True
        except Exception as e:
            print(f"\nCould not clear log: {e}")
            
        # Re-initialize the logger
        logging.basicConfig(
            filename=log_path,
            level=logging.INFO,
            format="%(asctime)s - [%(levelname)s] - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            force=True
        )
        
    # 2. Clear drafts folder
    drafts_cleared = False
    if os.path.exists("drafts"):
        try:
            shutil.rmtree("drafts")
            drafts_cleared = True
        except Exception as e:
            print(f"\nCould not clear drafts: {e}")
            
    if log_cleared or drafts_cleared:
        print("\nSuccessfully cleared sent emails log and all mock drafts!")
    else:
        print("\nNothing to clear (No logs or drafts found).")

if __name__ == "__main__":
    try:
        clear_screen()
        main_menu()
    except KeyboardInterrupt:
        print("\nExiting. Goodbye!")
        sys.exit(0)
