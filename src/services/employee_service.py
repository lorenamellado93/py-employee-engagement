from typing import List, Dict, Optional
from ..models.employee import Employee
from ..persistence.repository import EmployeeRepository
from .crud.employee_creator import EmployeeCreator
from .crud.employee_reader import EmployeeReader
from .crud.employee_updater import EmployeeUpdater

class EmployeeService:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository
        self.creator = EmployeeCreator(repository)
        self.reader = EmployeeReader(repository)
        self.updater = EmployeeUpdater(repository)

    def get_all_employees_summary(self) -> List[Dict[str, str]]:
        """
        Retorna una lista simplificada de empleados con id, nombre y cargo.
        """
        return self.reader.get_all_employees_summary()

    def create_employee(self, nombre: str, cargo: str, 
                        fecha_inicio: Optional[str] = None, 
                        salario: Optional[float] = None, 
                        fecha_fin: Optional[str] = None) -> Employee:
        return self.creator.create_employee(nombre, cargo, fecha_inicio, salario, fecha_fin)

    def update_employee(self, employee_id: int, nombre: Optional[str] = None, cargo: Optional[str] = None) -> Optional[Employee]:
        return self.updater.update_employee(employee_id, nombre, cargo)

    def find_employees_by_query(self, query: str) -> List[Employee]:
        return self.reader.find_employees_by_query(query)
