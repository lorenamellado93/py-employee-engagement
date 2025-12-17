from typing import List, Optional
from dataclasses import dataclass, field

@dataclass
class Contract:
    id: int
    fecha_inicio: str
    salario: float
    fecha_fin: Optional[str] = None

@dataclass
class Employee:
    id: int
    nombre: str
    cargo: str
    contratos: List[Contract] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> 'Employee':
        contratos_data = data.get('contratos', [])
        contratos = [Contract(**c) for c in contratos_data]
        return cls(
            id=data['id'],
            nombre=data['nombre'],
            cargo=data['cargo'],
            contratos=contratos
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "cargo": self.cargo,
            "contratos": [c.__dict__ for c in self.contratos]
        }
