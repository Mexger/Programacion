# Simulador de Préstamos e Interés Compuesto 

Simulador capaz de calcular la cuota mensual fija de un préstamo o producto financiado y generar su tabla de amortización mes a mes, desglosando intereses, abono a capital y saldo restante.

---

## Características Principales

* **Validación robusta de datos:** Emplea un ciclo `while True` con manejo de excepciones (`try-except ValueError`) para evitar que el programa falle si el usuario ingresa texto o caracteres no numéricos.
* **Control de valores positivos:** Bloquea el ingreso de montos, tasas de interés o plazos menores o iguales a cero (`<= 0`).
* **Cálculo financiero exacto:** Determina la tasa de interés mensual y calcula la cuota mensual fija mediante la fórmula estándar de anualidades.
* **Tabla de amortización dinámica:** Ajusta automáticamente el ancho de las columnas según la longitud del monto ingresado para mantener la alineación en consola.

---

## Fórmulas Utilizadas

1. **Tasa de interés mensual ($i$):**
   $$i = \frac{\text{Tasa Anual} / 100}{12}$$

2. **Cuota mensual fija ($C$):**
   $$C = P \cdot \left( \frac{i}{1 - (1 + i)^{-n}} \right)$$
   *Donde $P$ es el precio o monto inicial y $n$ es el plazo en meses.*

3. **Desglose mensual:**
   * **Interés del mes:** $\text{Saldo Restante} \times i$
   * **Abono a capital:** $C - \text{Interés del mes}$
   * **Nuevo saldo restante:** $\text{Saldo Restante} - \text{Abono a capital}$

---

## Estructura del Código (`intereses.py`)

* **Líneas 1 - 18:** Bucle de captura y validación de entradas (`precio_actual`, `tasa` anual y `plazo` en meses).
* **Líneas 20 - 23:** Cálculo e impresión de los intereses mensuales y la `cuota_fija`.
* **Líneas 24 - 26:** Cálculo dinámico del ancho de columna (`ancho`) e impresión de los encabezados de la tabla.
* **Líneas 27 - 40:** Inicialización de `saldo_restante` e iteración mes a mes (`for mes in range(1, plazo + 1)`) para calcular e imprimir cada fila de la tabla con bordes formateados.

