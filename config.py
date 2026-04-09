class Config:
    DEBUG = False
    TESTING = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///development.db'
    REDIS_URL = 'redis://localhost:6379/0'
    EMAIL_SETTINGS = {
        'MAIL_SERVER': 'smtp.mailtrap.io',
        'MAIL_PORT': 2525,
        'MAIL_USERNAME': 'your_username',
        'MAIL_PASSWORD': 'your_password',
    }
    LOGGING = {
        'level': 'DEBUG',
        'filename': 'dev.log',
    }

class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = 'postgresql://user:password@localhost/prod_db'
    REDIS_URL = 'redis://localhost:6379/0'
    EMAIL_SETTINGS = {
        'MAIL_SERVER': 'smtp.gmail.com',
        'MAIL_PORT': 587,
        'MAIL_USERNAME': 'your_username',
        'MAIL_PASSWORD': 'your_password',
    }
    LOGGING = {
        'level': 'ERROR',
        'filename': 'prod.log',
    }

class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///testing.db'
    REDIS_URL = 'redis://localhost:6379/0'
    EMAIL_SETTINGS = {
        'MAIL_SERVER': 'smtp.mailtrap.io',
        'MAIL_PORT': 2525,
        'MAIL_USERNAME': 'your_username',
        'MAIL_PASSWORD': 'your_password',
    }
    LOGGING = {
        'level': 'DEBUG',
        'filename': 'test.log',
    }