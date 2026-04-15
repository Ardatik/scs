import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()


class SendMail:
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 465
    SENDER_EMAIL = "student.com.service@gmail.com"
    SENDER_PASSWORD = os.getenv("MAIL_APP_PASSWORD")

    async def send_mail(self, recipient_email, msg):
        try:
            with smtplib.SMTP_SSL(self.SMTP_SERVER, self.SMTP_PORT) as server:
                server.login(self.SENDER_EMAIL, self.SENDER_PASSWORD)
                server.sendmail(self.SENDER_EMAIL, recipient_email, msg.as_string())
                return None
        except Exception as e:
            return e

    async def create_message_code_verify(self, recipient_email, code):
        msg = MIMEMultipart()
        msg["From"] = self.SENDER_EMAIL
        msg["To"] = recipient_email
        msg["Subject"] = "Код подтверждения"

        html_body = f"""
        <h2>Ваш код подтверждения</h2>
        <p>Добрый день! Ваш код подтверждения: {code}.</p> 
        <p>С уважением, <br> <i>SCS</i></p>
        """
        msg.attach(MIMEText(html_body, "html", "utf-8"))
        return msg
