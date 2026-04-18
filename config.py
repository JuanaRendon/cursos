import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "c90f77e25a226cd942e0d7b087d263d312e50fc5af4e59d30f7a0ee2d0bf2761"