"""Configuration via pydantic-settings, .env and settings.json (UI overrides)"""
import json
from pathlib import Path

from pydantic_settings import BaseSettings

BASE_DIR = Path(__file__).resolve().parent
SETTINGS_FILE = BASE_DIR / "settings.json"


class Settings(BaseSettings):
    """Application settings loaded from .env"""
    TMDB_API_KEY: str = ""
    M3U_URL: str = ""
    DATABASE_URL: str = "sqlite+aiosqlite:///./film_dizi_takip.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"


def _load_env_settings() -> Settings:
    return Settings()


def load_app_settings() -> dict:
    """TMDB_API_KEY ve M3U_URL - önce settings.json, sonra .env"""
    env = _load_env_settings()
    result = {
        "tmdb_api_key": env.TMDB_API_KEY or "",
        "m3u_url": env.M3U_URL or "",
    }
    if SETTINGS_FILE.exists():
        try:
            data = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
            if data.get("tmdb_api_key"):
                result["tmdb_api_key"] = data["tmdb_api_key"]
            if data.get("m3u_url"):
                result["m3u_url"] = data["m3u_url"]
        except Exception:
            pass
    return result


def save_app_settings(tmdb_api_key: str = "", m3u_url: str = "") -> None:
    """UI'dan kaydedilen ayarları settings.json'a yaz"""
    current = load_app_settings()
    if tmdb_api_key is not None:
        current["tmdb_api_key"] = tmdb_api_key or current["tmdb_api_key"]
    if m3u_url is not None:
        current["m3u_url"] = m3u_url or current["m3u_url"]
    SETTINGS_FILE.write_text(
        json.dumps({"tmdb_api_key": current["tmdb_api_key"], "m3u_url": current["m3u_url"]}, ensure_ascii=False),
        encoding="utf-8",
    )


def get_settings():
    """Servisler için: load_app_settings kullanacak şekilde proxy"""
    s = load_app_settings()
    class Proxy:
        TMDB_API_KEY = s["tmdb_api_key"]
        M3U_URL = s["m3u_url"]
        DATABASE_URL = _load_env_settings().DATABASE_URL
    return Proxy()


def validate_settings() -> list[str]:
    """Validate required settings."""
    s = load_app_settings()
    issues = []
    if not s["tmdb_api_key"]:
        issues.append("TMDb API Key eksik - Ayarlar bölümünden girin")
    if not s["m3u_url"]:
        issues.append("M3U URL eksik - Ayarlar bölümünden girin")
    return issues
