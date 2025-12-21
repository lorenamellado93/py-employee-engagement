import sys
from ..services.employee_service import EmployeeService
from .menus.list_employees_menu import show_list_employees
from .menus.add_employee_menu import show_add_employee_ui
from .menus.update_employee_menu import show_update_submenu
from .menus.delete_employee_menu import show_delete_employee_ui
from .menus.search_employee_menu import show_search_employee_ui
from .menus.filter_contracts_menu import show_filter_contracts_ui

class ConsoleUI:
    def __init__(self, service: EmployeeService):
        self.service = service

    def list_employees(self):
        show_list_employees(self.service)

    def add_employee_ui(self):
        show_add_employee_ui(self.service)

    def update_employee_ui(self):
        print("\n--- ACTUALIZAR EMPLEADO ---")
        query = input("Ingrese ID o Nombre del empleado a actualizar: ").strip()
        if not query:
            return

        matches = self.service.find_employees_by_query(query)
        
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
                sel_idx = int(input("\nSeleccione el número del empleado que desea actualizar: ").strip())
                if 1 <= sel_idx <= len(matches):
                    target_employee = matches[sel_idx - 1]
                else:
                    print(f"[!] El número debe estar entre 1 y {len(matches)}.")
                    return
            except ValueError:
                print("[!] Entrada inválida. Por favor, introduzca un número.")
                return

        print(f"\n[+] Seleccionado: {target_employee.nombre} (ID: {target_employee.id})")
        show_update_submenu(self.service, target_employee)

    def delete_employee_ui(self):
        show_delete_employee_ui(self.service)

    def search_employee_ui(self):
        show_search_employee_ui(self.service)

    def filter_contracts_ui(self):
        show_filter_contracts_ui(self.service)

    def show_menu(self):
        print("\n--- DIRECTORIO DE EMPLEADOS ---")
        print("1. Listar empleados")
        print("2. Agregar empleado")
        print("3. Actualizar empleado")
        print("4. Eliminar empleado")
        print("5. Buscar empleado")
        print("6. Filtrar contratos")
        print("0. Salir")

    def run(self):
        acciones = {
            "1": self.list_employees,
            "2": self.add_employee_ui,
            "3": self.update_employee_ui,
            "4": self.delete_employee_ui,
            "5": self.search_employee_ui,
            "6": self.filter_contracts_ui,
            "0": self.exit_app
        }

        while True:
            self.show_menu()
            opcion = input("\nSeleccione una opción: ")
            
            accion = acciones.get(opcion)
            if accion:
                accion()
            else:
                print(f"\n[!] La opción '{opcion}' no es válida.")

    def exit_app(self):
        print("\nSaliendo del sistema...")
        sys.exit()
