# Directorio de Empleados y Contratos

Este proyecto es una aplicación de consola desarrollada en Python para administrar un directorio de empleados y sus respectivos contratos laborales. Utiliza un almacenamiento persistente basado en archivos JSON.

## 🚀 Características Principales

- **Gestión de Empleados**: Crear, listar, buscar, actualizar y eliminar empleados.
- **Búsqueda Avanzada**: Buscar empleados por ID o nombre (insensible a mayúsculas y acentos).
- **Perfiles Detallados**: Visualización completa de los datos del empleado junto con su historial de contratos.
- **Filtrado Global de Contratos**:
  - Listado de todos los **contratos activos**.
  - Listado de todos los **contratos vencidos**.
- **Edición Selectiva**: Permite seleccionar un contrato específico desde las listas filtradas para modificar su salario o fecha de finalización.
- **Arquitectura Limpia**: Código organizado en capas (Modelos, Servicios, Persistencia e Interfaz de Usuario) para mayor mantenibilidad.

## 🏗️ Estructura del Proyecto

```text
├── data/               # Archivos JSON de persistencia
├── src/
│   ├── models/         # Clases de dominio (Employee, Contract)
│   ├── persistence/    # Repositorio de datos
│   ├── services/       # Lógica de negocio (CRUD y filtrado)
│   └── ui/             # Interfaz de consola
│       ├── menus/      # Módulos especializados para cada opción del menú
│       └── console_main.py # Punto de entrada de la UI
├── tests/              # Suite de pruebas unitarias
└── main.py             # Script principal de inicio
```

## 🛠️ Instalación y Uso

### Ejecutar la Aplicación

Para iniciar el sistema, ejecuta:

```bash
python3 src/main.py
```

### Ejecutar las Pruebas

El proyecto incluye una suite de pruebas unitarias utilizando el módulo estándar `unittest`. Para ejecutarlas:

```bash
PYTHONPATH=. python3 -m unittest discover tests
```

## 🧪 Pruebas Implementadas

- **Repositorio**: Verificación de guardado y carga correcta de JSON.
- **Búsqueda**: Validación de resultados por ID y por coincidencia de texto.
- **Filtros**: Comprobación de la lógica para identificar contratos activos vs. vencidos.
- **Actualizaciones**: Aseguramiento de que los cambios en contratos se persisten correctamente.

---

_Desarrollado como parte de la Actividad 01 de IA para Programar._
