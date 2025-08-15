# YARA Malware Scanner

Un scanner de malware basado en YARA que analiza archivos almacenados en una base de datos MongoDB utilizando reglas YARA personalizadas.

## 📋 Descripción

Este script en Python está diseñado para realizar análisis de malware de forma automatizada. Conecta con una base de datos MongoDB para obtener las rutas de los archivos a analizar y los escanea utilizando múltiples reglas YARA para detectar posible malware o código malicioso.

## 🚀 Funcionalidades

- **Integración con MongoDB**: Conecta automáticamente a una base de datos MongoDB para obtener la lista de archivos a escanear
- **Escaneo masivo**: Analiza múltiples archivos de forma secuencial
- **Múltiples reglas YARA**: Utiliza todas las reglas YARA disponibles en un directorio específico
- **Detección detallada**: Proporciona información completa sobre las coincidencias encontradas
- **Manejo de errores**: Incluye validación de archivos y manejo de excepciones

## 📦 Requisitos

### Dependencias de Python
```bash
pip install yara-python pymongo
```

### Requisitos del sistema
- Python 3.6 o superior
- MongoDB en funcionamiento
- Reglas YARA (.yar o .yara files)

## ⚙️ Configuración

Antes de ejecutar el script, configura las siguientes variables en el código:

```python
MONGO_URI = "mongodb://localhost:27017"  # URI de tu servidor MongoDB
DB_NAME = "memes"  # Nombre de tu base de datos
COLLECTION_NAME = "metadata"  # Nombre de la colección que contiene los metadatos
```

### Estructura de la base de datos

El script espera que los documentos en MongoDB tengan la siguiente estructura:
```json
{
  "_id": "...",
  "ruta": "/ruta/completa/al/archivo",
  "otros_campos": "..."
}
```

### Directorio de reglas YARA

Por defecto, el script busca las reglas YARA en:
```
/mnt/local/4tb/CIBERSEGURIDAD/YARA/CODIGO/DETECTOR/reglas
```

Asegúrate de modificar esta ruta en la función `obtener_lista_reglas_yara()` según tu configuración.

## 🔧 Uso

1. **Preparar el entorno**:
   - Asegúrate de que MongoDB esté ejecutándose
   - Verifica que las reglas YARA estén en el directorio especificado
   - Confirma que los archivos referenciados en MongoDB existan

2. **Ejecutar el scanner**:
```bash
python yara_scanner.py
```

3. **Interpretar los resultados**:
   - El script mostrará cada archivo que está siendo escaneado
   - Si se detecta malware, se mostrarán detalles sobre:
     - Nombre de la regla que coincidió
     - Metadatos asociados
     - Cadenas específicas que activaron la regla

## 📊 Ejemplo de salida

```
Escaneando archivo: /ruta/al/archivo/sospechoso.exe
¡Malware detectado en '/ruta/al/archivo/sospechoso.exe' con la regla '/reglas/trojan_detection.yar'!
  - Regla: TrojanDetector
  - Meta: {'description': 'Detecta trojan específico', 'author': 'Security Team'}
  - Cadenas coincidentes: [('$string1', 1024, b'malicious_pattern')]
Escaneo completado.
```

## 🏗️ Estructura del código

- `obtener_archivosde_mongodb()`: Conecta a MongoDB y recupera las rutas de archivos
- `obtener_lista_reglas_yara(ruta)`: Busca recursivamente archivos de reglas YARA
- `scan_file_with_yara(filepath, rules_filepath)`: Realiza el escaneo de un archivo individual
- `main`: Orquesta el proceso completo de escaneo

## ⚠️ Consideraciones de seguridad

- **Aislamiento**: Ejecuta el script en un entorno aislado al analizar archivos potencialmente maliciosos
- **Permisos**: Asegúrate de tener los permisos necesarios para leer los archivos a escanear
- **Actualizaciones**: Mantén las reglas YARA actualizadas para detectar las amenazas más recientes

## 🤝 Contribución

Las contribuciones son bienvenidas. Por favor:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 🐛 Reporte de bugs

Si encuentras algún problema, por favor abre un issue en GitHub con:
- Descripción del problema
- Pasos para reproducirlo
- Versión de Python y dependencias utilizadas
- Logs de error (si los hay)

---

**Nota**: Este es un herramienta de seguridad. Úsala responsablemente y siempre en conformidad con las leyes y regulaciones aplicables.