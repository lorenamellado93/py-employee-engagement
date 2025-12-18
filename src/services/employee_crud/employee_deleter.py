from ...persistence.repository import EmployeeRepository

class EmployeeDeleter:
    def __init__(self, repository: EmployeeRepository):
        self.repository = repository

    def delete_employee(self, employee_id: int) -> bool:
        """
        Elimina un empleado por su ID.
        Retorna True si el empleado fue eliminado, False si no se encontró.
        """
        employees = self.repository.load_all()
        # Filtrar el empleado a eliminar
        initial_count = len(employees)
        employees = [e for e in employees if e.id != employee_id]
        
        if len(employees) == initial_count:
            return False
            
        self.repository.save_all(employees)
        return True
