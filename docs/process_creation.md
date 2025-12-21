# Proceso de Creación del Proyecto

Este documento detalla el viaje de desarrollo de la aplicación "Directorio de Empleados y Contratos", desde su concepción inicial hasta las fases finales de refactorización y aseguramiento de calidad.

## 1. Fase Inicial: Cimentación y Estructura

El proyecto comenzó con la definición de un modelo de datos robusto y una capa de persistencia simple pero efectiva.

- **Modelos**: Se utilizaron `dataclasses` para definir `Employee` y `Contract`, asegurando tipos consistentes.
- **Persistencia**: Se implementó `EmployeeRepository` para manejar la lectura y escritura en archivos JSON, permitiendo la persistencia de datos sin necesidad de una base de datos compleja.

## 2. Fase de Implementación Incremental

El desarrollo se llevó a cabo siguiendo un enfoque de "Pair Programming" con IA, implementando funcionalidades una a una:

### Búsqueda y Visualización

- Se añadió la capacidad de buscar empleados por múltiples criterios (ID o nombre).
- Se implementó la visualización de perfiles detallados, incluyendo el historial de contratos para dar una visión 360 del empleado.

### Gestión de Contratos

- Se desarrollaron filtros globales para distinguir entre contratos **Activos** y **Vencidos**.
- Se introdujo una funcionalidad de **Edición Selectiva**, permitiendo a los administradores corregir salarios o establecer fechas de fin directamente desde las listas filtradas.

## 3. Fase de Refactorización y Abstracción

A medida que el proyecto crecía, se hizo necesaria una limpieza arquitectónica para evitar el "Big Ball of Mud".

- **Capa de Servicios**: Se abstrajo la lógica de negocio de la UI, creando servicios especializados (`ContractReader`, `ContractUpdater`, `EmployeeService`).
- **Desacoplamiento de la UI**: El archivo original `console_main.py` fue fragmentado. Se crearon módulos independientes en `src/ui/menus/` para cada funcionalidad, dejando el archivo principal únicamente como un orquestador de menús.
- **Utilerías Compartidas**: Se extrajeron funciones de formateo a `ui_utils.py` para reutilización y coherencia visual en las tablas de consola.

## 4. Fase de Aseguramiento de Calidad (Testing)

Finalmente, se estableció un plan de pruebas para garantizar que las futuras modificaciones no rompan la funcionalidad existente.

- **Suite de Pruebas**: Se implementaron 9 pruebas unitarias utilizando el marco estándar `unittest` de Python.
- **Cobertura**: Las pruebas cubren desde la persistencia en el repositorio hasta la lógica de búsqueda y actualización de contratos en los servicios.

## 5. Documentación Final

Se unificó todo el conocimiento en un `README.md` exhaustivo y este documento de proceso, asegurando que cualquier nuevo desarrollador pueda entender no solo **qué** hace el sistema, sino **cómo** y **por qué** fue construido así.

---

_Este proyecto demuestra la efectividad de una arquitectura por capas y la importancia de la refactorización constante en el desarrollo de software._
