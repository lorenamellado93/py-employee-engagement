def display_detailed_employee(employee):
    print("\n" + "="*60)
    print(f"INFORMACIÓN DEL EMPLEADO (ID: {employee.id})")
    print("-" * 60)
    print(f"Nombre: {employee.nombre}")
    print(f"Cargo: {employee.cargo}")
    print("-" * 60)
    print("CONTRATOS:")
    if not employee.contratos:
        print("No tiene contratos registrados.")
    else:
        print(f"{'ID':<5} | {'INICIO':<12} | {'FIN':<12} | {'SALARIO':<10}")
        print("-" * 50)
        for c in employee.contratos:
            fecha_fin = c.fecha_fin if c.fecha_fin else "Indefinido"
            print(f"{c.id:<5} | {c.fecha_inicio:<12} | {fecha_fin:<12} | {c.salario:<10.2f}")
    print("="*60 + "\n")

def display_contract_list(contracts_data, title):
    print("\n" + "="*80)
    print(f"LISTADO DE CONTRATOS {title}")
    print("-" * 80)
    
    if not contracts_data:
        print(f"No hay contratos {title.lower()} registrados.")
    else:
        print(f"{'#':<3} | {'EMPLEADO':<22} | {'INICIO':<12} | {'FIN':<12} | {'SALARIO':<10}")
        print("-" * 80)
        for i, item in enumerate(contracts_data, 1):
            emp_name = item['empleado']
            c = item['contrato']
            fecha_fin = c.fecha_fin if c.fecha_fin else "Indefinido"
            print(f"{i:<3} | {emp_name:<22} | {c.fecha_inicio:<12} | {fecha_fin:<12} | {c.salario:<10.2f}")
    print("="*80 + "\n")
