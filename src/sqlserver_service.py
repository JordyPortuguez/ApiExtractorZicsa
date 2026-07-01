# src/sql_service.py
import pyodbc
from src.config import settings

def get_sql_server_connection():
    """Establece la conexión con la base de datos SQL Server"""
    connection_string = (
        f"DRIVER={{ODBC Driver 18 for SQL Server}};"
        f"SERVER={settings.MSSQL_HOST},{settings.MSSQL_PORT};"
        f"DATABASE={settings.MSSQL_DB};"
        f"UID={settings.MSSQL_USER};"
        f"PWD={settings.MSSQL_PASSWORD};"
        f"TrustServerCertificate=yes;" # Evita problemas de certificados locales
    )
    return pyodbc.connect(connection_string)

def extract_purchaserequest_2026():
    """Ejecuta la extracción de las top 1000 solicitudes del año 2026"""
    query = """
        SELECT TOP (1000) 
            [id], [Usuario_id], [Usuario_nombre], [Usuario_correo],
            [fechaRegistro], [comentarios], [estado], 
            [codigo_sap], [numero_sap], [backlog], [flujoCompra]
        FROM [SB0_REQ].[dbo].[Solicitud]
        WHERE YEAR(fechaRegistro) = 2026
    """
    
    conn = get_sql_server_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        
        # Obtenemos los nombres de las columnas para armar un JSON limpio
        columns = [column[0] for column in cursor.description]
        
        # Formateamos las filas como diccionarios
        results = []
        for row in cursor.fetchall():
            results.append(dict(zip(columns, row)))
            
        return results
        
    except Exception as e:
        print(f"Error extrayendo datos de SQL Server: {e}")
        raise e
    finally:
        cursor.close()
        conn.close()