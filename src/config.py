from pydantic_settings import BaseSettings

class Settings(BaseSettings):
# SAP Business One
    SAP_B1_SL_URL: str
    SAP_B1_COMPANY_DB: str
    SAP_B1_USERNAME: str
    SAP_B1_PASSWORD: str

# SQL Server 
    MSSQL_HOST: str
    MSSQL_PORT: int = 1433
    MSSQL_USER: str
    MSSQL_PASSWORD: str
    MSSQL_DB: str

# PostgreSQL GCP 
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str

settings = Settings()