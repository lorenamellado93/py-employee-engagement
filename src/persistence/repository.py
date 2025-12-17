import json
import os
from typing import List
from ..models.employee import Employee

class EmployeeRepository:
    def __init__(self, data_file: str):
        self.data_file = data_file

    def _load_raw_data(self) -> List[dict]:
        if not os.path.exists(self.data_file):
            return []
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def load_all(self) -> List[Employee]:
        raw_data = self._load_raw_data()
        return [Employee.from_dict(d) for d in raw_data]

    def save_all(self, employees: List[Employee]) -> None:
        data = [e.to_dict() for e in employees]
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
