totales = {}
print(totales)

totales["Bar Txoko"] = 320.0
print(totales)

totales["Bar Txoko"] = totales["Bar Txoko"] + 100
print(totales)

if "Talleres Iruña" in totales:
    totales["Talleres Iruña"] = totales["Talleres Iruña"] + 1250.75
else: totales["Talleres Iruña"] = 1250.75

print(totales)

if "Talleres Iruña" in totales:
    totales["Talleres Iruña"] = totales["Talleres Iruña"] + 1000
else: totales["Talleres Iruña"] = 1000

print(totales)

print("Bar Txoko" in totales)
print("Talleres Iruña" in totales)