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

### Requisitos

- Python 3.x instalado.

### Ejecutar la Aplicación

Para iniciar el sistema, use el siguiente comando desde la raíz del proyecto:

```bash
python3 main.py
```

### Ejecutar las Pruebas

Para correr la suite de pruebas unitarias:

```bash
PYTHONPATH=. python3 -m unittest discover tests
```

## 📖 Guía de Navegación (Menús)

La aplicación utiliza un sistema de menús interactivos para facilitar la gestión:

### 1. Menú Principal

- **Listar empleados**: Muestra una tabla resumen con ID, Nombre y Cargo.
- **Agregar empleado**: Formulario interactivo para registrar un nuevo empleado y, opcionalmente, su primer contrato.
- **Actualizar empleado**: Permite buscar un empleado y acceder a su **Submenú de Edición**.
- **Eliminar empleado**: Busca y elimina de forma permanente a un empleado tras confirmación.
- **Buscar empleado**: Muestra el perfil detallado y el historial completo de contratos.
- **Filtrar contratos**: Acceso al listado global de contratos y su **Submenú de Gestión**.

### 2. Submenú de Edición de Empleado

Al seleccionar "Actualizar empleado", podrá:

- **Modificar Nombre/Cargo**: Actualiza los datos básicos.
- **Registrar Nuevo Contrato**: Permite añadir un contrato nuevo. Si ya existe uno activo, el sistema solicitará cerrarlo primero ingresando una fecha de fin.

### 3. Submenú de Filtrado y Edición de Contratos

Al seleccionar "Filtrar contratos", podrá elegir entre Activos o Vencidos. Tras ver la lista, podrá:

- **Seleccionar un contrato** por su número de índice.
- **Editar Salario**: Actualiza la remuneración del contrato seleccionado.
- **Editar Fecha de Fin**: Permite establecer o cambiar la fecha de finalización (lo que puede cambiar el estado de activo a vencido).

## 🧪 Pruebas Implementadas

- **Repositorio**: Verificación de guardado y carga correcta de JSON.
- **Búsqueda**: Validación de resultados por ID y por coincidencia de texto.
- **Filtros**: Comprobación de la lógica para identificar contratos activos vs. vencidos.
- **Actualizaciones**: Aseguramiento de que los cambios en contratos se persisten correctamente.

---

_Desarrollado como parte de la Actividad 01 de IA para Programar._
