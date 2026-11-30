"""Entrada: simulación verificable y menú de consola opcional."""
import argparse  # Selecciona el modo de ejecución.

from software_fj.gestion import Sistema  # Importa la fachada.
from software_fj.modelo import Asesoria, Equipo, Sala  # Servicios polimórficos.


def simular(sistema):
    """Cada caso declara el resultado esperado, incluidos los fallos intencionales."""
    casos = [
        ('01 Cliente válido', True, lambda: sistema.registrar_cliente('C1', 'Ana Pérez', 'ana@example.com', '3001234567')),
        ('02 Correo inválido', False, lambda: sistema.registrar_cliente('C2', 'Luis', 'sin-arroba', '3001234567')),
        ('03 Datos faltantes', False, lambda: sistema.registrar_cliente()),
        ('04 Cliente duplicado', False, lambda: sistema.registrar_cliente('C1', 'Ana', 'ana@example.com', '3001234567')),
        ('05 Sala válida', True, lambda: sistema.crear_servicio(Sala, 'S1', 'Sala A', 50000, 10)),
        ('06 Equipo válido', True, lambda: sistema.crear_servicio(Equipo, 'E1', 'Portátil', 40000, 'Computación')),
        ('07 Asesoría válida', True, lambda: sistema.crear_servicio(Asesoria, 'A1', 'Soporte', 80000, 'Python')),
        ('08 Tarifa negativa', False, lambda: sistema.crear_servicio(Sala, 'S2', 'Sala B', -1, 10)),
        ('09 Capacidad inválida', False, lambda: sistema.crear_servicio(Sala, 'S3', 'Sala C', 50000, 0)),
        ('10 Reserva válida', True, lambda: sistema.crear_reserva('R1', 'C1', 'S1', 2)),
        ('11 Confirmación', True, lambda: sistema.buscar(sistema.reservas, 'R1').confirmar()),
        ('12 Segunda pendiente', True, lambda: sistema.crear_reserva('R2', 'C1', 'S1', 1)),
        ('13 Recurso ocupado', False, lambda: sistema.buscar(sistema.reservas, 'R2').confirmar()),
        ('14 Impuesto inválido', False, lambda: sistema.buscar(sistema.reservas, 'R1').procesar('abc')),
        ('15 Procesamiento con impuesto y descuento', True, lambda: sistema.buscar(sistema.reservas, 'R1').procesar('0.19', '0.10')),
        ('16 Cancelar procesada', False, lambda: sistema.buscar(sistema.reservas, 'R1').cancelar()),
        ('17 Cliente inexistente', False, lambda: sistema.crear_reserva('R3', 'NO', 'E1', 1)),
        ('18 Duración fraccionaria incorrecta', False, lambda: sistema.crear_reserva('R4', 'C1', 'E1', 1.5)),
        ('19 Reserva equipo', True, lambda: sistema.crear_reserva('R5', 'C1', 'E1', 2)),
        ('20 Confirmar equipo', True, lambda: sistema.buscar(sistema.reservas, 'R5').confirmar()),
        ('21 Cancelar equipo', True, lambda: sistema.buscar(sistema.reservas, 'R5').cancelar()),
        ('22 Reserva asesoría', True, lambda: sistema.crear_reserva('R6', 'C1', 'A1', 1.5)),
        ('23 Confirmar asesoría', True, lambda: sistema.buscar(sistema.reservas, 'R6').confirmar()),
        ('24 Procesar asesoría', True, lambda: sistema.buscar(sistema.reservas, 'R6').procesar()),
        ('25 Parámetro faltante en cálculo', False, lambda: sistema.buscar(sistema.servicios, 'A1').calcular_costo()),
        ('26 Continuidad: cálculo base', True, lambda: sistema.buscar(sistema.servicios, 'S1').calcular_costo(2)),
    ]
    coincidencias = 0  # Cuenta comportamientos correctos, no solo operaciones exitosas.
    for etiqueta, esperado, operacion in casos:
        exito, resultado = sistema.ejecutar(etiqueta, operacion)
        coincidencias += exito == esperado
        detalle = resultado.describir() if hasattr(resultado, 'describir') else resultado
        print(f'{etiqueta} | {"OK" if exito else "ERROR CONTROLADO"} | {detalle}')
    print(f'\nVerificación: {coincidencias}/{len(casos)} resultados esperados.')
    return coincidencias == len(casos)  # Permite detectar regresiones con el código de salida.


def menu(sistema):
    """Operación interactiva; cada entrada se valida dentro de la frontera segura."""
    while True:
        try:
            print('\n1 Cliente  2 Servicio  3 Reserva  4 Confirmar  5 Procesar  6 Cancelar  7 Listar  0 Salir')
            opcion = input('Opción: ').strip()
            if opcion == '0':
                return
            def accion(opcion):  # input y conversiones también quedan protegidos.
                if opcion == '1':
                    return sistema.registrar_cliente(input('ID: '), input('Nombre: '), input('Correo: '), input('Teléfono: '))
                if opcion == '2':
                    tipo = input('Tipo (sala/equipo/asesoria): ').strip().lower()
                    clases = {'sala': Sala, 'equipo': Equipo, 'asesoria': Asesoria}
                    if tipo not in clases:
                        raise ValueError('Tipo desconocido.')
                    ident, nombre, tarifa = input('ID: '), input('Nombre: '), input('Tarifa COP: ')
                    extra = input('Capacidad / tipo de equipo / especialidad: ')
                    return sistema.crear_servicio(clases[tipo], ident, nombre, tarifa, int(extra) if tipo == 'sala' else extra)
                if opcion == '3':
                    return sistema.crear_reserva(input('ID: '), input('ID cliente: '), input('ID servicio: '), input('Duración: '))
                if opcion in ('4', '5', '6'):
                    reserva = sistema.buscar(sistema.reservas, input('ID reserva: '))
                    if opcion == '4':
                        return reserva.confirmar()
                    if opcion == '6':
                        return reserva.cancelar()
                    return reserva.procesar(input('Impuesto (0 a 1): '), input('Descuento (0 a 1): '))
                if opcion == '7':
                    return '\n'.join(x.describir() for x in (*sistema.clientes, *sistema.servicios, *sistema.reservas))
                raise ValueError('Opción inválida.')
            exito, resultado = sistema.ejecutar(f'Menú {opcion}', accion, opcion)
            print('OK' if exito else 'ERROR CONTROLADO', resultado.describir() if hasattr(resultado, 'describir') else resultado)
            if not exito and str(resultado).startswith('EOFError:'):
                return  # Evita repetir indefinidamente cuando la entrada se cierra.
        except (EOFError, KeyboardInterrupt):
            print('\nSesión finalizada.')
            return


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Software FJ: gestión en memoria.')
    parser.add_argument('--menu', action='store_true', help='Inicia una sesión interactiva vacía.')
    parser.add_argument('--log', default='logs/sistema.log', help='Ruta del archivo de eventos.')
    argumentos = parser.parse_args()
    sistema = Sistema(argumentos.log)
    if argumentos.menu:
        menu(sistema)
    else:
        raise SystemExit(0 if simular(sistema) else 1)