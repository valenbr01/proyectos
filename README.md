# Gestor de Gastos en Consola (Python)

Script interactivo en consola escrito en Python para registrar gastos diarios, consultar el total acumulado y ver un resumen agrupado por categoría con persistencia de datos en formato JSON.

## Características
- **Persistencia en JSON:** Guarda y recupera los registros automáticamente en `gastos.json` sin depender de bases de datos externas.
- **Validación de entradas:** Verifica que las descripciones no queden vacías y que los montos sean números positivos (aceptando punto o coma decimal).
- **Resumen por categoría:** Calcula y muestra cuánto se gastó en cada categoría.

## Requisitos
- Python 3.x instalado en el sistema (no requiere librerías externas; usa `json` y `os` de la librería estándar).

## Cómo ejecutarlo
1. Cloná o descargá este repositorio en tu computadora.
2. Abrí una terminal dentro de la carpeta del proyecto.
3. Ejecutá el programa:

```bash
python gastos.py
