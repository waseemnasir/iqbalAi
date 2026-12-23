import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Basic Flask configuration
    # Signs the login cookie. No default on purpose: anyone who knows this key can log in as any user.
    SECRET_KEY = os.getenv('SECRET_KEY')
    if not SECRET_KEY:
        raise RuntimeError('SECRET_KEY is not set. Copy .env.example to .env and set it.')

    # Emailed links are built from the request's host name, so any other host gets a 400
    TRUSTED_HOSTS = os.getenv('TRUSTED_HOSTS', 'iqbalai.com,www.iqbalai.com,localhost,127.0.0.1').split(',')
    
    # Email configuration
    MAIL_SERVER = 'mail.privateemail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.getenv('MAIL_USERNAME')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')
    MAIL_DEFAULT_SENDER = 'info@iqbalai.com'
    MAIL_DEBUG = False  # True writes the mailbox login and the OTPs to the logs
    
    # Database configuration
    DATABASE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'instance', 'chatbot.db') 