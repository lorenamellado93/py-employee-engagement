def show_update_submenu(service, target_employee):
    """
    Muestra el submenú para actualizar los datos de un empleado específico.
    """
    while True:
        print(f"\n--- Modificando a {target_employee.nombre} ---")
        print("1. Modificar Nombre")
        print("2. Modificar Cargo")
        print("3. Registrar Nuevo Contrato")
        print("0. Volver al menú principal")
        
        sub_op = input("\nSeleccione una opción: ").strip()
        
        if sub_op == "1":
            nuevo_nombre = input("Nuevo nombre: ").strip()
            if nuevo_nombre:
                service.update_employee(target_employee.id, nombre=nuevo_nombre)
                print("[+] Nombre actualizado.")
                target_employee.nombre = nuevo_nombre # Actualizar referencia local para visualización
            else:
                print("[!] El nombre no puede estar vacío.")
                
        elif sub_op == "2":
            nuevo_cargo = input("Nuevo cargo: ").strip()
            if nuevo_cargo:
                service.update_employee(target_employee.id, cargo=nuevo_cargo)
                print("[+] Cargo actualizado.")
                target_employee.cargo = nuevo_cargo # Actualizar referencia local
            else:
                print("[!] El cargo no puede estar vacío.")

        elif sub_op == "3":
            print("\n--- REGISTRAR NUEVO CONTRATO ---")
            
            # 1. Verificar si tiene contrato activo
            active_contract = service.get_employee_active_contract(target_employee.id)
            if active_contract:
                print(f"\n[!] El empleado ya tiene un contrato activo (ID: {active_contract.id}, Inicio: {active_contract.fecha_inicio}).")
                close_option = input("¿Desea finalizar el contrato activo para continuar? (s/n): ").lower().strip()
                if close_option != 's':
                    print("\nOperación cancelada. No se pueden tener dos contratos activos simultáneamente.")
                    continue
                
                fecha_fin_anterior = input(f"Fecha de fin para el contrato {active_contract.id} (YYYY-MM-DD): ").strip()
                if not fecha_fin_anterior:
                    print("[!] La fecha de fin es obligatoria para cerrar el contrato anterior.")
                    continue
                
                # Cerrar contrato anterior
                if service.end_employee_contract(target_employee.id, active_contract.id, fecha_fin_anterior):
                    print(f"[+] Contrato anterior (ID: {active_contract.id}) finalizado correctamente.")
                else:
                    print("[!] Error al finalizar el contrato anterior.")
                    continue

            # 2. Solicitar datos del nuevo contrato
            fecha_inicio = input("\nFecha de inicio del NUEVO contrato (YYYY-MM-DD): ").strip()
            if not fecha_inicio:
                print("[!] La fecha de inicio es obligatoria.")
                continue

            try:
                salario_input = input("Salario: ").strip()
                salario = float(salario_input)
            except ValueError:
                print("[!] Por favor ingrese un número válido para el salario.")
                continue
            
            fecha_fin = input("Fecha de fin (YYYY-MM-DD, presione Enter si es indefinido): ").strip()
            if not fecha_fin:
                fecha_fin = None

            try:
                emp_updated = service.add_contract_to_employee(target_employee.id, fecha_inicio, salario, fecha_fin)
                if emp_updated:
                    print(f"[+] Contrato registrado con éxito para {target_employee.nombre}.")
                    target_employee.contratos = emp_updated.contratos
                else:
                    print("[!] Error: No se pudo encontrar al empleado.")
            except Exception as e:
                print(f"[!] Error al registrar el contrato: {e}")
                
        elif sub_op == "0":
            break
        else:
            print("[!] Opción inválida.")
