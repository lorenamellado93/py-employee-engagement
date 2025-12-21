def show_list_employees(service):
    print("\n" + "="*60)
    print(f"{'ID':<5} | {'NOMBRE':<25} | {'CARGO':<25}")
    print("-" * 60)
    
    employees = service.get_all_employees_summary()
    
    if not employees:
        print("No hay empleados registrados.")
    else:
        for emp in employees:
            print(f"{emp['id']:<5} | {emp['nombre']:<25} | {emp['cargo']:<25}")
    
    print("="*60 + "\n")
