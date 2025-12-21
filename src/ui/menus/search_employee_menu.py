from ..ui_utils import display_detailed_employee

def show_search_employee_ui(service):
    print("\n--- BUSCAR EMPLEADO ---")
    query = input("Ingrese ID o Nombre del empleado: ").strip()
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
            sel_idx = int(input("\nSeleccione el número del empleado que desea ver: ").strip())
            if 1 <= sel_idx <= len(matches):
                target_employee = matches[sel_idx - 1]
            else:
                print(f"[!] El número debe estar entre 1 y {len(matches)}.")
                return
        except ValueError:
            print("[!] Entrada inválida. Por favor, introduzca un número.")
            return

    display_detailed_employee(target_employee)
