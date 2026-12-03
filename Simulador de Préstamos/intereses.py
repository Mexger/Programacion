while True:
    try:
        precio_actual = float(input("Ingrese el precio total de su producto: "))
        if precio_actual <= 0:
            print("---NO PUEDES INGRESAR CANTIDADES MENORES O IGUALES A 0---\n")
            continue
        tasa = float(input("Ingrese los intereses de su producto: "))
        if tasa <= 0:
            print("---NO PUEDES INGRESAR CANTIDADES MENORES O IGUALES A 0---\n")
            continue
        plazo = int(input("Ingrese el plazo (En meses) al cual se pagara su producto: "))
        if plazo <= 0:
            print("---NO PUEDES INGRESAR CANTIDADES MENORES O IGUALES A 0---\n")
            continue
        break
    except ValueError:
        print("\n---SOLO SE PERMITEN VALORES NÚMERICOS, ¿OK?---\n")
        continue

intereses_mensuales = (tasa / 100) / 12
cuota_fija = precio_actual * (intereses_mensuales / (1-(1+intereses_mensuales)**-plazo))

print(f"\nCuota fija: {cuota_fija}")
ancho = max(len(f"{precio_actual:,.2f}") + 2, 8)
intro = f"|{'mes':^6}|{'saldo':^{ancho}}  |{'interes':^{ancho}}  |{'abono':^{ancho}}  |{'restante':^{ancho}} |"
print (f"\n{intro}")
saldo_restante = precio_actual
for mes in range(1, plazo + 1):

    saldo = saldo_restante
    intereses = saldo_restante * intereses_mensuales
    abono = cuota_fija - intereses
    saldo_restante = saldo_restante - abono

    mensaje = (f"┃[{mes:4}]┃{saldo:{ancho},.2f}  ┃{intereses:{ancho},.2f}  ┃{abono:{ancho},.2f}  ┃{saldo_restante:{ancho},.2f}  ┃")
    borde = len(mensaje) * "-"
    print(borde)
    print(mensaje)

print(borde)