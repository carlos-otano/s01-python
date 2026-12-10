factura = {"numero": "F001", "proveedor": "Papelería Txiki", "fecha": "10/12/2026", "base": 250, "tipo_iva": 0.21}

total = factura["base"]+factura["base"]*factura["tipo_iva"]

factura["total"]=total

print(factura)

factura["pagada"]=False

print(factura)

print(f"El proveedor es: {factura['proveedor']} y el total ha sido: {factura['total']:.2f} €")

print(factura.keys())

print(factura.values())

print(factura.items())