# src/postgres_service.py
import psycopg2
from psycopg2.extras import RealDictCursor
from src.config import settings

def get_postgres_connection():
    """Establece la conexión con la base de datos PostgreSQL en GCP"""
    return psycopg2.connect(
        host=settings.POSTGRES_HOST,
        port=settings.POSTGRES_PORT,
        user=settings.POSTGRES_USER,
        password=settings.POSTGRES_PASSWORD,
        database=settings.POSTGRES_DB
    )

def extract_activos():
    """Ejecuta la extracción directa de la tabla Activos en GCP"""
    query = """
        SELECT 
            id_activo, codigo_ti, marca, modelo, serie, estado, precio, 
            fecha_compra, fecha_vencimiento_garantia, estado_garantia, 
            renovacion, id_categoria, id_proveedor, ubicacion_actual, 
            cod_af_sap, orden_de_compra, propietario, usuario, cestado, 
            ubicacionestante, file, nota, bitacora, notab, fecha_registro, 
            usuario_transaccion
        FROM "Activos";
    """
    
    conn = get_postgres_connection()
    # Usamos RealDictCursor para que psycopg2 devuelva los registros directamente como diccionarios (JSON)
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    
    try:
        cursor.execute(query)
        results = cursor.fetchall()
        
        # Procesamos filas para asegurar compatibilidad de fechas con JSON
        for row in results:
            if row.get('fecha_compra'):
                row['fecha_compra'] = str(row['fecha_compra'])
            if row.get('fecha_vencimiento_garantia'):
                row['fecha_vencimiento_garantia'] = str(row['fecha_vencimiento_garantia'])
            if row.get('fecha_registro'):
                row['fecha_registro'] = str(row['fecha_registro'])
                
        return results
        
    except Exception as e:
        print(f"Error extrayendo datos de PostgreSQL GCP: {e}")
        raise e
    finally:
        cursor.close()
        conn.close()