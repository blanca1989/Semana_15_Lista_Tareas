from modelos.tarea import Tarea
from typing import List, Optional


class TareaServicio:
    def __init__(self):
        self._tareas: List[Tarea] = []

    def agregar_tarea(self, tarea: Tarea) -> None:
        # Validar duplicados por descripción
        if self._obtener_por_descripcion(tarea.descripcion):
            raise ValueError(f"La tarea '{tarea.descripcion}' ya existe.")

        self._tareas.append(tarea)

    def obtener_todas(self) -> List[Tarea]:
        return self._tareas

    def actualizar_tarea(self, tarea_actualizada: Tarea) -> None:
        for i, t in enumerate(self._tareas):
            if t.descripcion == tarea_actualizada.descripcion:
                self._tareas[i] = tarea_actualizada
                return

        raise ValueError("No se encontró la tarea para actualizar.")

    def eliminar_tarea(self, descripcion: str) -> None:
        tarea = self._obtener_por_descripcion(descripcion)
        if tarea:
            self._tareas.remove(tarea)
        else:
            raise ValueError("La tarea no existe o ya fue eliminada.")

    def completar_tarea(self, descripcion: str) -> None:
        tarea = self._obtener_por_descripcion(descripcion)
        if tarea:
            tarea.marcar_completada()
        else:
            raise ValueError("No se encontró la tarea.")

    def _obtener_por_descripcion(self, descripcion: str) -> Optional[Tarea]:
        for t in self._tareas:
            if t.descripcion == descripcion:
                return t
        return None