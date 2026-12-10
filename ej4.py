importe_texto = "1.250,75"

print(importe_texto,type(importe_texto))

importe_valor=importe_texto.replace(".","")

print(importe_valor)

importe_valor=float(importe_valor.replace(",","."))

print(importe_valor)

tipo_iva = 0.21

iva = importe_valor * tipo_iva

total = importe_valor+iva

print(f"Base: {importe_valor} € | IVA: {iva:.2f} € | Total: {total:.2f} €")
