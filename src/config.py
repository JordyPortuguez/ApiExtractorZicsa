import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    
    SAP_B1_SL_URL: str = os.getenv("SAP_B1_SL_URL", "https://192.168.1.10:50000/b1s/v1")
    SAP_B1_COMPANY_DB: str = os.getenv("SAP_B1_COMPANY_DB", "SBO_ZICSA_PRODUCCION")
    SAP_B1_USERNAME: str = os.getenv("SAP_B1_USERNAME", "manager")
    SAP_B1_PASSWORD: str = os.getenv("SAP_B1_PASSWORD", "SAPB1Admin")

settings = Settings()