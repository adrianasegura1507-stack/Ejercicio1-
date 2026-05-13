# 1. Bienvenida y explicación del programa 
# 4. Iniciar el while
cont = "Si"
while cont == "Si" or cont == "si" or cont == "Sí" or cont == "sí":
    nom = input("Por favor introduzca su nombre: ")
    print("Bienvenido a el Sistema de Notas,", nom) 
    print("En este programa calculará el promedio de 5 notas y le dirá si ha aprobado o reprobado.")
    suma = 0
    # 2. Se piden las 5 notas
    for i in range(1, 6):
        nota = float(input("Ingrese la nota " + str(i) + ": "))
        if 1 <= nota <= 5:
            suma = suma + nota
        else:
            print("Error: La nota debe estar entre 1 y 5.")
            suma = -1 #Aquí lo que hago es darle un nuevo valor a suma para que, en el caso de ser falso, no siga el resto del programa con el siguiente if
            break
    # 3. Se promedian las notas del estudiante
    if suma != -1:
        prom = suma / 5
        # 5. Resultado final
        if prom >= 4.5:
            print("¡Tu promedio fue", prom, ", excelente! :) Ha aprobado.")
        elif prom >= 3.0:
            print("Tu promedio fue", prom, ":) Ha aprobado.")
        else:
            print("Tu promedio fue", prom, ":( Ha reprobado.")
    cont = input("¿Desea evaluar a otro estudiante?: ")