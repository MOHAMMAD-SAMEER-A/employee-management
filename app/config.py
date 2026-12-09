import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')


def get_database_path():
    """Determine writable SQLite database path for local and Render environments."""
    db_env = os.getenv("DATABASE_PATH") or os.getenv("SQLALCHEMY_DATABASE_URI")
    if db_env:
        return db_env

    try:
        inst_dir = BASE_DIR / "instance"
        inst_dir.mkdir(parents=True, exist_ok=True)
        test_file = inst_dir / ".write_test"
        test_file.write_text("test")
        test_file.unlink()
        return str(inst_dir / "app.db")
    except OSError:
        return "/tmp/app.db"


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "enterprise-super-secret-key-3dd0d6d8")
    DATABASE_PATH = get_database_path()
    DATABASE = DATABASE_PATH

    # Secure Session Settings
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv(
        "SESSION_COOKIE_SECURE",
        str(bool(os.getenv("RENDER")))
    ).lower() in ("true", "1", "yes")
    PERMANENT_SESSION_LIFETIME = 86400  # 24 hours in seconds

    # JSON Settings
    JSON_SORT_KEYS = False

    # SMTP & Asynchronous Email Notification Settings
    SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
    SMTP_USE_TLS = os.getenv("SMTP_USE_TLS", "True").lower() in ("true", "1", "yes")
    SMTP_USERNAME = os.getenv("SMTP_USERNAME", "")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
    MAIL_DEFAULT_SENDER = os.getenv(
        "MAIL_DEFAULT_SENDER",
        "TaskCorp Alerts <notifications@enterprise.internal>"
    )


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig
}
