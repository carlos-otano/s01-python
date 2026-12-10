proveedor = "Papelería Txiki"
base_imponible = 250
tipo_iva = 0.21

iva = base_imponible*tipo_iva
total = base_imponible + iva

print(iva)
print(total)
print(f"Factura de {proveedor}: base {base_imponible:.2f} €, IVA {iva:.2f} €, total {total:.2f} €")