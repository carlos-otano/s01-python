facturas = [
    {"numero": "SA-001", "cliente": "Talleres Iruña", "importe": "1.250,75"},
    {"numero": "SA-002", "cliente": "Bar Txoko", "importe": "320,00"},
    {"numero": "SA-003", "cliente": "Clínica Ficticia Txantrea", "importe": "4.980,10"},
    {"numero": "SA-004", "cliente": "Panadería Ezkaba", "importe": "89,90"},
    {"numero": "SA-005", "cliente": "Talleres Iruña", "importe": "1.000,00"},
]

totales_cliente = {}
total_facturado = 0
n_facturas = 0
n_revisar = 0

for factura in facturas:
    importe_limpio = factura["importe"].replace(".","")
    importe_valor = float(importe_limpio.replace(",","."))

    if importe_valor>1000: 
        clasificacion="REVISAR"
        n_revisar += 1 
    elif importe_valor<100: 
        clasificacion="PEQUEÑA"
    else: 
        clasificacion='OK'

    print(f"{factura["numero"]} | {factura["cliente"]} | {importe_valor:.2f} € | {clasificacion}")

    total_facturado += importe_valor
    n_facturas += 1

    cliente = factura["cliente"]
    
    if cliente in totales_cliente:
        totales_cliente[cliente] = totales_cliente[cliente]+importe_valor
    else: 
        totales_cliente[cliente]=importe_valor
       
print(f"El total facturado es {total_facturado:.2f} €, el número de facturas son {n_facturas} y el número de facturas a revisar son {n_revisar}")

for cliente, total in totales_cliente.items():

    print(f"{cliente}: {total:.2f} €")


#print(totales_cliente)
