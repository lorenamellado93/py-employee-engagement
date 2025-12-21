from ..ui_utils import display_contract_list

def show_filter_contracts_ui(service):
    print("\n--- FILTRAR CONTRATOS ---")
    print("1. Ver contratos activos")
    print("2. Ver contratos vencidos")
    print("0. Volver")
    
    opcion = input("\nSeleccione una opción: ").strip()
    
    if opcion == "1":
        contracts = service.get_all_active_contracts()
        display_contract_list(contracts, "ACTIVOS")
        _handle_contract_selection(service, contracts)
    elif opcion == "2":
        contracts = service.get_all_expired_contracts()
        display_contract_list(contracts, "VENCIDOS")
        _handle_contract_selection(service, contracts)
    elif opcion == "0":
        return
    else:
        print(f"[!] Opción '{opcion}' no válida.")

def _handle_contract_selection(service, contracts):
    if not contracts:
        return
        
    try:
        sel = input("\nSeleccione el número del contrato que desea editar (o Enter para volver): ").strip()
        if not sel:
            return
            
        idx = int(sel) - 1
        if 0 <= idx < len(contracts):
            item = contracts[idx]
            show_edit_contract_submenu(service, item['employee_id'], item['contrato'], item['empleado'])
        else:
            print(f"[!] Selección fuera de rango (1-{len(contracts)}).")
    except ValueError:
        print("[!] Entrada inválida.")

def show_edit_contract_submenu(service, employee_id, contract, employee_name):
    while True:
        print(f"\n--- EDITANDO CONTRATO (ID: {contract.id}) DE {employee_name} ---")
        print(f"Salario actual: {contract.salario:.2f}")
        print(f"Fin actual: {contract.fecha_fin if contract.fecha_fin else 'Indefinido'}")
        print("-" * 40)
        print("1. Editar Salario")
        print("2. Editar Fecha de Fin")
        print("0. Finalizar edición")
        
        op = input("\nSeleccione una opción: ").strip()
        
        if op == "1":
            try:
                nuevo_salario = float(input("Nuevo salario: ").strip())
                if service.update_contract_details(employee_id, contract.id, salario=nuevo_salario):
                    print("[+] Salario actualizado.")
                    contract.salario = nuevo_salario
            except ValueError:
                print("[!] Salario inválido.")
        elif op == "2":
            nueva_fin = input("Nueva fecha de fin (YYYY-MM-DD o Enter para Indefinido): ").strip()
            if not nueva_fin:
                nueva_fin = None
            if service.update_contract_details(employee_id, contract.id, fecha_fin=nueva_fin):
                print("[+] Fecha de fin actualizada.")
                contract.fecha_fin = nueva_fin
        elif op == "0":
            break
        else:
            print("[!] Opción no válida.")
