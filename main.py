# 1. Bienvenida y explicación del programa 
nom = input("Por favor introduzca su nombre: ")
print("Bienvenido,", nom, ". En este programa se le pedirán 5 notas y se le dirá si ha aprobado o reprobado.")
suma = 0
# 2. Se piden las 5 notas
for i in range(1, 6):
    nota = float(input("Ingrese la nota " + str(i) + ": "))
    if 1 <= nota <= 5:
        suma = suma + nota
    else:
        print("ERROR: Nota no válida.")
        suma = -1
        break