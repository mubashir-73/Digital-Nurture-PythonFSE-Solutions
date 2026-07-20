class Config:
    SQLALCHEMY_DATABASE_URI = "postgresql://postgres:yourpassword@localhost:5432/college_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "dev-secret-change-me"