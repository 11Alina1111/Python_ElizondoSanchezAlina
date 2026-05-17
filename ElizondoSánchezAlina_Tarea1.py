#Calculadora IMC
print("Calculadora de IMC")

#Función_main
#Esta es la función principal que se ejecuta cuando se inicia el programa. Solicita al usuario que ingrese su peso y altura, calcula el IMC, determina el estado de salud y muestra los resultados y las recomendaciones al usuario

Peso= float( input("Ingrese su peso en kilogramos:"))
Altura=float( input( "Ingrese su altura en metros:"))


#Función calcular_imc
#Esta función recibe el peso y la altura como parámetros, calcula el IMC utilizando la fórmula peso / (altura ** 2) y devuelve el valor del IMC. 
IMC= round (Peso / (Altura ** 2),2)
print("Su IMC es:", IMC)


#Función determinar_estado_salud:
#Esta función recibe el IMC calculado y determina el estado de salud basado en los rangos establecidos por la Organización Mundial de la Salud (OMS). Devuelve el estado de salud y una recomendación adecuada. 

if IMC < 18.5:
    print ("Estado de Salud:","Bajo peso")
    print ("Recomendación:","Consulta a un nutricionista para un plan de alimentación adecuado.")
elif 18.5 <= IMC < 24.9:
    print ("Estado de Salud:", "Peso normal")
    print ("Recomendación:", "Sigue manteniendo un estilo de vida saludable.")
elif 25.0 <= IMC < 29.9:
    print ("Estado de Salud:","Sobrepeso")
    print ("Recomendación:","Consulta a un profesional de la salud para orientación sobre dieta y ejercicio.")
else: 
    
    if   30.0 <= IMC < 34.9:
        print("Estado de Salud:","Obesidad grado I")
        print ("Recomendación:","Es importante consultar a un médico para un plan integral")
    elif 35.0 <= IMC <39.9:
        print("Estado de Salud:","Obesidad grado II")
        print ("Recomendación:","Es importante consultar a un médico para un plan integral")
    else: 
        print("Estado de Salud:","Obesidad grado III")
        print ("Recomendación:","Es importante consultar a un médico para un plan integral")
