# 🧾 Facturación electrónica — Fase 6

<p align="center">
  <strong>Prototipo académico de lenguajes formales aplicado a comprobantes electrónicos</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10 o superior" />
  <img src="https://img.shields.io/badge/Dependencias-Estándar-2ea44f" alt="Solo biblioteca estándar" />
  <img src="https://img.shields.io/badge/Pruebas-168%20casos-success" alt="168 casos evaluados" />
  <img src="https://img.shields.io/badge/Estado-Prototipo%20funcional-orange" alt="Prototipo funcional" />
</p>

Aplicación de consola desarrollada para la **Fase 6 del ABP de Teoría de
Autómatas y Computabilidad Avanzada**. Integra tres niveles formales de la
facturación electrónica:

> **Nivel léxico** → **Nivel de estados** → **Nivel sintáctico**

## ✨ ¿Qué incluye?

| 🔤 Nivel léxico | 🔄 Nivel de estados | 🌳 Nivel sintáctico |
| --- | --- | --- |
| RUC y comprobantes | Ciclo de vida de una factura | Gramática libre de contexto |
| Fechas y valores monetarios | AFD con 7 estados | Derivaciones más a la izquierda |
| Claves de acceso de 49 dígitos | 35 transiciones | Árboles sintácticos |
| Módulo 11 y fechas reales | Trazas completas | Detalles recursivos |

## 🖥️ Arquitectura

```mermaid
flowchart LR
    MAIN[main.py<br/>Menú de consola]
    MAIN --> LEX[validador.py<br/>Expresiones regulares]
    MAIN --> AFD[automata.py<br/>Simulador AFD]
    MAIN --> GLC[gramatica.py<br/>Motor de derivación]
    LEX --> TESTS[tests/<br/>Pruebas unittest]
    AFD --> TESTS
    GLC --> TESTS
    JFLAP[jflap/*.jff<br/>Modelos del equipo] --> AUDIT[auditar_jflap.py<br/>Comparación estructural]
    AUDIT --> REPORT[README y evidencias]
```

## 📊 Estado actual

| Indicador | Resultado |
| --- | ---: |
| Métodos `unittest` | 8 |
| Casos estructurales evaluados | 168 |
| Casos léxicos | 100 |
| Validaciones complementarias | 8 |
| Transiciones del AFD | 35 |
| Secuencias definitivas del AFD | 12 |
| Casos de la GLC | 13 |
| Resultado de las pruebas | ✅ OK |

> Los 8 métodos `unittest` son agrupadores. No representan únicamente 8
> casos: internamente verifican los 168 casos indicados en la tabla.

## 🚀 Ejecución rápida

El proyecto utiliza únicamente la biblioteca estándar de Python.

```bash
python main.py
```

### Menú principal

```text
1. Validador de datos
2. Simulador del AFD
3. Motor de derivación
4. Demostración de los tres niveles
0. Salir
```

La opción **4** ejecuta una demostración con entradas válidas, inválidas e
incompletas de los tres niveles.

### Ejemplo sintáctico

Selecciona la opción `3` e ingresa:

```text
acxdeyfgizjhb
```

El programa muestra la derivación más a la izquierda, el árbol sintáctico y
el resultado `Aceptada`.

## 🧪 Pruebas automáticas

Ejecutar todos los tests:

```bash
python -m unittest discover -s tests -v
```

Generar el resumen de casos:

```bash
python resumen_pruebas.py
```

Resultado esperado:

```text
Casos léxicos del ABP: 100
Validaciones complementarias: 8
Transiciones individuales del AFD: 35
Secuencias definitivas del AFD: 12
Casos de la GLC: 13
Casos estructurales totales auditados: 168
Métodos unittest reportados por el ejecutor: 8
Resultado del ejecutor: OK
```

## 🔤 Nivel léxico — Fase 3

Se conservan las expresiones regulares definidas en el ABP:

```text
RUC:                 [0-9]{10}001
Comprobante:         [0-9]{3}-[0-9]{3}-[0-9]{9}
Fecha:               (0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/[0-9]{4}
Valor monetario:     [0-9]{1,11}\.[0-9]{2}
Clave de acceso:     expresión estructural de 49 dígitos
```

`coincide()` utiliza `re.fullmatch()`. Las validaciones adicionales se separan
de la expresión regular:

- `datetime` rechaza fechas inexistentes como `31/02/2026`.
- `modulo_11_valido()` verifica el dígito final de la clave.
- `clave_valida()` valida claves estructurales de los tipos definidos en el
  ABP.
