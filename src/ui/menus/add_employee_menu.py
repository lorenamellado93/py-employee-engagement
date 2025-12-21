def show_add_employee_ui(service):
    print("\n--- AGREGAR NUEVO EMPLEADO ---")
    nombre = input("Nombre: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    cargo = input("Cargo: ").strip()
    if not cargo:
        print("El cargo no puede estar vacío.")
        return

    # Opción de agregar contrato
    fecha_inicio = None
    salario = None
    fecha_fin = None

    agregar_contrato = input("¿Desea agregar un contrato inicial? (s/n): ").lower().strip()
    if agregar_contrato == 's':
        fecha_inicio = input("Fecha de inicio (YYYY-MM-DD): ").strip()
        while True:
            try:
                salario_input = input("Salario: ").strip()
                salario = float(salario_input)
                break
            except ValueError:
                print("Por favor ingrese un número válido para el salario.")
        
        fecha_fin_input = input("Fecha de fin (YYYY-MM-DD, presione Enter si es indefinido): ").strip()
        if fecha_fin_input:
            fecha_fin = fecha_fin_input

    try:
        new_emp = service.create_employee(nombre, cargo, fecha_inicio, salario, fecha_fin)
        msg = f"\n[+] Empleado '{new_emp.nombre}' agregado con éxito (ID: {new_emp.id})."
        if new_emp.contratos:
            msg += f" Se creó el contrato inicial (ID: {new_emp.contratos[0].id})."
        print(msg)
    except Exception as e:
        print(f"\n[!] Error al agregar empleado: {e}")
