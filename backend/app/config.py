"""Configurazione del CONTROLLER, letta da variabili d'ambiente (docker-compose)."""
import os


def _required(name: str) -> str:
    """Legge una variabile d'ambiente obbligatoria e fallisce subito se manca."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Variabile d'ambiente {name} mancante: impostala nel file .env (vedi .env.example)."
        )
    return value


class Settings:
    # [C01] Nessuna password di default nel codice: DATABASE_URL arriva solo
    # dall'ambiente (docker-compose legge POSTGRES_PASSWORD dal file .env).
    DATABASE_URL: str = _required("DATABASE_URL")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "changeme-in-production")
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 giorni

    # [DA VERIFICARE] Client ID OAuth: se valorizzati, i token social vengono verificati
    # davvero presso il provider; altrimenti l'endpoint social resta in modalità fidata/stub.
    GOOGLE_CLIENT_ID: str = os.getenv("GOOGLE_CLIENT_ID", "")
    FACEBOOK_APP_ID: str = os.getenv("FACEBOOK_APP_ID", "")
    FACEBOOK_APP_SECRET: str = os.getenv("FACEBOOK_APP_SECRET", "")


settings = Settings()
