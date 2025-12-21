import unittest
import tempfile
import shutil
import os
from src.persistence.repository import EmployeeRepository
from src.services.employee_service import EmployeeService
from src.models.employee import Employee, Contract

class TestEmployeeLogic(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.test_dir, "test_data.json")
        repo = EmployeeRepository(self.test_file)
        
        # Initial data
        emp1 = Employee(id=1, nombre="Juan Pérez", cargo="Dev", contratos=[
            Contract(id=101, fecha_inicio="2024-01-01", salario=50000.0)
        ])
        emp2 = Employee(id=2, nombre="Ana María", cargo="Analista", contratos=[
            Contract(id=102, fecha_inicio="2023-01-01", salario=40000.0, fecha_fin="2023-12-31")
        ])
        repo.save_all([emp1, emp2])
        self.service = EmployeeService(repo)

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_find_employees_by_query_id(self):
        results = self.service.find_employees_by_query("1")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].nombre, "Juan Pérez")

    def test_find_employees_by_query_name(self):
        results = self.service.find_employees_by_query("juan")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].id, 1)
        
        results = self.service.find_employees_by_query("maria")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].id, 2)

    def test_get_all_active_contracts(self):
        active = self.service.get_all_active_contracts()
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0]['contrato'].id, 101)

    def test_get_all_expired_contracts(self):
        expired = self.service.get_all_expired_contracts()
        self.assertEqual(len(expired), 1)
        self.assertEqual(expired[0]['contrato'].id, 102)

    def test_update_contract_details(self):
        success = self.service.update_contract_details(employee_id=1, contract_id=101, salario=60000.0)
        self.assertTrue(success)
        
        # Reload to verify
        emp = self.service.find_employees_by_query("1")[0]
        self.assertEqual(emp.contratos[0].salario, 60000.0)

    def test_update_contract_end_date(self):
        # Change active to expired
        success = self.service.update_contract_details(employee_id=1, contract_id=101, fecha_fin="2024-12-31")
        self.assertTrue(success)
        
        active = self.service.get_all_active_contracts()
        self.assertEqual(len(active), 0)
        
        expired = self.service.get_all_expired_contracts()
        self.assertEqual(len(expired), 2)

if __name__ == '__main__':
    unittest.main()
