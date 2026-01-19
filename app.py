from collections import deque  # estructura de cola eficiente para turnos
from dataclasses import dataclass  # ayuda a definir clases de datos simples
from datetime import datetime  # para marcar la hora de creación del turno
from typing import Dict, Deque, List  # indicar que tipo de datos se espera en variables, funciones o clases


@dataclass  # convierte la clase en un contenedor de datos ligero
class Turno:  # clase que representa un turno
    id: int  # identificador único del turno
    tipo: str  # 'normal' o 'prioritario'
    creado_en: str  # timestamp en formato legible
    estado: str  # 'pendiente', 'atendido' o 'cancelado'


class SistemaTurnos:  # lógica central del sistema de turnos
    def __init__(self) -> None:  # inicializador del sistema
        self._prox_id: int = 1  # siguiente id disponible para asignar turnos
        self._cola_prioritarios: Deque[int] = deque()  # cola de ids prioritarios
        self._cola_normales: Deque[int] = deque()  # cola de ids normales
        self._turnos: Dict[int, Turno] = {}  # mapa id -> Turno para consulta rápida

    def registrar_turno(self, tipo: str = "normal") -> Turno:  # registrar un nuevo turno
        nuevo_id = self._prox_id  # tomar el id disponible
        self._prox_id += 1  # incrementar para el próximo registro
        ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # generar timestamp legible
        turno = Turno(id=nuevo_id, tipo=tipo, creado_en=ahora, estado="pendiente")  # crear instancia
        self._turnos[nuevo_id] = turno  # almacenar en el diccionario de turnos
        if tipo == "prioritario":  # si es prioritario
            self._cola_prioritarios.append(nuevo_id)  # añadir a la cola de prioritarios
        else:  # si no es prioritario
            self._cola_normales.append(nuevo_id)  # añadir a la cola de normales
        return turno  # devolver el turno creado

    def listar_pendientes(self) -> List[Turno]:  # devuelve lista de turnos pendientes ordenada
        resultado: List[Turno] = []  # lista resultado vacía
        for tid in list(self._cola_prioritarios):  # recorrer prioritarios por orden de llegada
            t = self._turnos.get(tid)  # obtener el id del turno
            if t and t.estado == "pendiente":  # verificar estado pendiente
                resultado.append(t)  # añadir a resultado
        for tid in list(self._cola_normales):  # recorrer normales por orden de llegada
            t = self._turnos.get(tid)  # obtener el id del turno
            if t and t.estado == "pendiente":  # verificar estado pendiente
                resultado.append(t)  # añadir a resultado
        return resultado  # devolver lista combinada con prioritarios primero

    def atender_siguiente(self) -> Turno:  # atiende y devuelve el siguiente turno disponible
        while self._cola_prioritarios:  # mientras haya ids en la cola de prioritarios
            tid = self._cola_prioritarios.popleft()  # obtener el primer id
            turno = self._turnos.get(tid)  # obtener el id Turno
            if turno is None:  # si no existe 
                continue  # saltar y seguir
            if turno.estado != "pendiente":  # si ya fue atendido o cancelado
                continue  # ignorar y seguir con la siguiente id
            turno.estado = "atendido"  # marcar como atendido
            return turno  # devolver el turno atendido
        while self._cola_normales:  # si no hay prioritarios, atender normales
            tid = self._cola_normales.popleft()  # obtener el primer id normal
            turno = self._turnos.get(tid)  # obtener el objeto Turno
            if turno is None:  # comprobación de seguridad
                continue  # seguir si hay inconsistencia
            if turno.estado != "pendiente":  # evitar atender cancelados o ya atendidos
                continue  # ignorar y continuar
            turno.estado = "atendido"  # marcar como atendido
            return turno  # devolver el turno atendido
        return None  # si no hay turnos disponibles devolver None

    def cancelar_turno(self, turno_id: int) -> bool:  # cancelar un turno por id
        turno = self._turnos.get(turno_id)  # obtener el turno
        if not turno:  # si no existe
            return False  # no se pudo cancelar
        if turno.estado != "pendiente":  # no cancelar si ya fue atendido o ya cancelado
            return False  # cancelar no permitido
        turno.estado = "cancelado"  # marcar como cancelado
        return True  # indicar éxito

    def obtener_turno(self, turno_id: int) -> Turno:  # obtener información de un turno
        return self._turnos.get(turno_id)  # devolver Turno o None


