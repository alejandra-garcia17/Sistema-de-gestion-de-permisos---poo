
from core import MenuMixin
from controllers import (
    EmpleadoController,
    TipoPermisoController,
    PermisoController,
    EstadisticaController,
)


class Menu(MenuMixin):
    """
    Vista principal del sistema de permisos del personal.

    Hereda `MenuMixin` para reutilizar la lógica de presentación y
    navegación, evitando duplicar código de impresión en cada menú.
    """

    # ------------------------------------------------------------------ #
    # Opciones de cada menú definidas como constantes de clase.
    # Facilita su mantenimiento: si se agrega una opción nueva, solo
    # se toca la lista correspondiente, no el método de renderizado.
    # ------------------------------------------------------------------ #

    _OPCIONES_PRINCIPAL = [
        "1. Gestión de Empleados",
        "2. Gestión de Tipos de Permiso",
        "3. Gestión de Permisos",
        "4. Estadísticas",
        "0. Salir",
    ]

    _OPCIONES_EMPLEADOS = [
        "1. Registrar empleado",
        "2. Consultar empleados",
        "3. Eliminar empleado",
        "0. Volver",
    ]

    _OPCIONES_TIPOS = [
        "1. Registrar tipo de permiso",
        "2. Consultar tipos de permiso",
        "3. Eliminar tipo de permiso",
        "0. Volver",
    ]

    _OPCIONES_PERMISOS = [
        "1. Registrar permiso",
        "2. Consultar permisos",
        "3. Eliminar permiso",
        "0. Volver",
    ]

    def __init__(self):
        self._empleado_ctrl = EmpleadoController()
        self._tipo_ctrl = TipoPermisoController()

        self._permiso_ctrl = PermisoController(
            self._empleado_ctrl.empleados,
            self._tipo_ctrl.tipos,
        )

    # ------------------------------------------------------------------ #
    # Menú principal
    # ------------------------------------------------------------------ #

    def main_menu(self):
        while True:
            self.mostrar_menu("SISTEMA DE PERMISOS DEL PERSONAL", self._OPCIONES_PRINCIPAL)
            opcion = self.pedir_opcion()

            if opcion == "1":
                self._menu_empleados()
            elif opcion == "2":
                self._menu_tipos()
            elif opcion == "3":
                self._menu_permisos()
            elif opcion == "4":
                self._mostrar_estadisticas()
            elif opcion == "0":
                print("\n  Hasta luego.\n")
                break
            else:
                self.opcion_invalida()

    # ------------------------------------------------------------------ #
    # Submenús
    # ------------------------------------------------------------------ #

    def _menu_empleados(self):
        while True:
            self.mostrar_menu("GESTIÓN DE EMPLEADOS", self._OPCIONES_EMPLEADOS)
            opcion = self.pedir_opcion()

            if opcion == "1":
                self._empleado_ctrl.create()
            elif opcion == "2":
                self._empleado_ctrl.read()
            elif opcion == "3":
                self._empleado_ctrl.delete()
            elif opcion == "0":
                break
            else:
                self.opcion_invalida()

    def _menu_tipos(self):
        while True:
            self.mostrar_menu("GESTIÓN DE TIPOS DE PERMISO", self._OPCIONES_TIPOS)
            opcion = self.pedir_opcion()

            if opcion == "1":
                self._tipo_ctrl.create()
            elif opcion == "2":
                self._tipo_ctrl.read()
            elif opcion == "3":
                self._tipo_ctrl.delete()
            elif opcion == "0":
                break
            else:
                self.opcion_invalida()

    def _menu_permisos(self):
        while True:
            self.mostrar_menu("GESTIÓN DE PERMISOS", self._OPCIONES_PERMISOS)
            opcion = self.pedir_opcion()

            if opcion == "1":
                self._permiso_ctrl.create()
            elif opcion == "2":
                self._permiso_ctrl.read()
            elif opcion == "3":
                self._permiso_ctrl.delete()
            elif opcion == "0":
                break
            else:
                self.opcion_invalida()

    # ------------------------------------------------------------------ #
    # Estadísticas
    # ------------------------------------------------------------------ #

    def _mostrar_estadisticas(self):
        stats = EstadisticaController(
            self._empleado_ctrl.empleados,
            self._permiso_ctrl.permisos,
            self._tipo_ctrl.tipos,
        )
        stats.show()
        input("\n  Presione Enter para continuar...")
