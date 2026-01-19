# Actividad de Programación
sistema de turnos por consola en Python. 

## Fase 1 — Modelado del problema
- Qué es un turno: Representación de una solicitud de atención identificada por un `id` único.

- Información mínima de un turno: 
`id`,
`tipo` ("normal" o "prioritario"),
`creado_en` (timestamp), 
`estado` ("pendiente", "atendido", "cancelado").

- Estados posibles: 
`pendiente`,(Turno en espera a ser atendido)
`atendido`,(Turno que ya fue atendido)
`cancelado`.(Turno que fue cancelado y no será atendido)

- Reglas para atender turnos: 
   los prioritarios se atienden antes que los normales, 
   dentro de cada tipo se respeta el orden de llegada, 
   no se atienden turnos cancelados o ya atendidos.

## Fase 2 — Funcionalidad básica implementada
- Registrar,cancelar un nuevo turno (normal o prioritario) a través del menú.
   Se genera un ID único.
   Se guarda el turno con estado pendiente.
   Se añade a la cola correspondiente según su tipo.

- Mostrar la lista de turnos pendientes (prioritarios primero).
   Se recorren primero los turnos prioritarios.
   Luego los turnos normales.
   Solo se muestran turnos con estado pendiente.

- Atender el siguiente turno disponible respetando prioridades y orden de llegada.
   Se atiende primero un turno prioritario si existe.
   Si no hay, se atiende un turno normal.
   El estado cambia a atendido.

## Fase 3 — Lógica avanzada implementada
- Turnos con prioridad alta: existe cola separada para prioritarios.
- Separación lógica: la clase `SistemaTurnos` contiene toda la lógica; la interfaz de consola está separada en `main`.
- Cancelación de turnos: se puede cancelar por `id` si el turno está en estado `pendiente`.
- Validaciones: el sistema evita atender turnos que no estén en estado `pendiente`.
- Prevención de errores: no se atienden turnos inexistentes. No se atienden turnos cancelados o ya atendidos. El sistema no falla si no hay turnos disponibles.


## Fase 4 — Casos límite y mejoras implementadas
## Casos límite y mejoras (implementadas / justificadas)
1. Manejo eficiente de muchos turnos: Se usan colas (deque) porque permiten agregar y quitar turnos rápidamente sin recorrer toda la lista. Además, los turnos se guardan en un diccionario, lo que permite encontrarlos de inmediato usando su ID.

2. Prevención de estados inconsistentes: comprobaciones antes de atender o cancelar, y limpieza de colas al atender (se ignoran entradas no pendientes).

3. Separación lógica/presentación: la lógica de negocio está encapsulada en `SistemaTurnos`, la consola maneja interacción solo.

## Estrategia básica de pruebas
- Probar registro múltiple de turnos normales y prioritarios, verificar orden de atención.
- Probar cancelación y asegurar que no se atiendan turnos cancelados.
- Probar comportamiento con colas vacías (no fallar, devolver mensajes apropiados).

## Qué mejoraría con más tiempo
- Persistencia: añadir almacenamiento en archivo o base de datos para mantener histórico entre ejecuciones.
- API/Interfaz gráfica: exponer la lógica mediante una API REST y una interfaz web ligera.
- Manejo de concurrencia: en un entorno real con múltiples operadoras se necesitaría control de concurrencia/locks o transacciones.



