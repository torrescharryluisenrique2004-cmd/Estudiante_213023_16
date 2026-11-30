# Software FJ — Fase 4, Programación 213023

**Estudiante identificado:** Luis Enrique Torres Charry. **Grupo:** 213023_16.
**Tutor:** Yahith Yamid Gutierrez Gomez.

## Ejecutar

Requiere Python 3.10 o posterior, sin librerías externas ni base de datos. Abra una terminal en la carpeta que contiene `main.py`.

```bash
python main.py
python main.py --menu
python -m unittest discover -s tests -v
```

En Windows puede usar `py` en lugar de `python`; en Linux, `python3`.
La primera orden ejecuta 26 operaciones y termina con código 0 solo si todos los resultados coinciden con lo esperado. Los mensajes ERROR CONTROLADO son entradas incorrectas intencionales, no defectos pendientes. El menú comienza vacío y permite crear, listar, confirmar, procesar y cancelar.

## Abrir en Visual Studio Code (Windows)

1. Haz clic derecho en el ZIP y selecciona **Extraer todo**. No abras archivos desde la vista del ZIP.
2. En VS Code, elige **Archivo → Abrir carpeta** y selecciona `01_SUBIR_A_GITHUB/software-fj-fase4`, donde están `main.py` y `README.md`.
3. Si no has seleccionado Python, presiona `Ctrl+Shift+P`, busca **Python: Select Interpreter** y elige tu Python 3.10 o posterior.
4. En **Terminal → Nueva terminal**, ejecuta `py main.py` y `py -m unittest discover -s tests -v`. Usa `python` en lugar de `py` si tu equipo no reconoce `py`.

Con las extensiones de Python y Python Debugger, también puedes elegir una de las opciones **Software FJ** en **Ejecutar y depurar**. Para las pruebas, utiliza la opción de pruebas o el comando anterior, no el botón de ejecución directa sobre `test_sistema.py`.

## Arquitectura y requisitos

| Exigencia | Implementación |
|---|---|
| Abstracción general | `Entidad(ABC)` y método abstracto `describir` |
| Cliente encapsulado | Atributos privados, propiedades sin setters, actualización atómica |
| Servicio abstracto | `Servicio`, contratos `validar_parametros` y `costo_base` |
| Tres especializaciones | `Sala`, `Equipo`, `Asesoria`, con métodos sobrescritos |
| Polimorfismo | Un mismo `calcular_costo` invoca el `costo_base` especializado |
| Sobrecarga | Firmas `@overload` y una implementación con parámetros opcionales |
| Reservas | Cliente, servicio, duración y estado privados; confirmar, cancelar, procesar |
| Manejo avanzado | Excepciones propias, `try/except`, `else`, `finally`, `raise ... from` |
| Listas internas | Tres listas privadas con consulta mediante tuplas |
| Logs | `logs/sistema.log`, eventos, errores, trazas y causas encadenadas |
| Simulación | 26 casos, incluyendo éxitos y fallos esperados |
| Verificación | 18 pruebas automáticas, salida de simulación y menú verificado |

Python no conserva varias implementaciones por repetir un nombre de método: la última reemplazaría a las anteriores. `typing.overload` expresa las variantes para herramientas de tipado, mientras los argumentos opcionales implementan esas variantes en ejecución. Este es el mecanismo elegido, no una sobrecarga al estilo Java.

## Reglas asumidas donde el anexo no especifica valores

- Tarifas ilustrativas en COP: sala 50.000/hora, equipo 40.000/día y asesoría 80.000/hora. No son precios reales de una empresa.
- Sala: 1–12 horas; equipo: 1–30 días enteros; asesoría: 0,5–8 horas.
- Cada servicio representa un recurso individual: solo admite una reserva confirmada a la vez. No se modelan calendarios porque el anexo no los exige.
- Una reserva pendiente no ocupa recursos. La confirmación adquiere el recurso; la cancelación o el procesamiento exitoso lo libera.
- El descuento se aplica antes del impuesto: `base * (1 - descuento) * (1 + impuesto)`. Ambos se ingresan como fracciones de 0 a 1. El 19 % es un ejemplo, no una determinación tributaria.
- Los datos se pierden al cerrar: no se guardan clientes, servicios ni reservas en archivos. Solo los eventos se escriben en el log.
- Todas las operaciones de la aplicación pasan por `Sistema.ejecutar`. Los métodos del dominio lanzan errores para que la fachada los registre y los maneje.
- Si el disco impide escribir logs, se avisa por consola y el evento se conserva en memoria. No es posible garantizar escritura en un archivo sin permisos o en un disco lleno.

## Demostración manual

1. Ejecute `python main.py --menu`.
2. Opción 1: C1 / Ana Pérez / ana@example.com / 3001234567.
3. Opción 2: sala / S1 / Sala A / 50000 / 10.
4. Opción 3: R1 / C1 / S1 / 2.
5. Opción 4: R1. La reserva se confirma.
6. Opción 5: R1 / 0.19 / 0.10. Resultado: 107100.00 COP.
7. Opción 6: R1. Se rechaza cancelar una reserva procesada y el menú continúa.
8. Opción 7: revise el estado; opción 0: cierre.

## Subir a GitHub: tarea pendiente real

1. Inicie sesión en su cuenta y cree un repositorio llamado `software-fj-fase4`.
2. Descomprima el ZIP. Suba el contenido de esta carpeta, manteniendo `software_fj/` y `tests/` como directorios.
3. Puede usar GitHub Desktop o Git desde la carpeta del proyecto:

```bash
git init
git add .
git commit -m "Implementar modelo POO, excepciones, simulación y pruebas"
git branch -M main
git remote add origin URL_REAL_COPIADA_DE_GITHUB
git push -u origin main
```

`URL_REAL_COPIADA_DE_GITHUB` es una instrucción para sustituir, no una dirección existente. No incluya contraseñas ni tokens en el código. Si Git solicita nombre y correo, configure sus propios datos.

4. Abra el repositorio y compruebe que `main.py`, el paquete y las pruebas están publicados.
5. Copie el enlace real al apartado correspondiente del informe editable; regenere o exporte el PDF.
6. Comparta el enlace en el foro, como pide la guía.
7. Los integrantes reales deben revisar, comprender, probar y aportar cambios con sus propias cuentas. Este paquete no acredita participación de cinco estudiantes ni sustituye las evidencias reales del grupo.

## Evidencias incluidas y límites

`simulacion.txt`, `pruebas.txt`, `menu_verificado.txt` y `logs/sistema.log` contienen resultados reales de ejecución en el entorno de preparación. Son evidencia técnica, no capturas ni commits de estudiantes. Las pruebas pasan, pero ningún conjunto finito de pruebas garantiza ausencia de todo error futuro. El informe mantiene pendiente el enlace GitHub, porque el repositorio aún no existe.

El plazo indicado en la guía finalizó el 22 de noviembre de 2026. Confirme con el tutor la posibilidad de entrega posterior. Revise las normas institucionales sobre uso de herramientas de IA y explique el código antes de entregarlo como trabajo académico.