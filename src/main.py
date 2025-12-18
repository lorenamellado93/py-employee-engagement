import os
import sys

# Ajustar PYTHONPATH para permitir importaciones relativas desde src
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.persistence.repository import EmployeeRepository
from src.services.employee_service import EmployeeService
from src.ui.console_main import ConsoleUI

def main():
    # Configuración de dependencias
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_file = os.path.join(base_dir, 'data', 'empleados.json')
    
    repository = EmployeeRepository(data_file)
    service = EmployeeService(repository)
    ui = ConsoleUI(service)
    
    # Iniciar aplicación
    ui.run()

if __name__ == "__main__":
    main()
