# Auditoría e implementación de la Fase 6

Prototipo de consola para el proyecto ABP de facturación electrónica. La
implementación conserva los modelos matemáticos documentados en las fases 3,
4 y 5 y añade pruebas automatizadas y una demostración integrada.

## Arquitectura

```text
main.py
 ├── validador.py  (nivel léxico: ER + validaciones complementarias)
 ├── automata.py   (nivel de estados: AFD del ciclo de vida)
 └── gramatica.py  (nivel sintáctico: GLC, derivación y árbol)
```

## Estructura

- `validador.py`: RUC, comprobante, fecha, valor monetario y clave de acceso.
- `automata.py`: estados `q0`–`q6`, alfabeto `g,f,e,a,d` y 35 transiciones.
- `gramatica.py`: las producciones de la Fase 5 con `T`, `U` y `V` como
  variables completas.
- `main.py`: menú, entradas personalizadas y demostración de los tres niveles.
- `tests/`: pruebas unitarias.
- `jflap/`: archivos proporcionados por el equipo.
- `auditar_jflap.py`: comparación estática de los XML JFLAP con Python.
- `resumen_pruebas.py`: ejecución y resumen por casos, diferenciando casos de
  métodos `unittest`.

## Requisitos y ejecución

Se requiere Python 3.10 o posterior. No hay dependencias externas.

```bash
python main.py
python -m unittest discover -s tests -v
python resumen_pruebas.py
python auditar_jflap.py
```

En el menú, la opción 4 ejecuta una demostración con entradas válidas e
inválidas de cada nivel.

## Correspondencia con el ABP

### Nivel léxico — Fase 3

Se conservan literalmente las expresiones:

```text
RUC:                 [0-9]{10}001
Comprobante:         [0-9]{3}-[0-9]{3}-[0-9]{9}
Fecha:               (0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/[0-9]{4}
Valor:               [0-9]{1,11}\.[0-9]{2}
Clave:               expresión de 49 dígitos del apartado 2.6
```

`coincide()` aplica únicamente `re.fullmatch()` y representa la validación
estructural. `fecha_real()` usa `datetime` para rechazar fechas inexistentes
como `31/02/2026`. `modulo_11_valido()` comprueba el último dígito de las 49
posiciones.

La validación estructural de la clave acepta los tipos de comprobante
contemplados por la expresión del ABP (`01`, `03`, `04`, `05`, `06`, `07`).
Esto no significa que sea una factura: `clave_factura_valida()` añade la
restricción de tipo `01`. Así se conserva el alcance original de la ER y se
separa la validación general de comprobantes de la específica de facturas.

### Nivel de estados — Fase 4

El AFD mantiene exactamente los siete estados, el alfabeto y la tabla de 35
transiciones del ABP. `q4` es el único estado de aceptación y `q6` es la
trampa. `clasificar()` distingue una secuencia aceptada, una secuencia
incompleta (`q0`, `q1`, `q2`, `q3` o `q5`) y una rechazada por trampa.

### Nivel sintáctico — Fase 5

Se implementan exactamente:

```text
S → aIFDb       I → cTd        F → eUf
D → gLh         L → LiVj | iVj
T → x           U → y          V → z
```

El motor recorre las producciones, evita llamar recursivamente a `L` sin
consumir entrada, genera una derivación más a la izquierda y construye un
árbol. `rendimiento()` confirma que las hojas terminales producen exactamente
la cadena de entrada. No se usa una expresión regular para reconocer la GLC.

## Resultados de la auditoría

La ejecución actual produce:

```text
Casos léxicos del ABP: 100
Validaciones complementarias: 8
Transiciones individuales del AFD: 35
Secuencias definitivas del AFD: 12
Casos de la GLC: 13
Casos estructurales totales: 168
Métodos unittest: 8
Resultado: OK
```

Los ocho métodos `unittest` son funciones agrupadoras, no ocho casos
individuales. En conjunto comprueban 100 casos léxicos, 8 complementarios,
35 transiciones, 12 secuencias del AFD y 13 casos gramaticales:

```text
100 + 8 + 35 + 12 + 13 = 168 casos evaluados
```

Por tanto, `Ran 8 tests` indica métodos unittest y `168 casos` indica las
comprobaciones internas realizadas mediante esos métodos.

Los 100 casos léxicos conservan los conjuntos del ABP. Se corrigieron las
inconsistencias documentadas: la clave inválida 2 tiene 48 dígitos y la clave
inválida 3 tiene 50 dígitos. Se añadieron casos de fechas inexistentes,
años bisiestos, longitudes, caracteres no numéricos y dígitos verificadores
incorrectos.

## Comparación con JFLAP

`python auditar_jflap.py` verifica estáticamente que
`Facturacion_Electronica_AFD.jff` contiene 7 estados y 35 transiciones, y que
su tabla coincide con el AFD Python. No se ejecutó la aplicación JFLAP desde
Python; por ello, la ejecución interactiva de `Multiple Run` queda como
evidencia académica pendiente.

El archivo `factura_glc_fase5.jff` usa `T`, `U` y `V`. La auditoría también
normaliza nombres heredados `T1/T2/T3` hacia `T/U/V`; después de normalizar,
las producciones son equivalentes. No se ejecutó JFLAP gráficamente desde
Python.

## Conjuntos de prueba y coordinación

Los 100 casos léxicos corresponden a las tablas de la Fase 3, con las dos
correcciones de longitud indicadas en el ABP. Los casos gramaticales incluyen
los seis casos evaluados en JFLAP, el caso adicional del contenedor vacío y
cinco casos adicionales conservados de la auditoría anterior.

La prueba automatizada del AFD incorpora los doce casos definitivos de las
páginas 19 y 20 del ABP actualizado. Además conserva las pruebas de entradas
vacías y símbolos fuera del alfabeto.

El documento actualizado todavía contiene una inconsistencia textual en la
sección 4.1: la lista de variables usa `T,U,V`, pero una línea de
producciones conserva `T1,T2,T3`. La implementación adopta la nomenclatura
definitiva `T,U,V`; la auditoría verifica que ambas notaciones son
equivalentes.

## Limitaciones y pendientes académicos

- El prototipo no procesa XML real ni valida firma electrónica, RUC contra
  servicios externos o autorización real del SRI.
- La comparación JFLAP es estática; falta ejecutar y capturar `Multiple Run`
  y la aceptación de cadenas en la interfaz JFLAP.
- El informe ABP todavía debe incorporar capturas de consola, árbol, trazas,
  tablas de resultados y el enlace al repositorio.
- La demostración es de consola; la guía no exige una interfaz gráfica.
