class Config:
    MYSQL_HOST = 'mysql'
    MYSQL_USER = 'webapp'
    MYSQL_PASSWORD = 'webapp'
    MYSQL_DB = 'myflaskapp'
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

