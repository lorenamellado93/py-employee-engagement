import sys
from ..services.employee_service import EmployeeService

class ConsoleUI:
    def __init__(self, service: EmployeeService):
        self.service = service

    def list_employees(self):
        print("\n" + "="*60)
        print(f"{'ID':<5} | {'NOMBRE':<25} | {'CARGO':<25}")
        print("-" * 60)
        
        employees = self.service.get_all_employees_summary()
        
        if not employees:
            print("No hay empleados registrados.")
        else:
            for emp in employees:
                print(f"{emp['id']:<5} | {emp['nombre']:<25} | {emp['cargo']:<25}")
        
        print("="*60 + "\n")

    def add_employee_ui(self):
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
            new_emp = self.service.create_employee(nombre, cargo, fecha_inicio, salario, fecha_fin)
            msg = f"\n[+] Empleado '{new_emp.nombre}' agregado con éxito (ID: {new_emp.id})."
            if new_emp.contratos:
                msg += f" Se creó el contrato inicial (ID: {new_emp.contratos[0].id})."
            print(msg)
        except Exception as e:
            print(f"\n[!] Error al agregar empleado: {e}")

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
            for e in matches:
                print(f"ID: {e.id} | Nombre: {e.nombre} | Cargo: {e.cargo}")
            
            try:
                sel_id = int(input("\nIngrese el ID del empleado que desea actualizar: ").strip())
                target_employee = next((e for e in matches if e.id == sel_id), None)
                if not target_employee:
                    print("[!] ID seleccionado no es inválido o no está en la lista de resultados.")
                    return
            except ValueError:
                print("[!] Entrada inválida.")
                return

        print(f"\n[+] Seleccionado: {target_employee.nombre} (ID: {target_employee.id})")
        
        while True:
            print(f"\n--- Modificando a {target_employee.nombre} ---")
            print("1. Modificar Nombre")
            print("2. Modificar Cargo")
            print("0. Volver al menú principal")
            
            sub_op = input("\nSeleccione una opción: ").strip()
            
            if sub_op == "1":
                nuevo_nombre = input("Nuevo nombre: ").strip()
                if nuevo_nombre:
                    self.service.update_employee(target_employee.id, nombre=nuevo_nombre)
                    print("[+] Nombre actualizado.")
                    target_employee.nombre = nuevo_nombre # Actualizar referencia local para visualización
                else:
                    print("[!] El nombre no puede estar vacío.")
                    
            elif sub_op == "2":
                nuevo_cargo = input("Nuevo cargo: ").strip()
                if nuevo_cargo:
                    self.service.update_employee(target_employee.id, cargo=nuevo_cargo)
                    print("[+] Cargo actualizado.")
                    target_employee.cargo = nuevo_cargo # Actualizar referencia local
                else:
                    print("[!] El cargo no puede estar vacío.")
                    
            elif sub_op == "0":
                break
            else:
                print("[!] Opción inválida.")

    def show_menu(self):
        print("\n--- DIRECTORIO DE EMPLEADOS ---")
        print("1. Listar empleados")
        print("2. Agregar empleado")
        print("3. Actualizar empleado")
        print("0. Salir")

    def run(self):
        acciones = {
            "1": self.list_employees,
            "2": self.add_employee_ui,
            "3": self.update_employee_ui,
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
