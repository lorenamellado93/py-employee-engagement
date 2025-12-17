# Directrices del Proyecto: Directorio de Empleados

Este proyecto consiste en desarrollar una aplicación en Python para administrar un directorio de empleados y sus contratos laborales, utilizando archivos JSON como almacenamiento de persistencia.

## Objetivos

- **Gestión de Empleados**: Agregar, actualizar y elimnar empleados.
- **Gestión de Contratos**: Registrar contratos laborales asociados a los empleados.
- **Consultas**: Consultar información detallada de empleados y sus contratos.
- **Reportes**: Generar reportes básicos (ej. empleados con contratos vencidos).
- **Persistencia**: Guardar y recuperar toda la información desde archivos JSON.
- **Calidad**: Implementar pruebas unitarias para las funcionalidades clave.

## Estructura de Datos (Sugerida)

La información se almacenará en archivos JSON. Se recomienda mantener una estructura clara para empleados y contratos, posiblemente enlazados por un ID de empleado.

## Flujo de Trabajo

1. Configuración del entorno y estructura de carpetas.
2. Definición de modelos de datos.
3. Implementación de lógica de negocio (CRUD).
4. Implementación de persistencia JSON.
5. Implementación de reportes.
6. Pruebas unitarias.

## Notas Adicionales

- El código debe ser limpio y seguir buenas prácticas (PEP 8).
- Los nombres de variables y funciones deben ser descriptivos.
- Se recomienda utilizar la sintaxis de f-strings para la formación de cadenas de texto.
- La arquitectura de la aplicación debe ser modular y bien documentada.

## Arquitectura de Servicios (Abstracción CRUD)

Para mantener la escalabilidad y limpieza del código en los servicios, se debe seguir el siguiente patrón de abstracción:

- **Service Principal (Facade)**: El archivo principal del servicio (ej. `employee_service.py`) actúa como un punto de entrada único (Facade). No debe contener lógica de negocio compleja, sino delegar en módulos especializados.
- **Módulos Especializados**: La lógica se divide en archivos separados dentro de una carpeta `crud/` (o similar) según la operación CRUD:
  - `crud/*_creator.py`: Lógica de creación.
  - `crud/*_reader.py`: Lógica de lectura y búsqueda.
  - `crud/*_updater.py`: Lógica de actualización.
  - `crud/*_deleter.py`: Lógica de eliminación (si aplica).
    Esto facilita la pruebas unitarias, la lectura del código y permite que múltiples desarrolladores trabajen en distintas funcionalidades sin conflictos masivos.
