import pymongo
from pymongo.server_api import ServerApi

# TU URI REAL
uri = "mongodb+srv://biblioteca_admin:Biblioteca2026@cluster0.aiecsko.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

print("--- EJECUTANDO CONEXIÓN LITERAL (SIN TRUCOS) ---")

try:
    # Creamos el cliente con un timeout de 15 segundos
    client = pymongo.MongoClient(uri, server_api=ServerApi('1'), serverSelectionTimeoutMS=15000)
    
    # ESTA LÍNEA ES EL PING REAL. Si no hay conexión, aquí se rompe el código.
    client.admin.command('ping')
    print("✅ Conexión física establecida: El servidor respondió el PING.")
    
    # Obtener lista real de DBs
    dbs = client.list_database_names()
    print(f"✅ Bases de datos reales en Atlas: {dbs}")
    
    # Verificar acceso a la base del proyecto
    db = client['biblioteca_db']
    colecciones = db.list_collection_names()
    print(f"✅ Colecciones encontradas: {colecciones}")

except Exception as e:
    print("❌ LA CONEXIÓN FALLÓ LITERALMENTE")
    print(f"Detalle del error: {e}")