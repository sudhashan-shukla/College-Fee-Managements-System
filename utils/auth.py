from flask_mail import Message
from extensions import mail
from flask import url_for

def send_reset_email(user):
    # Placeholder – implement if you use email
    # For now, just print to console
    print(f"Password reset for {user.email} – token: dummy-token")
    # Actually sending requires a token method on the User model
    # If you don't have that, you can comment out the call in auth_routes