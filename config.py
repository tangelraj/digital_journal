import os

class Config:
    SECRET_KEY = "supersecretkey"   # change in production
    SQLALCHEMY_DATABASE_URI = "sqlite:///journal.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
