from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SAP_B1_SL_URL: str
    SAP_B1_COMPANY_DB: str
    SAP_B1_USERNAME: str
    SAP_B1_PASSWORD: str

settings = Settings()