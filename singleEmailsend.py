#import required libraires
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os

#configuration
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "smitrajurkar1@gmail.com"
SENDER_PASSKEY = "bqyf jwis zbng yucq"


#create single email function
def single_email_send(to_email:str,subject:str,body:str):
    msg=MIMEMultipart() 
    msg['To'] = to_email
    msg['Subject'] = subject
    msg['From'] = SENDER_EMAIL
    msg.attach(MIMEText(body, 'plain'))


     #start server
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls() #create sequere connection
    server.login(SENDER_EMAIL, SENDER_PASSKEY) #login with email and password
    server.sendmail(SENDER_EMAIL, to_email,msg.as_string()) #email send
    server.quit() #close the server
    print(f"Sucssfully email send to {to_email}")

if __name__ == "__main__":
    # Example usage
    recipient = "2210520089@klh.edu.in"
    subject = "Test Email"
    body = "This is a test email sent from Python."
    single_email_send(recipient, subject, body)

