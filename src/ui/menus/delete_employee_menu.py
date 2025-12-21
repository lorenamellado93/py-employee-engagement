def show_delete_employee_ui(service):
    print("\n--- ELIMINAR EMPLEADO ---")
    query = input("Ingrese ID o Nombre del empleado a eliminar: ").strip()
    if not query:
        return

    matches = service.find_employees_by_query(query)
    
    if not matches:
        print(f"[!] No se encontraron empleados con el criterio '{query}'.")
        return
        
    target_employee = None
    if len(matches) == 1:
        target_employee = matches[0]
    else:
        print("\nSe encontraron múltiples empleados:")
        for idx, e in enumerate(matches, 1):
            print(f"{idx}. ID: {e.id} | Nombre: {e.nombre} | Cargo: {e.cargo}")
        
        try:
            sel_idx = int(input("\nSeleccione el número del empleado que desea eliminar: ").strip())
            if 1 <= sel_idx <= len(matches):
                target_employee = matches[sel_idx - 1]
            else:
                print(f"[!] El número debe estar entre 1 y {len(matches)}.")
                return
        except ValueError:
            print("[!] Entrada inválida. Por favor, introduzca un número.")
            return

    print(f"\n[!] ATENCIÓN: Está a punto de eliminar a: {target_employee.nombre} (ID: {target_employee.id})")
    confirm = input("¿Está seguro de que desea eliminar este empleado? (s/n): ").lower().strip()
    
    if confirm == 's':
        if service.delete_employee(target_employee.id):
            print(f"\n[+] Empleado '{target_employee.nombre}' eliminado con éxito.")
        else:
            print(f"\n[!] Error: No se pudo eliminar al empleado.")
    else:
        print("\nOperación cancelada.")
