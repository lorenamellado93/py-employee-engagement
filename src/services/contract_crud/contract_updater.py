from typing import Optional
from ...models.employee import Employee
from ...persistence.repository import EmployeeRepository

class ContractUpdater:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def end_contract(self, employee_id: int, contract_id: int, fecha_fin: str) -> bool:
        employees = self.repository.load_all()
        
        target_employee = None
        for emp in employees:
            if emp.id == employee_id:
                target_employee = emp
                break
        
        if not target_employee:
            return False

        contract_found = False
        for contrato in target_employee.contratos:
            if contrato.id == contract_id:
                contrato.fecha_fin = fecha_fin
                contract_found = True
                break
        
        if contract_found:
            self.repository.save_all(employees)
            return True
            
    def update_contract_details(self, employee_id: int, contract_id: int, 
                                salario: Optional[float] = None, 
                                fecha_fin: Optional[str] = None) -> bool:
        employees = self.repository.load_all()
        target_employee = next((e for e in employees if e.id == employee_id), None)
        
        if not target_employee:
            return False

        contract = next((c for c in target_employee.contratos if c.id == contract_id), None)
        if not contract:
            return False

        if salario is not None:
            contract.salario = salario
        if fecha_fin is not None:
            contract.fecha_fin = fecha_fin

        self.repository.save_all(employees)
        return True
