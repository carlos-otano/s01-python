int("42") #Saldrá bien porque es un entero
float("42") #sale bien pero le mete un decimal
int(3.99) #El resultado es correcto (3), pero int() no redondea, trunca: corta los decimales sin mirarlos. Por eso int(3.99) da 3 y no 4. Si quieres redondear, usa round(3.99)
int("12.5") #sale mal porque no puede llevar decimales un número entero
str(7) + "7" #sale 77 porque el + con un str es de adición de caracteres, de concatenación no?
"3" + 4 #a un str no le puedes concatenar un número
round(2.675, 2) #Verás que 2.675 no se guarda exactamente como 2.675. El ordenador almacena los decimales en binario, y este número queda como 2.67499999…, así que al redondear sale 2.67. No es un fallo de Python: pasa en casi todos los lenguajes, y también en Excel.