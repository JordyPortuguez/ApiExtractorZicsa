from fastapi import FastAPI, HTTPException, Query
from src.saphana_service import SAPServiceLayerClient
from src.sqlserver_service import extract_purchaserequest_2026
from src.postgres_service import extract_activos

app = FastAPI(title="Zicsa Data Pipeline API")

@app.get("/")
def read_root():
    return {"status": "online", "message": "API de Extracción Zicsa"}

@app.get("/saphana/projects")
def get_saphana_projects():
    sap_client = SAPServiceLayerClient()
    try:
        # 1. Ejecutar la extracción
        data = sap_client.extract_projects()
        
        # 2. Retornar los datos (temporalmente en formato JSON)
        return {
            "total_records": len(data),
            "source": "SAP HANA Service Layer",
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Siempre cerramos la sesión de SAP pase lo que pase
        sap_client.logout()
@app.get("/saphana/purchase-requests-header", tags=["SAP B1 Service Layer Extractor"])
def get_purchase_requests_header(
    year: str = Query(default="2026", description="Año de consulta")
):
    client = SAPServiceLayerClient()
    try:
        datos = client.extract_purchase_requests_header(year=year)
        return {
            "status": "success",
            "year_queried": year,
            "records_count": len(datos),
            "data": datos
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        client.logout() # Cerramos sesión al terminar para liberar licencias
@app.get("/sqlserver/solicitudescompras", tags=["SQL Server Extractor"])
def get_solicitudes():
    try:
        datos = extract_purchaserequest_2026()
        return {
            "status": "success",
            "records_count": len(datos),
            "data": datos
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en la extracción: {str(e)}")
    
@app.get("/postgresql/activos", tags=["PostgreSQL GCP Extractor"])
def get_activos():
    try:
        datos = extract_activos()
        return {
            "status": "success",
            "records_count": len(datos),
            "data": datos
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en la extracción de GCP: {str(e)}")
