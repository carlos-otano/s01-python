importes = [150, 80, 130, 200, 45, 180]
n_facturas = len(importes)
sum_facturas = sum(importes)
media_facturas = sum(importes)/len(importes)
max_facturas = max(importes)
min_facturas = min(importes)

print(f"Nº de facturas: {n_facturas}")
print(f"Suma de facturas: {sum_facturas}")
print(f"Media de facturas: {media_facturas:.2f}")
print(f"Máximo de facturas: {max_facturas}")
print(f"Mínimo de facturas: {min_facturas}")

importes.append(400)

print(sorted(importes, reverse = True))
print(sorted(importes, reverse = False))