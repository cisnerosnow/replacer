# Text Replacer - Reemplazador de Texto en Archivos

Una aplicación de escritorio con interfaz gráfica para realizar búsquedas y reemplazos de texto en múltiples archivos de forma recursiva en un directorio.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)

## Características

- 🔍 **Búsqueda recursiva** en directorios y subdirectorios
- 🎯 **Filtrado por extensiones** de archivo (`.php`, `.txt`, etc.)
- 👁️ **Vista previa** antes de realizar cambios
- 🔤 **Modo case-sensitive/insensitive** para búsquedas
- 📝 **Registro detallado** de todas las operaciones
- ✅ **Confirmación** antes de realizar cambios permanentes
- 🖥️ **Interfaz gráfica intuitiva** con tkinter

## Casos de Uso

Ideal para:
- Refactorizar código (cambiar nombres de funciones, clases, etc.)
- Actualizar rutas de archivos en proyectos
- Modificar configuraciones en múltiples archivos
- Reemplazar URLs, endpoints o cadenas de conexión
- Cualquier operación de búsqueda y reemplazo masivo

## Requisitos

- Python 3.7 o superior
- tkinter (incluido en la mayoría de instalaciones de Python)

## Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/cisnerosnow/replacer.git
cd replacer
```

2. No requiere instalación de dependencias adicionales si tienes Python instalado.

## Uso

1. Ejecuta la aplicación:
```bash
python replacer_gui.py
```

2. En la interfaz gráfica:
   - Haz clic en **"Examinar..."** para seleccionar el directorio raíz
   - Ingresa el **texto a buscar** (ej: `require 'conexion.php'`)
   - Ingresa el **texto de reemplazo** (ej: `require 'conexion2.php'`)
   - Opcionalmente, especifica las extensiones de archivo (ej: `*.php` o `*.php, *.txt`)
   - Haz clic en **"Vista Previa"** para ver qué archivos serán modificados
   - Revisa los resultados y haz clic en **"Reemplazar"** para confirmar

3. El registro mostrará:
   - Archivos procesados
   - Número de coincidencias encontradas
   - Archivos modificados
   - Total de reemplazos realizados

## Ejemplos

### Ejemplo 1: Cambiar rutas de archivos PHP
```
Texto a buscar: require 'conexion.php'
Reemplazar con: require 'config/conexion.php'
Extensiones: *.php
```

### Ejemplo 2: Actualizar URLs en HTML/JS
```
Texto a buscar: http://localhost:3000
Reemplazar con: https://midominio.com
Extensiones: *.html, *.js
```

### Ejemplo 3: Refactorizar nombre de función
```
Texto a buscar: getUserData
Reemplazar con: fetchUserData
Extensiones: *.js, *.ts
```

## Capturas de Pantalla

La interfaz incluye:
- Selector de directorio
- Campos de búsqueda y reemplazo
- Opciones de filtrado y case-sensitivity
- Área de registro con scrolling
- Botones de vista previa y reemplazo

## Precauciones

⚠️ **IMPORTANTE**: Los cambios realizados son permanentes y no se pueden deshacer. Siempre:
- Usa la función de **Vista Previa** antes de reemplazar
- Haz un **backup** de tus archivos importantes
- Considera usar **control de versiones** (Git) para poder revertir cambios

## Características Técnicas

- **Encoding**: UTF-8 con manejo de errores para archivos binarios
- **Búsqueda**: Soporte para búsqueda case-sensitive y case-insensitive
- **Filtros**: Múltiples extensiones separadas por comas
- **Recursividad**: Procesa todos los subdirectorios automáticamente

## Contribuir

Las contribuciones son bienvenidas. Por favor:
1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaCaracteristica`)
3. Commit tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## Autor

Creado con ❤️ usando Python y tkinter

## Soporte

Si encuentras algún bug o tienes sugerencias, por favor abre un [issue](https://github.com/cisnerosnow/replacer/issues).
