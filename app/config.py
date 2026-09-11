import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def is_vercel():
    """Detect if running in Vercel Serverless environment."""
    return os.environ.get("VERCEL") == "1" or "VERCEL" in os.environ or os.getenv("VERCEL_ENV") is not None

def get_database_path():
    """Dynamically determine writable database path for serverless and local environments."""
    db_env = os.getenv("DATABASE_PATH") or os.getenv("SQLALCHEMY_DATABASE_URI")
    if db_env:
        if is_vercel() and not (db_env.startswith("/tmp") or db_env.startswith("sqlite:////tmp")):
            return "/tmp/app.db"
        return db_env
    
    # Check for serverless/read-only runtime indicators
    if is_vercel() or os.getenv("AWS_LAMBDA_FUNCTION_NAME") or os.getenv("LAMBDA_TASK_ROOT"):
        return "/tmp/app.db"

    # Test write permissions on local instance directory
    try:
        inst_dir = BASE_DIR / "instance"
        inst_dir.mkdir(parents=True, exist_ok=True)
        test_file = inst_dir / ".write_test"
        test_file.write_text("test")
        test_file.unlink()
        return str(inst_dir / "app.db")
    except Exception:
        return "/tmp/app.db"

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "prod-enterprise-secret-key-98765")
    DATABASE_PATH = get_database_path()
    DATABASE = DATABASE_PATH
    
    # Dynamically route log files, cache files, instance folders, or file uploads to /tmp/ on Vercel
    UPLOAD_FOLDER = "/tmp/uploads" if is_vercel() else str(BASE_DIR / "uploads")
    LOG_DIR = "/tmp/logs" if is_vercel() else str(BASE_DIR / "logs")
    CACHE_DIR = "/tmp/cache" if is_vercel() else str(BASE_DIR / "cache")
    INSTANCE_DIR = "/tmp/instance" if is_vercel() else str(BASE_DIR / "instance")
    
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = is_vercel()

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True

config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig
}

