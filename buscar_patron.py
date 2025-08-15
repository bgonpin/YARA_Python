import yara
import os
import pymongo

# Variables de configuración MongoDB

MONGO_URI = "mongodb://localhost:27017"  # URI de conexión a MongoDB
DB_NAME = "memes"  # Nombre de la base de datos
COLLECTION_NAME = "metadata"  # Nombre de la colección
RUTA_REGLAS = "./reglas"  # Ruta donde se encuentran las reglas YARA

def obtener_archivosde_mongodb():
    listado_archivos = []
    """
    Conecta a MongoDB y obtiene la lista de archivos en la colección.
    
    Returns:
        list: Lista de archivos en la colección
    """
    client = pymongo.MongoClient(MONGO_URI)
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    # Obtener todos los documentos en la colección
    archivos = list(collection.find({}))
    
    for archivo in archivos:
        listado_archivos.append(archivo["ruta"])
        print(archivo["ruta"])        
    client.close()
    return listado_archivos

def obtener_lista_reglas_yara(ruta):
    lista= []
    for root, dir, filenames in os.walk(ruta):
        for filename in filenames:
            if filename.endswith('.yar') or filename.endswith('.yara'):
                lista.append(os.path.join(root, filename))
    return lista    

def scan_file_with_yara(filepath, rules_filepath):
    """
    Escanea un archivo dado utilizando un conjunto de reglas YARA.

    Args:
        filepath (str): La ruta al archivo que se desea escanear.
        rules_filepath (str): La ruta al archivo que contiene las reglas YARA (.yar).

    Returns:
        list: Una lista de objetos Match que representan las reglas que coincidieron.
              Devuelve una lista vacía si no hay coincidencias o si hay un error.
    """
    if not os.path.exists(filepath):
        print(f"Error: El archivo '{filepath}' no existe.")
        return []
    if not os.path.exists(rules_filepath):
        print(f"Error: El archivo de reglas YARA '{rules_filepath}' no existe.")
        return []

    try:
        # Compila las reglas YARA desde el archivo
        rules = yara.compile(filepath=rules_filepath)       
        # Escanea el archivo y obtiene las coincidencias
        matches = rules.match(filepath=filepath)
        return matches

    except yara.Error as e:
        print(f"Error al compilar las reglas YARA o al escanear: {e}")
        return []
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")
        return []

if __name__ == "__main__":   
    archivos_a_escanear = obtener_archivosde_mongodb()
    for archivo_a_escanear in archivos_a_escanear:
        print(f"Escaneando archivo: {archivo_a_escanear}")
        rules_files = obtener_lista_reglas_yara(RUTA_REGLAS)
        for rule in rules_files:
            #print(f"Escaneando {archivo_a_escanear} con reglas {rule}")
            results = scan_file_with_yara(archivo_a_escanear, rule)
            if results:
                print(f"¡Malware detectado en '{archivo_a_escanear}' con la regla '{rule}'!")
                for match in results:
                    print(f"  - Regla: {match.rule}")
                    print(f"  - Meta: {match.meta}")
                    print(f"  - Cadenas coincidentes: {match.strings}")                    
            else:
                #print(f"No se detectó malware en '{archivo_a_escanear}' con la regla '{rule}'.")
                pass
    print("Escaneo completado.")
