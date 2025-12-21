from typing import Optional
from ...models.employee import Employee, Contract
from ...persistence.repository import EmployeeRepository

class ContractCreator:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def add_contract_to_employee(self, employee_id: int, 
                                 fecha_inicio: str, 
                                 salario: float, 
                                 fecha_fin: Optional[str] = None) -> Optional[Employee]:
        employees = self.repository.load_all()
        
        # Buscar al empleado
        target_employee = None
        for emp in employees:
            if emp.id == employee_id:
                target_employee = emp
                break
        
        if not target_employee:
            return None

        # Calcular nuevo ID de contrato
        max_contract_id = 0
        for emp in employees:
            for c in emp.contratos:
                if c.id > max_contract_id:
                    max_contract_id = c.id
        new_contract_id = max_contract_id + 1
        
        nuevo_contrato = Contract(
            id=new_contract_id,
            fecha_inicio=fecha_inicio,
            salario=salario,
            fecha_fin=fecha_fin
        )
        
        target_employee.contratos.append(nuevo_contrato)
        
        self.repository.save_all(employees)
        return target_employee
