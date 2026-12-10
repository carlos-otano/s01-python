# e07.py — S1: bucles (range, enumerate, break, continue, while)

# --- 1. range(n): números de 0 a n-1 ---
# range(3) genera 0, 1, 2. Empieza en 0 y NO incluye el 3.
# Cada vuelta hace un print, así que cada número sale en su propia línea.
for i in range(3):
    print(i)  # 0 / 1 / 2


# --- 2. range(inicio, fin, salto) ---
# Empieza en 1, avanza de 3 en 3 y para antes de llegar a 10.
for i in range(1, 10, 3):
    print(i)  # 1 / 4 / 7


# --- 3. Recorrer un texto ---
# Un texto es una secuencia de caracteres: cada vuelta da UNA letra.
# (Para saber cuántas letras tiene, se usa len("IVA") → 3).
for letra in "IVA":
    print(letra)  # I / V / A


# --- 4. enumerate: posición y valor a la vez ---
# En cada vuelta da dos cosas: la posición (i) y el elemento (f).
# Igual que range, empieza a contar en 0.
for i, f in enumerate(["SA-001", "SA-002"]):
    print(i, f)  # 0 SA-001 / 1 SA-002


# --- 5. continue y break ---
# continue → se salta el RESTO de esta vuelta y pasa al siguiente elemento.
# break    → sale del bucle del todo; lo que quede en la lista no se mira.
for n in [5, 0, 8, 3]:
    if n == 0:
        continue  # el 0 no llega al print
    if n == 8:
        break     # al llegar al 8 se acaba el bucle: el 3 nunca se procesa
    print(n)  # solo sale 5


# --- 6. while: repetir mientras se cumpla una condición ---
# Sin la línea x = x - 1, x valdría siempre 3, la condición se cumpliría
# siempre y sería un BUCLE INFINITO (se para con Ctrl + C).
x = 3
while x > 0:
    print(x)    # 3 / 2 / 1
    x = x - 1   # esta línea hace que la condición acabe siendo falsa