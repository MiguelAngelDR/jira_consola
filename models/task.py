from dataclasses import dataclass

@dataclass
class TareaJira():
    key: str
    titulo: str
    descripcion: str
    estado: str
    asignado: bool = False

    def __str__(self):
        return f"[{self.key}] {self.titulo} - Asignado: {self.asignado}"

    @property
    def ver_estado(self):
        return self.estado

