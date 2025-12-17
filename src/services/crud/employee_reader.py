import unicodedata
from typing import List, Dict
from ...models.employee import Employee
from ...persistence.repository import EmployeeRepository

class EmployeeReader:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def get_all_employees_summary(self) -> List[Dict[str, str]]:
        """
        Retorna una lista simplificada de empleados con id, nombre y cargo.
        """
        employees = self.repository.load_all()
        return [
            {"id": e.id, "nombre": e.nombre, "cargo": e.cargo}
            for e in employees
        ]

    def find_employees_by_query(self, query: str) -> List[Employee]:
        employees = self.repository.load_all()
        # Intentar buscar por ID exacto si es un número
        if query.isdigit():
            emp_id = int(query)
            match = next((e for e in employees if e.id == emp_id), None)
            if match:
                return [match]
        
        # Función interna para normalizar (quitar acentos y minúsculas)
        def normalize(text: str) -> str:
            return unicodedata.normalize('NFKD', text).encode('ASCII', 'ignore').decode('utf-8').lower()

        # Buscar por nombre (normalizado)
        query_norm = normalize(query)
        return [e for e in employees if query_norm in normalize(e.nombre)]
