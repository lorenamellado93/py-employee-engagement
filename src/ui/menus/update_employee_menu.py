def show_update_submenu(service, target_employee):
    """
    Muestra el submenú para actualizar los datos de un empleado específico.
    """
    while True:
        print(f"\n--- Modificando a {target_employee.nombre} ---")
        print("1. Modificar Nombre")
        print("2. Modificar Cargo")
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
                
        elif sub_op == "0":
            break
        else:
            print("[!] Opción inválida.")