- `clave_factura_valida()` restringe el tipo de comprobante a `01`.

Las claves inválidas corregidas del conjunto del ABP son:

```text
#2 — 48 dígitos
091220260117900123450011001001000000123123456781

#3 — 50 dígitos
31122026041104567890001100200100000004567854321190
```

## 🔄 Nivel de estados — Fase 4

El simulador conserva el AFD formal:

```text
Q = {q0, q1, q2, q3, q4, q5, q6}
Σ = {g, f, e, a, d}
Estado inicial = q0
Estado de aceptación = q4
Estado trampa = q6
```

Flujo principal:

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: g
    q1 --> q2: f
    q2 --> q3: e
    q3 --> q4: a
    q3 --> q5: d
    q5 --> q1: g
    q4 --> q6: evento posterior
    q6 --> q6: cualquier evento
```

Las secuencias incompletas se diferencian operativamente de las rechazadas:

```text
gfea             → q4 → ACEPTADA
gfedgfea         → q4 → ACEPTADA
gfe              → q3 → INCOMPLETA
gfed             → q5 → INCOMPLETA
fg               → q6 → RECHAZADA
```

Una secuencia incompleta todavía puede continuar, pero no pertenece al
lenguaje aceptado mientras no llegue a `q4`.

## 🌳 Nivel sintáctico — Fase 5

La gramática sincronizada utiliza las variables `T`, `U` y `V`:

```text
S → aIFDb
I → cTd
F → eUf
D → gLh
L → LiVj | iVj
T → x
U → y
V → z
```

El motor:

- Recorre las producciones, sin utilizar una expresión regular para aceptar.
- Genera derivaciones más a la izquierda.
- Evita ciclos infinitos en la recursividad izquierda de `L`.
- Construye árboles sintácticos.
- Verifica que el rendimiento del árbol coincida con la cadena original.

Ejemplos aceptados:

```text
acxdeyfgizjhb
acxdeyfgizjizjhb
acxdeyfgizjizjizjhb
```

Ejemplos rechazados:

```text
acxdeyfgizhb
acxdeyfhb
cxd
acxdeyfghb
```

## 🧩 Comparación con JFLAP

Ejecutar:

```bash
python auditar_jflap.py
```

Resultado actual:

```text
AFD JFLAP: coincide
GLC JFLAP normalizada: equivalente
```

La auditoría compara estructuralmente los archivos `.jff` con los modelos
Python:

- `Facturacion_Electronica_AFD.jff`: 7 estados y 35 transiciones.
- `factura_glc_fase5.jff`: producciones equivalentes a la gramática Python.

El documento ABP registra que JFLAP fue ejecutado previamente por los
integrantes responsables. El script Python **no ejecuta JFLAP gráficamente**;
solamente analiza los archivos guardados.

Para comparar nomenclaturas heredadas se normaliza:

```text
T1 → T
T2 → U
T3 → V
```

El documento actualizado todavía conserva una línea con `T1,T2,T3` en una
sección, aunque la nomenclatura formal y las derivaciones utilizan `T,U,V`.
Esta inconsistencia queda documentada y no altera el lenguaje reconocido.

## 🗂️ Estructura del proyecto

```text
ABP_UNIDAD2/
├── main.py
├── validador.py
├── automata.py
├── gramatica.py
├── resumen_pruebas.py
├── auditar_jflap.py
├── README.md
├── tests/
│   ├── test_validador.py
│   ├── test_automata.py
│   └── test_gramatica.py
├── jflap/
│   ├── Facturacion_Electronica_AFD.jff
│   └── factura_glc_fase5.jff
└── .gitignore
```

## ⚙️ Requisitos

| Herramienta | Requisito |
| --- | --- |
| Python | 3.10 o superior |
| Dependencias externas | Ninguna |
| JFLAP | Solo para la validación gráfica del equipo |

## ⚠️ Limitaciones

- No procesa XML real completo.
- No valida firmas electrónicas.
- No consulta servicios reales del SRI.
- No realiza autorización real de comprobantes.
- La comparación con JFLAP es estática desde Python.
- Las capturas de consola, árboles, trazas y resultados deben incorporarse
  manualmente al informe académico.

## 📚 Documentos de referencia

- `ABP_AUTOMATAS_U2.docx-2.pdf`
- `Evaluacion_Sumativa_2_Unidad2_Proyecto_Aplicado.pdf`

Proyecto académico desarrollado para la integración de las fases 3, 4, 5 y 6.
