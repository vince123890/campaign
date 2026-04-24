from functools import lru_cache
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Core
    anthropic_api_key: str = ""

    # Channel / Trend
    youtube_api_key: str = ""
    x_bearer_token: str = ""
    rapidapi_key: str = ""

    # Thumbnail
    nano_banana_api_key: str = ""
    openrouter_api_key: str = ""

    # Video editing
    descript_api_key: str = ""

    # Reporting
    google_sheets_credentials: str = ""
    google_sheet_id: str = ""
    gmail_sender: str = ""
    gmail_recipient: str = ""

    # Channel identity
    channel_name: str = "Sandy AI"
    channel_handle: str = "@sandyaile"
    channel_id: str = ""

    # Outlier scoring
    outlier_window_days: int = 5
    outlier_strong_threshold: int = 200
    outlier_viral_threshold: int = 500
    max_outliers_per_day: int = 5

    # Server
    allowed_origins: str = "http://localhost:5173,http://localhost:3000"

    @property
    def origins_list(self) -> List[str]:
        return [o.strip() for o in self.allowed_origins.split(",") if o.strip()]

    @property
    def has_anthropic(self) -> bool:
        return bool(self.anthropic_api_key)

    @property
    def has_youtube(self) -> bool:
        return bool(self.youtube_api_key)

    @property
    def has_x(self) -> bool:
        return bool(self.x_bearer_token)

    @property
    def has_nano_banana(self) -> bool:
        return bool(self.nano_banana_api_key)

    @property
    def has_descript(self) -> bool:
        return bool(self.descript_api_key)


@lru_cache
def get_settings() -> Settings:
    return Settings()
