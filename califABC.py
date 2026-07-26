"""
Escribe un programa que evalúe una calificación numérica y asigne una letra (A, B, C, D, F) basada en los siguientes rangos:

90-100: A
80-89: B
70-79: C
60-69: D
Menos de 60: F
"""

calif=float(input("ingresa tu calificación: "))

#Aqui el programa va a evaluar si el usuario pasó
if calif>=90 and calif<=100:
    nota="A"
elif calif>=80 and calif<90:
    nota="B"
elif calif>=70 and calif<80:
    nota="C"
elif calif>=60 and calif<70:
    nota="D"
elif calif<60:
    nota="F"
else:
    nota="NA"

if nota != "NA": #Aqui el programa evalúa si el usuario introdujo bien la calificación
    print("Tu nota es de: ", nota)
else:
    print("Calificación inválida")
