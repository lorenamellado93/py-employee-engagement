from typing import Optional
from ...models.employee import Employee
from ...persistence.repository import EmployeeRepository

class EmployeeUpdater:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def update_employee(self, employee_id: int, nombre: Optional[str] = None, cargo: Optional[str] = None) -> Optional[Employee]:
        employees = self.repository.load_all()
        employee = next((e for e in employees if e.id == employee_id), None)
        
        if not employee:
            return None
            
        if nombre:
            employee.nombre = nombre
        if cargo:
            employee.cargo = cargo
            
        self.repository.save_all(employees)
        return employee
