# Software FJ — Gestión de clientes, servicios y reservas

Proyecto de la Fase 4 del curso Programación (213023), grupo 213023\_16, UNAD.

El programa registra clientes, crea servicios y gestiona reservas de salas, equipos y asesorías. Los datos se mantienen en memoria durante la sesión, sin base de datos. El archivo `logs/sistema.log` registra los eventos y los errores de ejecución.

## Cómo ejecutar el programa

Se requiere Python 3.10 o posterior. No hay que instalar dependencias. Abra una terminal en la carpeta que contiene `main.py` y ejecute:

```bash
python main.py
```

La simulación ejecuta 26 operaciones. Los mensajes `ERROR CONTROLADO` corresponden a casos intencionales, como un correo inválido o un intento de confirmar una reserva para un recurso ocupado. La comprobación final debe mostrar `26/26 resultados esperados`.

Para usar el menú interactivo o ejecutar las pruebas automáticas:

```bash
python main.py --menu
python -m unittest discover -s tests -v
```

En Windows puede usar `py` en lugar de `python`.

## Archivos principales

| Archivo | Contenido |
| --- | --- |
| `main.py` | Simulación de operaciones y menú de consola. |
| `software_fj/modelo.py` | Clientes, servicios, reservas y excepciones personalizadas. |
| `software_fj/gestion.py` | Gestión de listas en memoria y registro de operaciones. |
| `tests/test_sistema.py` | Pruebas de validación, cálculo, estados y manejo de errores. |

## Reglas de las reservas

Una reserva pendiente no ocupa el recurso. Al confirmarla, el recurso queda ocupado hasta que la reserva se procese correctamente o se cancele. Si falla el cálculo, la reserva permanece confirmada y se puede corregir el dato y volver a intentar. Cuando se usa un descuento y un impuesto, el descuento se aplica primero.
