import httpx
import requests
from src.config import settings

class SAPServiceLayerClient:
    def __init__(self):
        self.base_url = settings.SAP_B1_SL_URL
        self.client = httpx.Client(verify=False) # verify=False porque SAP suele usar certificados SSL autofirmados
        self.session_id = None

    def login(self) -> bool:
        """Autenticación obligatoria en el Service Layer"""
        login_url = f"{self.base_url}/Login"
        payload = {
            "CompanyDB": settings.SAP_B1_COMPANY_DB,
            "Password": settings.SAP_B1_PASSWORD,
            "UserName": settings.SAP_B1_USERNAME
                 }
        
        try:
            response = self.client.post(login_url, json=payload, timeout=10.0)
            if response.status_code == 200:
                # SAP nos devuelve el SessionID en las Cookies y en el JSON
                self.session_id = response.json().get("SessionId")
                # Inyectamos la cookie de sesión para todas las futuras peticiones de este cliente
                self.client.cookies.set("B1SESSION", self.session_id)
                return True
            return False
        except Exception as e:
            print(f"Error de conexión al Service Layer: {e}")
            return False

    def extract_projects(self):
        """Extracción de Proyectos"""
        # Si no hay sesión activa, intentamos loguearnos
        if not self.session_id and not self.login():
            raise Exception("No se pudo iniciar sesión en SAP Service Layer")

        # Endpoint de SAP Business One para proyectos. 
        endpoint = f"{self.base_url}/Projects"
        
        response = self.client.get(endpoint, timeout=30.0)
        if response.status_code == 200:
            return response.json().get("value", []) # SAP devuelve la lista dentro de la llave 'value'
        else:
            raise Exception(f"Error al extraer de SAP: {response.text}")
    def extract_purchase_requests_header(self, year: str = "2026"):
        """Extracción de la Vista Semántica de Solicitudes de Compra parametrizada por Año"""
        # 1. Reutiliza la sesión existente o inicia sesión si expiró/no existe
        if not self.session_id and not self.login():
            raise Exception("No se pudo iniciar sesión en SAP Service Layer")

        # 2. Construye el endpoint sobre la misma base_url usando f-string
        endpoint = f"{self.base_url}/sml.svc/PURCHASEREQUESTHEADERSTATEParameters(YEAR='{year}')/PURCHASEREQUESTHEADERSTATE"
        
        # 3. Usa el cliente httpx de la clase (ya incluye la cookie B1SESSION)
        response = self.client.get(endpoint, timeout=30.0)
        
        if response.status_code == 200:
            return response.json().get("value", [])
        else:
            raise Exception(f"Error al extraer la vista semántica de SAP: {response.text}") 
    def logout(self):
        """Cerrar la sesión de SAP para no colapsar el servidor de licencias"""
        if self.session_id:
            self.client.post(f"{self.base_url}/Logout")