def mostrar_menu() -> None:  # función para mostrar las opciones al usuario
    print("\n--- Sistema de Gestión de Turnos ---")  # encabezado del menú
    print("1) Registrar turno normal")  # opción 1
    print("2) Registrar turno prioritario")  # opción 2
    print("3) Listar turnos pendientes")  # opción 3
    print("4) Atender siguiente turno")  # opción 4
    print("5) Cancelar turno por id")  # opción 5
    print("6) Mostrar todos los turnos (histórico) ")  # opción 6
    print("0) Salir")  # opción 0 para salir


def main() -> None:  # función principal que ejecuta el bucle de consola
    sistema = SistemaTurnos()  # crear instancia del sistema de turnos
    while True:  # bucle infinito hasta que el usuario decida salir
        mostrar_menu()  # mostrar menú en cada iteración
        opcion = input("Elija una opción: ")  # leer entrada del usuario
        if opcion == "1":  # registrar turno normal
            t = sistema.registrar_turno("normal")  # crear turno normal
            print(f"Turno registrado: id={t.id}, tipo={t.tipo}, creado_en={t.creado_en}")  # confirmar registro
        elif opcion == "2":  # registrar turno prioritario
            t = sistema.registrar_turno("prioritario")  # crear turno prioritario
            print(f"Turno prioritario registrado: id={t.id}, creado_en={t.creado_en}")  # confirmar registro
        elif opcion == "3":  # listar turnos pendientes
            pendientes = sistema.listar_pendientes()  # obtener lista de turnos pendientes
            if not pendientes:  # si la lista está vacía
                print("No hay turnos pendientes.")  # informar al usuario
            else:  # si hay pendientes
                print("Turnos pendientes (prioritarios primero):")  # encabezado
                for t in pendientes:  # iterar y mostrar cada turno
                    print(f"id={t.id} | tipo={t.tipo} | creado_en={t.creado_en} | estado={t.estado}")  # mostrar datos
        elif opcion == "4":  # atender siguiente turno
            atendido = sistema.atender_siguiente()  # intentar atender siguiente turno
            if not atendido:  # si no hay ningun turno
                print("No hay turnos para atender.")  # informar
            else:  # si se atendió uno
                print(f"Atendiendo turno id={atendido.id} tipo={atendido.tipo}")  # mostrar el atendido
        elif opcion == "5":  # cancelar turno
            try:  # manejo de errores al convertir a entero
                tid = int(input("Ingrese id del turno a cancelar: "))  # leer id desde entrada
            except ValueError:  # si no es número válido
                print("Id inválido.")  # informar error
                continue  # volver al menú
            ok = sistema.cancelar_turno(tid)  # intentar cancelar
            if ok:  # si se canceló correctamente
                print("Turno cancelado correctamente.")  # confirmar cancelación
            else:  # si no se pudo cancelar
                print("No se pudo cancelar el turno (no existe o ya atendido/cancelado).")  # informar
        elif opcion == "6":  # mostrar todos (histórico)
            todos = list(sistema._turnos.values())  # obtener todos los turnos registrados
            if not todos:  # si no hay ninguno
                print("No hay turnos registrados aún.")  # informar
            else:  # si existen turnos
                print("Histórico de turnos:")  # encabezado
                for t in sorted(todos, key=lambda x: x.id):  # orden por id ascendente
                    print(f"id={t.id} | tipo={t.tipo} | creado_en={t.creado_en} | estado={t.estado}")  # mostrar datos
        elif opcion == "0":  # salir del programa
            print("Saliendo...")  # mensaje de despedida
            break  # romper el bucle y terminar
        else:  # opción no reconocida
            print("Opción no válida, intente de nuevo.")  # pedir reintento


if __name__ == "__main__":  # punto de entrada cuando se ejecuta el archivo directamente
    main()  # ejecutar la función principal
