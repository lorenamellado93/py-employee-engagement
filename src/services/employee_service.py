from typing import List, Dict, Optional
from ..models.employee import Employee
from ..persistence.repository import EmployeeRepository
from .employee_crud.employee_creator import EmployeeCreator
from .employee_crud.employee_reader import EmployeeReader
from .employee_crud.employee_updater import EmployeeUpdater
from .employee_crud.employee_deleter import EmployeeDeleter
from .contract_crud.contract_creator import ContractCreator
from .contract_crud.contract_reader import ContractReader
from .contract_crud.contract_updater import ContractUpdater
from ..models.employee import Contract

class EmployeeService:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository
        self.creator = EmployeeCreator(repository)
        self.reader = EmployeeReader(repository)
        self.updater = EmployeeUpdater(repository)
        self.deleter = EmployeeDeleter(repository)
        self.contract_creator = ContractCreator(repository)
        self.contract_reader = ContractReader(repository)
        self.contract_updater = ContractUpdater(repository)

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

    def delete_employee(self, employee_id: int) -> bool:
        return self.deleter.delete_employee(employee_id)

    def add_contract_to_employee(self, employee_id: int, 
                                 fecha_inicio: str, 
                                 salario: float, 
                                 fecha_fin: Optional[str] = None) -> Optional[Employee]:
        return self.contract_creator.add_contract_to_employee(employee_id, fecha_inicio, salario, fecha_fin)

    def get_employee_active_contract(self, employee_id: int) -> Optional[Contract]:
        return self.contract_reader.get_active_contract(employee_id)

    def end_employee_contract(self, employee_id: int, contract_id: int, fecha_fin: str) -> bool:
        return self.contract_updater.end_contract(employee_id, contract_id, fecha_fin)

    def get_all_active_contracts(self) -> list:
        return self.contract_reader.get_all_active_contracts()

    def get_all_expired_contracts(self) -> list:
        return self.contract_reader.get_all_expired_contracts()

    def update_contract_details(self, employee_id: int, contract_id: int, 
                                salario: Optional[float] = None, 
                                fecha_fin: Optional[str] = None) -> bool:
        return self.contract_updater.update_contract_details(employee_id, contract_id, salario, fecha_fin)
