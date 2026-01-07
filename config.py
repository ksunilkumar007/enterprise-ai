# config.py
import httpx
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, model_validator
from loguru import logger 

class Settings(BaseSettings):
    # Ollama / Llama 3.2 Configuration
    ollama_base_url: str = Field(default="http://localhost:11434/v1")
    ollama_model: str = Field(default="llama3.2")
    
    # Tool API URLs
    geo_base_url: str = Field(default="geocoding-api.open-meteo.com")
    weather_base_url: str = Field(default="api.open-meteo.com")
    
    # ✅ NEW: Finance API Configuration (added for 2026 connectivity)
    finance_base_url: str = Field(default="api.marketdata.app")
    finance_api_key: str | None = Field(default=None)
    
    @model_validator(mode='after')
    def run_health_checks(self) -> 'Settings':
        """Verifies that all AI and data services are reachable at startup."""
        logger.info("🔍 Initiating System Health Checks...")
        
        # Check Ollama
        try:
            root_url = self.ollama_base_url.split('/v1')[0]
            with httpx.Client(timeout=2.0) as client:
                res = client.get(root_url)
                if res.status_code != 200:
                    raise ConnectionError
            logger.info(f"✅ Ollama reached at {root_url}")
        except Exception:
            logger.error(f"❌ CRITICAL: Ollama is NOT running on {self.ollama_base_url}")

        # Check External APIs
        try:
            with httpx.Client(timeout=3.0) as client:
                # Target the actual search endpoint with protocol
                geo_check = client.get(self.geo_base_url, params={"name": "Berlin", "count": 1})
                if geo_check.status_code == 200:
                    logger.info("✅ External Tool APIs are online.")
                
                # ✅ Optional: Check Finance API
                if self.finance_base_url.startswith("http"):
                    fin_check = client.get(f"{self.finance_base_url}AAPL/")
                    if fin_check.status_code in [200, 401]: # 401 is okay here, it means it's reachable but needs key
                        logger.info("✅ Finance API is reachable.")
        except Exception as e:
            logger.warning(f"⚠️ Network check failed: {e}")
            
        return self

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

# Global singleton
settings = Settings()
