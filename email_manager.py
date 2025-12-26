from flask_mail import Message
from flask import current_app

def send_email(to_email, subject, message):
    mail = current_app.extensions['mail']
    try:
        msg = Message(subject, sender="balaganesh7944978@gmail.com", recipients=[to_email])
        msg.body = message
        mail.send(msg)
        return "200::Password sent to the registered email"
    except Exception as e:
        return "401::" + str(e)
