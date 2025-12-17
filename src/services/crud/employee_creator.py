from typing import Optional
from ...models.employee import Employee, Contract
from ...persistence.repository import EmployeeRepository

class EmployeeCreator:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def create_employee(self, nombre: str, cargo: str, 
                        fecha_inicio: Optional[str] = None, 
                        salario: Optional[float] = None, 
                        fecha_fin: Optional[str] = None) -> Employee:
        employees = self.repository.load_all()
        
        # Calcular nuevo ID de empleado
        if not employees:
            new_emp_id = 1
        else:
            new_emp_id = max(e.id for e in employees) + 1

        # Lógica para contrato
        contratos_nuevos = []
        if fecha_inicio and salario:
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
            contratos_nuevos.append(nuevo_contrato)
            
        new_employee = Employee(
            id=new_emp_id, 
            nombre=nombre, 
            cargo=cargo, 
            contratos=contratos_nuevos
        )
        employees.append(new_employee)
        
        self.repository.save_all(employees)
        return new_employee
