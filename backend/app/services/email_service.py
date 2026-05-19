import smtplib
from email.mime.text import MIMEText


class EmailService:

    def __init__(self):
        self.sender_email = "helpitapp2020@gmail.com"
        self.password = "NAPsacks22BBS"  # NOT normal password

    def send_email(self, to_email, subject, body):

        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = self.sender_email
        msg["To"] = to_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(self.sender_email, self.password)
            server.sendmail(self.sender_email, to_email, msg.as_string())