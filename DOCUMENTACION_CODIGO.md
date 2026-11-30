# Documentación de lectura línea por línea

Complementa los comentarios y docstrings del código. Los números corresponden a los archivos entregados.

## main.py

| Línea | Código | Función de la línea |
|---|---|---|
| 1 | `"""Entrada: simulación verificable y menú de consola opcional."""` | Documenta el propósito del módulo, clase o método. |
| 2 | `import argparse  # Selecciona el modo de ejecución.` | Importa las clases, funciones o módulos indicados. |
| 3 | `` | Separa bloques para facilitar la lectura. |
| 4 | `from software_fj.gestion import Sistema  # Importa la fachada.` | Importa las clases, funciones o módulos indicados. |
| 5 | `from software_fj.modelo import Asesoria, Equipo, Sala  # Servicios polimórficos.` | Importa las clases, funciones o módulos indicados. |
| 6 | `` | Separa bloques para facilitar la lectura. |
| 7 | `` | Separa bloques para facilitar la lectura. |
| 8 | `def simular(sistema):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 9 | `    """Cada caso declara el resultado esperado, incluidos los fallos intencionales."""` | Documenta el propósito del módulo, clase o método. |
| 10 | `    casos = [` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 11 | `        ('01 Cliente válido', True, lambda: sistema.registrar_cliente('C1', 'Ana Pérez', 'ana@example.com', '3001234567')),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 12 | `        ('02 Correo inválido', False, lambda: sistema.registrar_cliente('C2', 'Luis', 'sin-arroba', '3001234567')),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 13 | `        ('03 Datos faltantes', False, lambda: sistema.registrar_cliente()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 14 | `        ('04 Cliente duplicado', False, lambda: sistema.registrar_cliente('C1', 'Ana', 'ana@example.com', '3001234567')),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 15 | `        ('05 Sala válida', True, lambda: sistema.crear_servicio(Sala, 'S1', 'Sala A', 50000, 10)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 16 | `        ('06 Equipo válido', True, lambda: sistema.crear_servicio(Equipo, 'E1', 'Portátil', 40000, 'Computación')),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 17 | `        ('07 Asesoría válida', True, lambda: sistema.crear_servicio(Asesoria, 'A1', 'Soporte', 80000, 'Python')),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 18 | `        ('08 Tarifa negativa', False, lambda: sistema.crear_servicio(Sala, 'S2', 'Sala B', -1, 10)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 19 | `        ('09 Capacidad inválida', False, lambda: sistema.crear_servicio(Sala, 'S3', 'Sala C', 50000, 0)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 20 | `        ('10 Reserva válida', True, lambda: sistema.crear_reserva('R1', 'C1', 'S1', 2)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 21 | `        ('11 Confirmación', True, lambda: sistema.buscar(sistema.reservas, 'R1').confirmar()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 22 | `        ('12 Segunda pendiente', True, lambda: sistema.crear_reserva('R2', 'C1', 'S1', 1)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 23 | `        ('13 Recurso ocupado', False, lambda: sistema.buscar(sistema.reservas, 'R2').confirmar()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 24 | `        ('14 Impuesto inválido', False, lambda: sistema.buscar(sistema.reservas, 'R1').procesar('abc')),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 25 | `        ('15 Procesamiento con impuesto y descuento', True, lambda: sistema.buscar(sistema.reservas, 'R1').procesar('0.19', '0.10')),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 26 | `        ('16 Cancelar procesada', False, lambda: sistema.buscar(sistema.reservas, 'R1').cancelar()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 27 | `        ('17 Cliente inexistente', False, lambda: sistema.crear_reserva('R3', 'NO', 'E1', 1)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 28 | `        ('18 Duración fraccionaria incorrecta', False, lambda: sistema.crear_reserva('R4', 'C1', 'E1', 1.5)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 29 | `        ('19 Reserva equipo', True, lambda: sistema.crear_reserva('R5', 'C1', 'E1', 2)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 30 | `        ('20 Confirmar equipo', True, lambda: sistema.buscar(sistema.reservas, 'R5').confirmar()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 31 | `        ('21 Cancelar equipo', True, lambda: sistema.buscar(sistema.reservas, 'R5').cancelar()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 32 | `        ('22 Reserva asesoría', True, lambda: sistema.crear_reserva('R6', 'C1', 'A1', 1.5)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 33 | `        ('23 Confirmar asesoría', True, lambda: sistema.buscar(sistema.reservas, 'R6').confirmar()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 34 | `        ('24 Procesar asesoría', True, lambda: sistema.buscar(sistema.reservas, 'R6').procesar()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 35 | `        ('25 Parámetro faltante en cálculo', False, lambda: sistema.buscar(sistema.servicios, 'A1').calcular_costo()),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 36 | `        ('26 Continuidad: cálculo base', True, lambda: sistema.buscar(sistema.servicios, 'S1').calcular_costo(2)),` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 37 | `    ]` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 38 | `    coincidencias = 0  # Cuenta comportamientos correctos, no solo operaciones exitosas.` | Cuenta comportamientos correctos, no solo operaciones exitosas. |
| 39 | `    for etiqueta, esperado, operacion in casos:` | Repite operaciones sobre la colección o condición indicada. |
| 40 | `        exito, resultado = sistema.ejecutar(etiqueta, operacion)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 41 | `        coincidencias += exito == esperado` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 42 | `        detalle = resultado.describir() if hasattr(resultado, 'describir') else resultado` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 43 | `        print(f'{etiqueta} \| {"OK" if exito else "ERROR CONTROLADO"} \| {detalle}')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 44 | `    print(f'\nVerificación: {coincidencias}/{len(casos)} resultados esperados.')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 45 | `    return coincidencias == len(casos)  # Permite detectar regresiones con el código de salida.` | Devuelve el resultado indicado y termina la función. |
| 46 | `` | Separa bloques para facilitar la lectura. |
| 47 | `` | Separa bloques para facilitar la lectura. |
| 48 | `def menu(sistema):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 49 | `    """Operación interactiva; cada entrada se valida dentro de la frontera segura."""` | Documenta el propósito del módulo, clase o método. |
| 50 | `    while True:` | Repite operaciones sobre la colección o condición indicada. |
| 51 | `        try:` | Inicia un bloque protegido frente a excepciones. |
| 52 | `            print('\n1 Cliente  2 Servicio  3 Reserva  4 Confirmar  5 Procesar  6 Cancelar  7 Listar  0 Salir')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 53 | `            opcion = input('Opción: ').strip()` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 54 | `            if opcion == '0':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 55 | `                return` | Devuelve el resultado indicado y termina la función. |
| 56 | `            def accion(opcion):  # input y conversiones también quedan protegidos.` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 57 | `                if opcion == '1':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 58 | `                    return sistema.registrar_cliente(input('ID: '), input('Nombre: '), input('Correo: '), input('Teléfono: '))` | Devuelve el resultado indicado y termina la función. |
| 59 | `                if opcion == '2':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 60 | `                    tipo = input('Tipo (sala/equipo/asesoria): ').strip().lower()` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 61 | `                    clases = {'sala': Sala, 'equipo': Equipo, 'asesoria': Asesoria}` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 62 | `                    if tipo not in clases:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 63 | `                        raise ValueError('Tipo desconocido.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 64 | `                    ident, nombre, tarifa = input('ID: '), input('Nombre: '), input('Tarifa COP: ')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 65 | `                    extra = input('Capacidad / tipo de equipo / especialidad: ')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 66 | `                    return sistema.crear_servicio(clases[tipo], ident, nombre, tarifa, int(extra) if tipo == 'sala' else extra)` | Devuelve el resultado indicado y termina la función. |
| 67 | `                if opcion == '3':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 68 | `                    return sistema.crear_reserva(input('ID: '), input('ID cliente: '), input('ID servicio: '), input('Duración: '))` | Devuelve el resultado indicado y termina la función. |
| 69 | `                if opcion in ('4', '5', '6'):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 70 | `                    reserva = sistema.buscar(sistema.reservas, input('ID reserva: '))` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 71 | `                    if opcion == '4':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 72 | `                        return reserva.confirmar()` | Devuelve el resultado indicado y termina la función. |
| 73 | `                    if opcion == '6':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 74 | `                        return reserva.cancelar()` | Devuelve el resultado indicado y termina la función. |
| 75 | `                    return reserva.procesar(input('Impuesto (0 a 1): '), input('Descuento (0 a 1): '))` | Devuelve el resultado indicado y termina la función. |
| 76 | `                if opcion == '7':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 77 | `                    return '\n'.join(x.describir() for x in (*sistema.clientes, *sistema.servicios, *sistema.reservas))` | Devuelve el resultado indicado y termina la función. |
| 78 | `                raise ValueError('Opción inválida.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 79 | `            exito, resultado = sistema.ejecutar(f'Menú {opcion}', accion, opcion)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 80 | `            print('OK' if exito else 'ERROR CONTROLADO', resultado.describir() if hasattr(resultado, 'describir') else resultado)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 81 | `            if not exito and str(resultado).startswith('EOFError:'):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 82 | `                return  # Evita repetir indefinidamente cuando la entrada se cierra.` | Devuelve el resultado indicado y termina la función. |
| 83 | `        except (EOFError, KeyboardInterrupt):` | Captura los tipos de excepción indicados y conserva el error cuando se usa as. |
| 84 | `            print('\nSesión finalizada.')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 85 | `            return` | Devuelve el resultado indicado y termina la función. |
| 86 | `` | Separa bloques para facilitar la lectura. |
| 87 | `` | Separa bloques para facilitar la lectura. |
| 88 | `if __name__ == '__main__':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 89 | `    parser = argparse.ArgumentParser(description='Software FJ: gestión en memoria.')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 90 | `    parser.add_argument('--menu', action='store_true', help='Inicia una sesión interactiva vacía.')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 91 | `    parser.add_argument('--log', default='logs/sistema.log', help='Ruta del archivo de eventos.')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 92 | `    argumentos = parser.parse_args()` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 93 | `    sistema = Sistema(argumentos.log)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 94 | `    if argumentos.menu:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 95 | `        menu(sistema)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 96 | `    else:` | Camino alternativo de una condición o camino exitoso de un try, según el bloque. |
| 97 | `        raise SystemExit(0 if simular(sistema) else 1)` | Lanza el error indicado; from conserva su causa cuando está presente. |

## software_fj/__init__.py

| Línea | Código | Función de la línea |
|---|---|---|
| 1 | `"""Software FJ: paquete del sistema de gestión sin base de datos."""` | Documenta el propósito del módulo, clase o método. |

## software_fj/gestion.py

| Línea | Código | Función de la línea |
|---|---|---|
| 1 | `"""Control de operaciones, listas internas y registro tolerante a fallos."""` | Documenta el propósito del módulo, clase o método. |
| 2 | `import logging  # Registra eventos con fecha y trazas.` | Importa las clases, funciones o módulos indicados. |
| 3 | `import sys  # Permite avisar si el archivo de logs falla.` | Importa las clases, funciones o módulos indicados. |
| 4 | `from pathlib import Path  # Construye rutas portables.` | Importa las clases, funciones o módulos indicados. |
| 5 | `` | Separa bloques para facilitar la lectura. |
| 6 | `from .modelo import Cliente, DatosInvalidos, OperacionNoPermitida, Reserva, Servicio` | Importa las clases, funciones o módulos indicados. |
| 7 | `` | Separa bloques para facilitar la lectura. |
| 8 | `` | Separa bloques para facilitar la lectura. |
| 9 | `class Registro:` | Define una clase y su relación de herencia. |
| 10 | `    """Intenta registrar cada evento; avisa en stderr si falla el almacenamiento."""` | Documenta el propósito del módulo, clase o método. |
| 11 | `    def __init__(self, ruta='logs/sistema.log'):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 12 | `        self.ruta = Path(ruta)  # Solo se persisten logs, no entidades.` | Solo se persisten logs, no entidades. |
| 13 | `        self.respaldo = []  # Retiene eventos cuando el disco falla.` | Retiene eventos cuando el disco falla. |
| 14 | `` | Separa bloques para facilitar la lectura. |
| 15 | `    def escribir(self, nivel, mensaje):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 16 | `        entrada = logging.Formatter('%(asctime)s \| %(levelname)s \| %(message)s').format(` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 17 | `            logging.LogRecord('FJ', nivel, '', 0, mensaje, (), None))` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 18 | `        try:` | Inicia un bloque protegido frente a excepciones. |
| 19 | `            self.ruta.parent.mkdir(parents=True, exist_ok=True)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 20 | `            with self.ruta.open('a', encoding='utf-8') as archivo:` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 21 | `                archivo.write(entrada + '\n')  # Contexto cierra el archivo incluso con error.` | Contexto cierra el archivo incluso con error. |
| 22 | `        except OSError as causa:` | Captura los tipos de excepción indicados y conserva el error cuando se usa as. |
| 23 | `            self.respaldo.append(entrada)  # No pierde silenciosamente el evento.` | No pierde silenciosamente el evento. |
| 24 | `            print(f'AVISO: no se pudo escribir el log: {causa}', file=sys.stderr)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 25 | `` | Separa bloques para facilitar la lectura. |
| 26 | `` | Separa bloques para facilitar la lectura. |
| 27 | `class Sistema:` | Define una clase y su relación de herencia. |
| 28 | `    """Fachada: todas las operaciones públicas se ejecutan con ejecutar()."""` | Documenta el propósito del módulo, clase o método. |
| 29 | `    def __init__(self, ruta_log='logs/sistema.log'):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 30 | `        self.__clientes, self.__servicios, self.__reservas = [], [], []` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 31 | `        self.registro = Registro(ruta_log)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 32 | `` | Separa bloques para facilitar la lectura. |
| 33 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 34 | `    def clientes(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 35 | `        return tuple(self.__clientes)  # Impide modificar la lista interna desde fuera.` | Devuelve el resultado indicado y termina la función. |
| 36 | `` | Separa bloques para facilitar la lectura. |
| 37 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 38 | `    def servicios(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 39 | `        return tuple(self.__servicios)` | Devuelve el resultado indicado y termina la función. |
| 40 | `` | Separa bloques para facilitar la lectura. |
| 41 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 42 | `    def reservas(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 43 | `        return tuple(self.__reservas)` | Devuelve el resultado indicado y termina la función. |
| 44 | `` | Separa bloques para facilitar la lectura. |
| 45 | `    def ejecutar(self, etiqueta, operacion, *args, **kwargs):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 46 | `        """Devuelve (éxito, resultado); los errores no detienen las demás operaciones."""` | Documenta el propósito del módulo, clase o método. |
| 47 | `        self.registro.escribir(logging.INFO, f'INICIO {etiqueta}')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 48 | `        try:` | Inicia un bloque protegido frente a excepciones. |
| 49 | `            resultado = operacion(*args, **kwargs)  # También captura parámetros faltantes.` | También captura parámetros faltantes. |
| 50 | `        except Exception as error:  # Frontera de aplicación; no intercepta Ctrl+C ni SystemExit.` | Captura los tipos de excepción indicados y conserva el error cuando se usa as. |
| 51 | `            import traceback  # Incluye el encadenamiento completo.` | Importa las clases, funciones o módulos indicados. |
| 52 | `            self.registro.escribir(logging.ERROR, f'{etiqueta}: {traceback.format_exc()}')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 53 | `            return False, f'{type(error).__name__}: {error}'` | Devuelve el resultado indicado y termina la función. |
| 54 | `        else:` | Camino alternativo de una condición o camino exitoso de un try, según el bloque. |
| 55 | `            self.registro.escribir(logging.INFO, f'EXITO {etiqueta}')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 56 | `            return True, resultado` | Devuelve el resultado indicado y termina la función. |
| 57 | `        finally:` | Ejecuta el cierre tanto en éxito como en fallo. |
| 58 | `            self.registro.escribir(logging.INFO, f'FIN {etiqueta}')  # Se ejecuta en ambos caminos.` | Se ejecuta en ambos caminos. |
| 59 | `` | Separa bloques para facilitar la lectura. |
| 60 | `    def _agregar(self, lista, objeto, tipo):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 61 | `        if not isinstance(objeto, tipo):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 62 | `            raise DatosInvalidos(f'Se requiere una instancia de {tipo.__name__}.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 63 | `        if any(item.id == objeto.id for item in lista):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 64 | `            raise OperacionNoPermitida(f'Identificador duplicado: {objeto.id}.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 65 | `        lista.append(objeto)  # Inserción solo después de validar todo.` | Inserción solo después de validar todo. |
| 66 | `        return objeto` | Devuelve el resultado indicado y termina la función. |
| 67 | `` | Separa bloques para facilitar la lectura. |
| 68 | `    def registrar_cliente(self, *args, **kwargs):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 69 | `        return self._agregar(self.__clientes, Cliente(*args, **kwargs), Cliente)` | Devuelve el resultado indicado y termina la función. |
| 70 | `` | Separa bloques para facilitar la lectura. |
| 71 | `    def crear_servicio(self, clase, *args, **kwargs):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 72 | `        if not isinstance(clase, type) or not issubclass(clase, Servicio):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 73 | `            raise DatosInvalidos('La clase debe derivar de Servicio.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 74 | `        return self._agregar(self.__servicios, clase(*args, **kwargs), Servicio)` | Devuelve el resultado indicado y termina la función. |
| 75 | `` | Separa bloques para facilitar la lectura. |
| 76 | `    def buscar(self, coleccion, identificador):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 77 | `        for objeto in coleccion:  # Búsqueda sobre objetos en memoria.` | Repite operaciones sobre la colección o condición indicada. |
| 78 | `            if objeto.id == identificador:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 79 | `                return objeto` | Devuelve el resultado indicado y termina la función. |
| 80 | `        raise DatosInvalidos(f'No existe el identificador {identificador}.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 81 | `` | Separa bloques para facilitar la lectura. |
| 82 | `    def crear_reserva(self, identificador=None, cliente_id=None, servicio_id=None, duracion=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 83 | `        cliente = self.buscar(self.clientes, cliente_id)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 84 | `        servicio = self.buscar(self.servicios, servicio_id)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 85 | `        reserva = Reserva(identificador, cliente, servicio, duracion)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 86 | `        return self._agregar(self.__reservas, reserva, Reserva)` | Devuelve el resultado indicado y termina la función. |

## software_fj/modelo.py

| Línea | Código | Función de la línea |
|---|---|---|
| 1 | `"""Modelo de dominio: datos en memoria; solo los eventos se escriben en archivos."""` | Documenta el propósito del módulo, clase o método. |
| 2 | `import re  # Valida correos y teléfonos.` | Importa las clases, funciones o módulos indicados. |
| 3 | `from abc import ABC, abstractmethod  # Define contratos abstractos.` | Importa las clases, funciones o módulos indicados. |
| 4 | `from decimal import Decimal, InvalidOperation  # Evita imprecisiones monetarias.` | Importa las clases, funciones o módulos indicados. |
| 5 | `from typing import overload  # Documenta variantes de una misma operación.` | Importa las clases, funciones o módulos indicados. |
| 6 | `` | Separa bloques para facilitar la lectura. |
| 7 | `# La consola entrega cadenas; los cálculos también aceptan números.` | Comentario explicativo; no se ejecuta. |
| 8 | `EntradaNumerica = str \| int \| float \| Decimal \| None` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 9 | `` | Separa bloques para facilitar la lectura. |
| 10 | `` | Separa bloques para facilitar la lectura. |
| 11 | `class ErrorSistema(Exception):` | Define una clase y su relación de herencia. |
| 12 | `    """Base para los errores recuperables de Software FJ."""` | Documenta el propósito del módulo, clase o método. |
| 13 | `` | Separa bloques para facilitar la lectura. |
| 14 | `` | Separa bloques para facilitar la lectura. |
| 15 | `class DatosInvalidos(ErrorSistema):` | Define una clase y su relación de herencia. |
| 16 | `    """Un dato no satisface las reglas del dominio."""` | Documenta el propósito del módulo, clase o método. |
| 17 | `` | Separa bloques para facilitar la lectura. |
| 18 | `` | Separa bloques para facilitar la lectura. |
| 19 | `class OperacionNoPermitida(ErrorSistema):` | Define una clase y su relación de herencia. |
| 20 | `    """Transición de estado, duplicado o referencia no permitidos."""` | Documenta el propósito del módulo, clase o método. |
| 21 | `` | Separa bloques para facilitar la lectura. |
| 22 | `` | Separa bloques para facilitar la lectura. |
| 23 | `class ServicioNoDisponible(ErrorSistema):` | Define una clase y su relación de herencia. |
| 24 | `    """El recurso ya está ocupado o deshabilitado."""` | Documenta el propósito del módulo, clase o método. |
| 25 | `` | Separa bloques para facilitar la lectura. |
| 26 | `` | Separa bloques para facilitar la lectura. |
| 27 | `class ErrorCalculo(ErrorSistema):` | Define una clase y su relación de herencia. |
| 28 | `    """No se pudo calcular un importe coherente."""` | Documenta el propósito del módulo, clase o método. |
| 29 | `` | Separa bloques para facilitar la lectura. |
| 30 | `` | Separa bloques para facilitar la lectura. |
| 31 | `def texto(valor, campo):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 32 | `    """Valida texto obligatorio antes de utilizarlo."""` | Documenta el propósito del módulo, clase o método. |
| 33 | `    if not isinstance(valor, str) or not valor.strip():  # Rechaza ausencias.` | Evalúa una condición y selecciona el bloque correspondiente. |
| 34 | `        raise DatosInvalidos(f'{campo}: se requiere texto no vacío.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 35 | `    return valor.strip()  # Normaliza espacios exteriores.` | Devuelve el resultado indicado y termina la función. |
| 36 | `` | Separa bloques para facilitar la lectura. |
| 37 | `` | Separa bloques para facilitar la lectura. |
| 38 | `def numero(valor, campo, minimo=Decimal('0'), estricto=False):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 39 | `    """Convierte un número finito; conserva la causa original del error."""` | Documenta el propósito del módulo, clase o método. |
| 40 | `    try:  # Protege conversiones de entradas externas.` | Inicia un bloque protegido frente a excepciones. |
| 41 | `        if isinstance(valor, bool) or valor is None:  # bool no es dinero.` | Evalúa una condición y selecciona el bloque correspondiente. |
| 42 | `            raise ValueError('Valor ausente o booleano.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 43 | `        resultado = Decimal(str(valor))  # Conversión decimal exacta.` | Conversión decimal exacta. |
| 44 | `        if not resultado.is_finite():  # Rechaza NaN e infinito.` | Evalúa una condición y selecciona el bloque correspondiente. |
| 45 | `            raise ValueError('Número no finito.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 46 | `        if resultado < minimo or (estricto and resultado == minimo):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 47 | `            raise ValueError('Número fuera del rango permitido.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 48 | `    except (ValueError, InvalidOperation, TypeError) as causa:` | Captura los tipos de excepción indicados y conserva el error cuando se usa as. |
| 49 | `        raise DatosInvalidos(f'{campo}: valor inválido ({valor!r}).') from causa` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 50 | `    else:  # Solo devuelve el dato cuando la conversión fue exitosa.` | Camino alternativo de una condición o camino exitoso de un try, según el bloque. |
| 51 | `        return resultado` | Devuelve el resultado indicado y termina la función. |
| 52 | `` | Separa bloques para facilitar la lectura. |
| 53 | `` | Separa bloques para facilitar la lectura. |
| 54 | `class Entidad(ABC):` | Define una clase y su relación de herencia. |
| 55 | `    """Contrato común para clientes, servicios y reservas."""` | Documenta el propósito del módulo, clase o método. |
| 56 | `    def __init__(self, identificador=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 57 | `        self.__id = texto(identificador, 'Identificador')  # ID encapsulado.` | ID encapsulado. |
| 58 | `` | Separa bloques para facilitar la lectura. |
| 59 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 60 | `    def id(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 61 | `        return self.__id  # No se expone un setter para cambiar identidades.` | Devuelve el resultado indicado y termina la función. |
| 62 | `` | Separa bloques para facilitar la lectura. |
| 63 | `    @abstractmethod` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 64 | `    def describir(self) -> str:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 65 | `        """Cada entidad describe su propia especialización."""` | Documenta el propósito del módulo, clase o método. |
| 66 | `` | Separa bloques para facilitar la lectura. |
| 67 | `` | Separa bloques para facilitar la lectura. |
| 68 | `class Cliente(Entidad):` | Define una clase y su relación de herencia. |
| 69 | `    """Cliente con datos privados y actualización validada y atómica."""` | Documenta el propósito del módulo, clase o método. |
| 70 | `    def __init__(self, identificador=None, nombre=None, correo=None, telefono=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 71 | `        super().__init__(identificador)  # Valida la identidad heredada.` | Valida la identidad heredada. |
| 72 | `        self.actualizar(nombre, correo, telefono)  # Reutiliza las validaciones.` | Reutiliza las validaciones. |
| 73 | `` | Separa bloques para facilitar la lectura. |
| 74 | `    def actualizar(self, nombre=None, correo=None, telefono=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 75 | `        nombre = texto(nombre, 'Nombre')  # Valida antes de modificar el objeto.` | Valida antes de modificar el objeto. |
| 76 | `        correo = texto(correo, 'Correo')  # Normaliza el correo.` | Normaliza el correo. |
| 77 | `        telefono = texto(telefono, 'Teléfono')  # Conserva ceros y prefijos.` | Conserva ceros y prefijos. |
| 78 | `        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', correo):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 79 | `            raise DatosInvalidos('Correo: formato inválido.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 80 | `        if not re.fullmatch(r'\+?[0-9]{7,15}', telefono):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 81 | `            raise DatosInvalidos('Teléfono: debe tener entre 7 y 15 dígitos.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 82 | `        self.__nombre, self.__correo, self.__telefono = nombre, correo, telefono` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 83 | `` | Separa bloques para facilitar la lectura. |
| 84 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 85 | `    def nombre(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 86 | `        return self.__nombre  # Lectura controlada de datos personales.` | Devuelve el resultado indicado y termina la función. |
| 87 | `` | Separa bloques para facilitar la lectura. |
| 88 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 89 | `    def correo(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 90 | `        return self.__correo` | Devuelve el resultado indicado y termina la función. |
| 91 | `` | Separa bloques para facilitar la lectura. |
| 92 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 93 | `    def telefono(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 94 | `        return self.__telefono` | Devuelve el resultado indicado y termina la función. |
| 95 | `` | Separa bloques para facilitar la lectura. |
| 96 | `    def describir(self) -> str:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 97 | `        return f'Cliente {self.id}: {self.nombre}'  # No divulga contactos en logs.` | Devuelve el resultado indicado y termina la función. |
| 98 | `` | Separa bloques para facilitar la lectura. |
| 99 | `` | Separa bloques para facilitar la lectura. |
| 100 | `class Servicio(Entidad, ABC):` | Define una clase y su relación de herencia. |
| 101 | `    """Servicio abstracto con tarifa y disponibilidad encapsuladas."""` | Documenta el propósito del módulo, clase o método. |
| 102 | `    def __init__(self, identificador=None, nombre=None, tarifa=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 103 | `        super().__init__(identificador)  # Hereda la validación del ID.` | Hereda la validación del ID. |
| 104 | `        self.__nombre = texto(nombre, 'Servicio')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 105 | `        self.__tarifa = numero(tarifa, 'Tarifa', estricto=True)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 106 | `        self.__habilitado = True  # Habilitación administrativa.` | Habilitación administrativa. |
| 107 | `        self.__ocupado = False  # Una sola reserva activa por recurso.` | Una sola reserva activa por recurso. |
| 108 | `` | Separa bloques para facilitar la lectura. |
| 109 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 110 | `    def nombre(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 111 | `        return self.__nombre` | Devuelve el resultado indicado y termina la función. |
| 112 | `` | Separa bloques para facilitar la lectura. |
| 113 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 114 | `    def tarifa(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 115 | `        return self.__tarifa` | Devuelve el resultado indicado y termina la función. |
| 116 | `` | Separa bloques para facilitar la lectura. |
| 117 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 118 | `    def disponible(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 119 | `        return self.__habilitado and not self.__ocupado` | Devuelve el resultado indicado y termina la función. |
| 120 | `` | Separa bloques para facilitar la lectura. |
| 121 | `    def habilitar(self, valor):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 122 | `        if not isinstance(valor, bool):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 123 | `            raise DatosInvalidos('La habilitación requiere True o False.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 124 | `        self.__habilitado = valor  # No altera la ocupación actual.` | No altera la ocupación actual. |
| 125 | `` | Separa bloques para facilitar la lectura. |
| 126 | `    def ocupar(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 127 | `        if not self.disponible:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 128 | `            raise ServicioNoDisponible(f'Servicio {self.id} no disponible.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 129 | `        self.__ocupado = True  # Se adquiere el recurso después de validar.` | Se adquiere el recurso después de validar. |
| 130 | `` | Separa bloques para facilitar la lectura. |
| 131 | `    def liberar(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 132 | `        self.__ocupado = False  # Libera el recurso al terminar o cancelar.` | Libera el recurso al terminar o cancelar. |
| 133 | `` | Separa bloques para facilitar la lectura. |
| 134 | `    @abstractmethod` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 135 | `    def validar_parametros(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 136 | `        """Impone las reglas de cada servicio especializado."""` | Documenta el propósito del módulo, clase o método. |
| 137 | `` | Separa bloques para facilitar la lectura. |
| 138 | `    @abstractmethod` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 139 | `    def costo_base(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 140 | `        """Calcula el costo específico de la subclase."""` | Documenta el propósito del módulo, clase o método. |
| 141 | `` | Separa bloques para facilitar la lectura. |
| 142 | `    @overload` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 143 | `    def calcular_costo(self, duracion: EntradaNumerica) -> Decimal: ...` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 144 | `` | Separa bloques para facilitar la lectura. |
| 145 | `    @overload` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 146 | `    def calcular_costo(` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 147 | `        self, duracion: EntradaNumerica, impuesto: EntradaNumerica = 0,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 148 | `        descuento: EntradaNumerica = 0,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 149 | `    ) -> Decimal: ...` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 150 | `` | Separa bloques para facilitar la lectura. |
| 151 | `    def calcular_costo(` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 152 | `        self, duracion: EntradaNumerica, impuesto: EntradaNumerica = 0,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 153 | `        descuento: EntradaNumerica = 0,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 154 | `    ) -> Decimal:` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 155 | `        """Variantes: base; con impuesto; con impuesto y descuento (fracciones)."""` | Documenta el propósito del módulo, clase o método. |
| 156 | `        try:` | Inicia un bloque protegido frente a excepciones. |
| 157 | `            impuesto = numero(impuesto, 'Impuesto')  # 0.19 equivale al 19 %.` | 0.19 equivale al 19 %. |
| 158 | `            descuento = numero(descuento, 'Descuento')  # 0.10 equivale al 10 %.` | 0.10 equivale al 10 %. |
| 159 | `            if impuesto > 1 or descuento > 1:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 160 | `                raise DatosInvalidos('Impuesto y descuento deben estar entre 0 y 1.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 161 | `            base = self.costo_base(duracion)  # Despacho polimórfico.` | Despacho polimórfico. |
| 162 | `            total = base * (1 - descuento) * (1 + impuesto)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 163 | `            if not total.is_finite() or total < 0:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 164 | `                raise ErrorCalculo('El total no es coherente.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 165 | `            return total.quantize(Decimal('0.01'))  # Redondeo monetario al final.` | Devuelve el resultado indicado y termina la función. |
| 166 | `        except InvalidOperation as causa:` | Captura los tipos de excepción indicados y conserva el error cuando se usa as. |
| 167 | `            raise ErrorCalculo('El importe supera la precisión disponible.') from causa` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 168 | `` | Separa bloques para facilitar la lectura. |
| 169 | `` | Separa bloques para facilitar la lectura. |
| 170 | `class Sala(Servicio):` | Define una clase y su relación de herencia. |
| 171 | `    """Reserva de sala: 1 a 12 horas, capacidad positiva entera."""` | Documenta el propósito del módulo, clase o método. |
| 172 | `    def __init__(self, identificador=None, nombre=None, tarifa=None, capacidad=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 173 | `        super().__init__(identificador, nombre, tarifa)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 174 | `        if type(capacidad) is not int or capacidad < 1:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 175 | `            raise DatosInvalidos('La capacidad debe ser un entero positivo.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 176 | `        self.__capacidad = capacidad` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 177 | `` | Separa bloques para facilitar la lectura. |
| 178 | `    def validar_parametros(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 179 | `        horas = numero(duracion, 'Horas', Decimal('1'))` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 180 | `        if horas > 12:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 181 | `            raise DatosInvalidos('Sala: duración máxima de 12 horas.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 182 | `        return horas` | Devuelve el resultado indicado y termina la función. |
| 183 | `` | Separa bloques para facilitar la lectura. |
| 184 | `    def costo_base(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 185 | `        return self.tarifa * self.validar_parametros(duracion)` | Devuelve el resultado indicado y termina la función. |
| 186 | `` | Separa bloques para facilitar la lectura. |
| 187 | `    def describir(self) -> str:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 188 | `        return f'Sala {self.id}: {self.nombre}, {self.__capacidad} personas'` | Devuelve el resultado indicado y termina la función. |
| 189 | `` | Separa bloques para facilitar la lectura. |
| 190 | `` | Separa bloques para facilitar la lectura. |
| 191 | `class Equipo(Servicio):` | Define una clase y su relación de herencia. |
| 192 | `    """Alquiler de equipo: 1 a 30 días enteros."""` | Documenta el propósito del módulo, clase o método. |
| 193 | `    def __init__(self, identificador=None, nombre=None, tarifa=None, tipo=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 194 | `        super().__init__(identificador, nombre, tarifa)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 195 | `        self.__tipo = texto(tipo, 'Tipo de equipo')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 196 | `` | Separa bloques para facilitar la lectura. |
| 197 | `    def validar_parametros(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 198 | `        dias = numero(duracion, 'Días', Decimal('1'))` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 199 | `        if dias > 30 or dias != dias.to_integral_value():` | Evalúa una condición y selecciona el bloque correspondiente. |
| 200 | `            raise DatosInvalidos('Equipo: se requieren de 1 a 30 días enteros.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 201 | `        return dias` | Devuelve el resultado indicado y termina la función. |
| 202 | `` | Separa bloques para facilitar la lectura. |
| 203 | `    def costo_base(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 204 | `        return self.tarifa * self.validar_parametros(duracion)` | Devuelve el resultado indicado y termina la función. |
| 205 | `` | Separa bloques para facilitar la lectura. |
| 206 | `    def describir(self) -> str:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 207 | `        return f'Equipo {self.id}: {self.nombre}, tipo {self.__tipo}'` | Devuelve el resultado indicado y termina la función. |
| 208 | `` | Separa bloques para facilitar la lectura. |
| 209 | `` | Separa bloques para facilitar la lectura. |
| 210 | `class Asesoria(Servicio):` | Define una clase y su relación de herencia. |
| 211 | `    """Asesoría: media hora a ocho horas; admite fracciones."""` | Documenta el propósito del módulo, clase o método. |
| 212 | `    def __init__(self, identificador=None, nombre=None, tarifa=None, especialidad=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 213 | `        super().__init__(identificador, nombre, tarifa)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 214 | `        self.__especialidad = texto(especialidad, 'Especialidad')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 215 | `` | Separa bloques para facilitar la lectura. |
| 216 | `    def validar_parametros(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 217 | `        horas = numero(duracion, 'Horas', Decimal('0.5'))` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 218 | `        if horas > 8:` | Evalúa una condición y selecciona el bloque correspondiente. |
| 219 | `            raise DatosInvalidos('Asesoría: duración máxima de 8 horas.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 220 | `        return horas` | Devuelve el resultado indicado y termina la función. |
| 221 | `` | Separa bloques para facilitar la lectura. |
| 222 | `    def costo_base(self, duracion: EntradaNumerica) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 223 | `        return self.tarifa * self.validar_parametros(duracion)` | Devuelve el resultado indicado y termina la función. |
| 224 | `` | Separa bloques para facilitar la lectura. |
| 225 | `    def describir(self) -> str:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 226 | `        return f'Asesoría {self.id}: {self.nombre}, {self.__especialidad}'` | Devuelve el resultado indicado y termina la función. |
| 227 | `` | Separa bloques para facilitar la lectura. |
| 228 | `` | Separa bloques para facilitar la lectura. |
| 229 | `class Reserva(Entidad):` | Define una clase y su relación de herencia. |
| 230 | `    """Ciclo: PENDIENTE → CONFIRMADA → PROCESADA o CANCELADA."""` | Documenta el propósito del módulo, clase o método. |
| 231 | `    def __init__(self, identificador=None, cliente=None, servicio=None, duracion=None):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 232 | `        super().__init__(identificador)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 233 | `        if not isinstance(cliente, Cliente) or not isinstance(servicio, Servicio):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 234 | `            raise DatosInvalidos('La reserva requiere un cliente y un servicio válidos.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 235 | `        self.__duracion = servicio.validar_parametros(duracion)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 236 | `        self.__cliente, self.__servicio = cliente, servicio` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 237 | `        self.__estado, self.__total = 'PENDIENTE', None` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 238 | `` | Separa bloques para facilitar la lectura. |
| 239 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 240 | `    def estado(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 241 | `        return self.__estado` | Devuelve el resultado indicado y termina la función. |
| 242 | `` | Separa bloques para facilitar la lectura. |
| 243 | `    @property` | Aplica un decorador: propiedad, abstracción o firma de sobrecarga según el nombre. |
| 244 | `    def total(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 245 | `        return self.__total` | Devuelve el resultado indicado y termina la función. |
| 246 | `` | Separa bloques para facilitar la lectura. |
| 247 | `    def confirmar(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 248 | `        if self.estado != 'PENDIENTE':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 249 | `            raise OperacionNoPermitida('Solo una reserva pendiente puede confirmarse.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 250 | `        self.__servicio.ocupar()  # Si falla, no cambia el estado.` | Si falla, no cambia el estado. |
| 251 | `        self.__estado = 'CONFIRMADA'` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 252 | `` | Separa bloques para facilitar la lectura. |
| 253 | `    def cancelar(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 254 | `        if self.estado not in ('PENDIENTE', 'CONFIRMADA'):` | Evalúa una condición y selecciona el bloque correspondiente. |
| 255 | `            raise OperacionNoPermitida('No se puede cancelar una reserva terminada.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 256 | `        if self.estado == 'CONFIRMADA':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 257 | `            self.__servicio.liberar()  # Una pendiente nunca libera recursos ajenos.` | Una pendiente nunca libera recursos ajenos. |
| 258 | `        self.__estado = 'CANCELADA'` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 259 | `` | Separa bloques para facilitar la lectura. |
| 260 | `    def procesar(self, impuesto: EntradaNumerica = 0, descuento: EntradaNumerica = 0) -> Decimal:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 261 | `        if self.estado != 'CONFIRMADA':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 262 | `            raise OperacionNoPermitida('Debe confirmar antes de procesar.')` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 263 | `        try:` | Inicia un bloque protegido frente a excepciones. |
| 264 | `            total = self.__servicio.calcular_costo(self.__duracion, impuesto, descuento)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 265 | `        except ErrorSistema as causa:` | Captura los tipos de excepción indicados y conserva el error cuando se usa as. |
| 266 | `            raise ErrorCalculo('Procesamiento rechazado; la reserva sigue confirmada.') from causa` | Lanza el error indicado; from conserva su causa cuando está presente. |
| 267 | `        else:` | Camino alternativo de una condición o camino exitoso de un try, según el bloque. |
| 268 | `            self.__total, self.__estado = total, 'PROCESADA'` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 269 | `            self.__servicio.liberar()  # Solo libera después de procesar con éxito.` | Solo libera después de procesar con éxito. |
| 270 | `            return total` | Devuelve el resultado indicado y termina la función. |
| 271 | `` | Separa bloques para facilitar la lectura. |
| 272 | `    def describir(self) -> str:` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 273 | `        return f'Reserva {self.id}: cliente {self.__cliente.id}, servicio {self.__servicio.id}, {self.estado}'` | Devuelve el resultado indicado y termina la función. |

## tests/test_sistema.py

| Línea | Código | Función de la línea |
|---|---|---|
| 1 | `"""Pruebas automatizadas independientes con logs en carpetas temporales."""` | Documenta el propósito del módulo, clase o método. |
| 2 | `import tempfile` | Importa las clases, funciones o módulos indicados. |
| 3 | `import unittest` | Importa las clases, funciones o módulos indicados. |
| 4 | `from contextlib import redirect_stderr, redirect_stdout` | Importa las clases, funciones o módulos indicados. |
| 5 | `from decimal import Decimal` | Importa las clases, funciones o módulos indicados. |
| 6 | `from io import StringIO` | Importa las clases, funciones o módulos indicados. |
| 7 | `from pathlib import Path` | Importa las clases, funciones o módulos indicados. |
| 8 | `` | Separa bloques para facilitar la lectura. |
| 9 | `from main import simular` | Importa las clases, funciones o módulos indicados. |
| 10 | `from software_fj.gestion import Registro, Sistema` | Importa las clases, funciones o módulos indicados. |
| 11 | `from software_fj.modelo import (` | Importa las clases, funciones o módulos indicados. |
| 12 | `    Asesoria,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 13 | `    DatosInvalidos,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 14 | `    Entidad,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 15 | `    Equipo,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 16 | `    ErrorCalculo,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 17 | `    OperacionNoPermitida,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 18 | `    Sala,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 19 | `    Servicio,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 20 | `    ServicioNoDisponible,` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 21 | `)` | Completa la expresión, colección o bloque iniciado en las líneas anteriores. |
| 22 | `` | Separa bloques para facilitar la lectura. |
| 23 | `` | Separa bloques para facilitar la lectura. |
| 24 | `class Pruebas(unittest.TestCase):` | Define una clase y su relación de herencia. |
| 25 | `    def setUp(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 26 | `        self.temp = tempfile.TemporaryDirectory()` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 27 | `        self.addCleanup(self.temp.cleanup)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 28 | `        self.s = Sistema(str(Path(self.temp.name) / 'eventos.log'))` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 29 | `        self.c = self.s.registrar_cliente('C1', 'Ana', 'ana@example.com', '3001234567')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 30 | `        self.sala = self.s.crear_servicio(Sala, 'S1', 'Sala', 50000, 10)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 31 | `` | Separa bloques para facilitar la lectura. |
| 32 | `    def reserva(self, id='R1'):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 33 | `        return self.s.crear_reserva(id, 'C1', 'S1', 2)` | Devuelve el resultado indicado y termina la función. |
| 34 | `` | Separa bloques para facilitar la lectura. |
| 35 | `    def test_simulacion_26(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 36 | `        with redirect_stdout(StringIO()):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 37 | `            self.assertTrue(simular(Sistema(str(Path(self.temp.name) / 'demo.log'))))` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 38 | `` | Separa bloques para facilitar la lectura. |
| 39 | `    def test_abstraccion(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 40 | `        self.assertRaises(TypeError, Entidad, 'X')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 41 | `        self.assertRaises(TypeError, Servicio, 'X', 'Prueba', 1)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 42 | `` | Separa bloques para facilitar la lectura. |
| 43 | `    def test_encapsulacion(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 44 | `        self.assertRaises(AttributeError, setattr, self.c, 'nombre', 'Otro')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 45 | `        self.assertIsInstance(self.s.clientes, tuple)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 46 | `` | Separa bloques para facilitar la lectura. |
| 47 | `    def test_actualizacion_atomica(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 48 | `        with self.assertRaises(DatosInvalidos):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 49 | `            self.c.actualizar('Otro', 'incorrecto', '3001234567')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 50 | `        self.assertEqual(self.c.nombre, 'Ana')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 51 | `` | Separa bloques para facilitar la lectura. |
| 52 | `    def test_numeros_invalidos(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 53 | `        for valor in [None, True, 'NaN', 'Infinity', -1, 'abc']:` | Repite operaciones sobre la colección o condición indicada. |
| 54 | `            with self.subTest(valor=valor), self.assertRaises(DatosInvalidos):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 55 | `                self.sala.calcular_costo(valor)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 56 | `` | Separa bloques para facilitar la lectura. |
| 57 | `    def test_sobrecarga(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 58 | `        self.assertEqual(self.sala.calcular_costo(2), Decimal('100000.00'))` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 59 | `        self.assertEqual(self.sala.calcular_costo(2, '.19'), Decimal('119000.00'))` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 60 | `        self.assertEqual(self.sala.calcular_costo(2, '.19', '.10'), Decimal('107100.00'))` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 61 | `` | Separa bloques para facilitar la lectura. |
| 62 | `    def test_limites(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 63 | `        equipo = Equipo('E', 'PC', 40000, 'PC')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 64 | `        asesoria = Asesoria('A', 'Python', 80000, 'Desarrollo')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 65 | `        for servicio, minimo, maximo in [(self.sala, 1, 12), (equipo, 1, 30), (asesoria, .5, 8)]:` | Repite operaciones sobre la colección o condición indicada. |
| 66 | `            servicio.calcular_costo(minimo)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 67 | `            servicio.calcular_costo(maximo)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 68 | `            with self.assertRaises(DatosInvalidos):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 69 | `                servicio.calcular_costo(maximo + 1)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 70 | `        with self.assertRaises(DatosInvalidos):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 71 | `            equipo.calcular_costo(1.5)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 72 | `` | Separa bloques para facilitar la lectura. |
| 73 | `    def test_polimorfismo(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 74 | `        objetos = [self.sala, Equipo('E', 'PC', 40000, 'PC'), Asesoria('A', 'Python', 80000, 'Desarrollo')]` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 75 | `        self.assertEqual([x.calcular_costo(2) for x in objetos], [Decimal('100000'), Decimal('80000'), Decimal('160000')])` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 76 | `` | Separa bloques para facilitar la lectura. |
| 77 | `    def test_conflicto_recurso(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 78 | `        r1, r2 = self.reserva(), self.reserva('R2')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 79 | `        r1.confirmar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 80 | `        with self.assertRaises(ServicioNoDisponible):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 81 | `            r2.confirmar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 82 | `        self.assertEqual(r2.estado, 'PENDIENTE')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 83 | `        r2.cancelar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 84 | `        self.assertFalse(self.sala.disponible)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 85 | `        r1.cancelar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 86 | `        self.assertTrue(self.sala.disponible)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 87 | `` | Separa bloques para facilitar la lectura. |
| 88 | `    def test_procesamiento_atomico_encadenado(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 89 | `        r = self.reserva()` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 90 | `        r.confirmar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 91 | `        with self.assertRaises(ErrorCalculo) as contexto:` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 92 | `            r.procesar('abc')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 93 | `        self.assertIsInstance(contexto.exception.__cause__, DatosInvalidos)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 94 | `        self.assertEqual(r.estado, 'CONFIRMADA')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 95 | `        self.assertIsNone(r.total)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 96 | `        self.assertFalse(self.sala.disponible)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 97 | `        self.assertEqual(r.procesar(), Decimal('100000'))` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 98 | `        self.assertTrue(self.sala.disponible)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 99 | `` | Separa bloques para facilitar la lectura. |
| 100 | `    def test_transiciones(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 101 | `        r = self.reserva()` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 102 | `        with self.assertRaises(OperacionNoPermitida):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 103 | `            r.procesar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 104 | `        r.confirmar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 105 | `        with self.assertRaises(OperacionNoPermitida):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 106 | `            r.confirmar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 107 | `        r.procesar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 108 | `        for operacion in [r.procesar, r.cancelar, r.confirmar]:` | Repite operaciones sobre la colección o condición indicada. |
| 109 | `            with self.assertRaises(OperacionNoPermitida):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 110 | `                operacion()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 111 | `` | Separa bloques para facilitar la lectura. |
| 112 | `    def test_duplicados(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 113 | `        with self.assertRaises(OperacionNoPermitida):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 114 | `            self.s.crear_servicio(Sala, 'S1', 'Otra', 1, 1)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 115 | `        self.reserva()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 116 | `        with self.assertRaises(OperacionNoPermitida):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 117 | `            self.reserva()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 118 | `        self.assertEqual(len(self.s.reservas), 1)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 119 | `` | Separa bloques para facilitar la lectura. |
| 120 | `    def test_deshabilitado(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 121 | `        self.sala.habilitar(False)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 122 | `        with self.assertRaises(ServicioNoDisponible):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 123 | `            self.reserva().confirmar()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 124 | `` | Separa bloques para facilitar la lectura. |
| 125 | `    def test_logs_y_continuidad(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 126 | `        exito, _ = self.s.ejecutar('falta', self.sala.calcular_costo)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 127 | `        self.assertFalse(exito)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 128 | `        exito, _ = self.s.ejecutar('continua', self.sala.calcular_costo, 1)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 129 | `        self.assertTrue(exito)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 130 | `        log = self.s.registro.ruta.read_text(encoding='utf-8')` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 131 | `        for fragmento in ['ERROR', 'TypeError', 'FIN falta', 'EXITO continua']:` | Repite operaciones sobre la colección o condición indicada. |
| 132 | `            self.assertIn(fragmento, log)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 133 | `` | Separa bloques para facilitar la lectura. |
| 134 | `    def test_fallo_log(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 135 | `        registro = Registro(self.temp.name)  # Una carpeta no puede abrirse como archivo.` | Una carpeta no puede abrirse como archivo. |
| 136 | `        with redirect_stderr(StringIO()):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 137 | `            registro.escribir(40, 'evento retenido')` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 138 | `        self.assertEqual(len(registro.respaldo), 1)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 139 | `` | Separa bloques para facilitar la lectura. |
| 140 | `    def test_porcentajes_invalidos(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 141 | `        for impuesto, descuento in [(1.1, 0), (0, 1.1), (-1, 0)]:` | Repite operaciones sobre la colección o condición indicada. |
| 142 | `            with self.assertRaises(DatosInvalidos):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 143 | `                self.sala.calcular_costo(1, impuesto, descuento)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 144 | `` | Separa bloques para facilitar la lectura. |
| 145 | `    def test_desborde(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 146 | `        gigante = Sala('G', 'Grande', '1e100', 1)` | Asigna o actualiza el valor indicado; si ocupa varias líneas, completa esa asignación. |
| 147 | `        with self.assertRaises(ErrorCalculo):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 148 | `            gigante.calcular_costo(1)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 149 | `` | Separa bloques para facilitar la lectura. |
| 150 | `    def test_referencia_inexistente(self):` | Define el contrato, los parámetros y el comienzo de una función o método. |
| 151 | `        with self.assertRaises(DatosInvalidos):` | Administra un recurso o un contexto de prueba y garantiza su salida. |
| 152 | `            self.s.crear_reserva('R', 'NO', 'S1', 1)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 153 | `        self.assertEqual(len(self.s.reservas), 0)` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
| 154 | `` | Separa bloques para facilitar la lectura. |
| 155 | `` | Separa bloques para facilitar la lectura. |
| 156 | `if __name__ == '__main__':` | Evalúa una condición y selecciona el bloque correspondiente. |
| 157 | `    unittest.main()` | Ejecuta la llamada o expresión indicada; en las pruebas comprueba el resultado esperado. |
