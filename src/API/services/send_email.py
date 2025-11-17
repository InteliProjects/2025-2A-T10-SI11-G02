import os, ssl, smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
load_dotenv()

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465  # SSL
FROM = os.getenv("FROM_GOOGLE") 
APP_PASSWORD = os.getenv("PASSWORD")

def send_email(to, subject, body):
    try:
        # Verifica se as variáveis de ambiente estão configuradas
        if not FROM or not APP_PASSWORD:
            print(f"Email configuration missing - FROM: {FROM is not None}, PASSWORD: {APP_PASSWORD is not None}")
            return False
            
        msg = EmailMessage()
        msg.set_content(body, subtype='html')
        msg['Subject'] = subject
        msg['From'] = FROM
        msg['To'] = ", ".join(to) if isinstance(to, list) else to

        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
            server.login(FROM, APP_PASSWORD)
            server.send_message(msg)
        print(f"Email sent successfully to {to}")
        return True
    except Exception as e:
        print(f"Failed to send email to {to}: {e}")
        print(f"Error type: {type(e).__name__}")
        return False