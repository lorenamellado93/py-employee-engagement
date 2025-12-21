from typing import Optional
from ...models.employee import Employee, Contract
from ...persistence.repository import EmployeeRepository

class ContractReader:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def get_active_contract(self, employee_id: int) -> Optional[Contract]:
        employees = self.repository.load_all()
        target_employee = next((e for e in employees if e.id == employee_id), None)
        if not target_employee:
            return None
        return next((c for c in target_employee.contratos if not c.fecha_fin), None)

    def get_all_active_contracts(self) -> list:
        employees = self.repository.load_all()
        active_contracts = []
        for emp in employees:
            for c in emp.contratos:
                if not c.fecha_fin:
                    active_contracts.append({
                        "employee_id": emp.id,
                        "empleado": emp.nombre, 
                        "contrato": c
                    })
        return active_contracts

    def get_all_expired_contracts(self) -> list:
        employees = self.repository.load_all()
        expired_contracts = []
        for emp in employees:
            for c in emp.contratos:
                if c.fecha_fin:
                    expired_contracts.append({
                        "employee_id": emp.id,
                        "empleado": emp.nombre, 
                        "contrato": c
                    })
        return expired_contracts
