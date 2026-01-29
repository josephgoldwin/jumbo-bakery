import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_USER = os.getenv('MYSQL_USER', 'goldwin')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', 'goldwin1998%')
    MYSQL_DB = os.getenv('MYSQL_DB', 'jumbo_bakery')
    MYSQL_CURSORCLASS = 'DictCursor'
    SECRET_KEY = os.getenv('SECRET_KEY', 'bakeryproject')
