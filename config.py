import os
from dotenv import load_dotenv
basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.flaskenv'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'b61f7bc7efbe0f2c41dc3c8bb507d62f35ade1514a03266a0124662f79797a7a'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'app.db')
    MAIL_SERVER = os.environ.get('MAIL_SERVER')
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 25)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS') is not None
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_DEBUG = False
    ADMINS = ['your-email@example.com']
    POSTS_PER_PAGE = 7
    CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL') or \
        'sqla+sqlite:///' + os.path.join(basedir, 'celery-broker.sqlite')