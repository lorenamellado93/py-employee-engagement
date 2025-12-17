from src.storage import load_data

def obtener_resumen_empleados():
    """
    Obtiene una lista resumida de todos los empleados.
    Retorna una lista de diccionarios con 'nombre' y 'cargo'.
    """
    datos = load_data()
    # Usamos una list comprehension para extraer solo los datos necesarios
    return [{"nombre": emp.get("nombre", "Sin Nombre"), "cargo": emp.get("cargo", "Sin Cargo")} for emp in datos]
