#Programa Banco de Salud
print("---------------------------------------")
print("|      Programa Banco de Sangre       |")
print("---------------------------------------")

#Definición de variables de datos de tipo lista:
# A. Lista para almacenar los expedientes médicos
personas = []
donaciones = []
inventario_sangre = []

# B. Definir todas las funciones
#1. Verificación de donante 
def entrevistar_donante():
    edad = int(input("¿Cuál es su edad?: "))
    if 18 <= edad <= 65:
        peso = int(input("¿Cuál es su peso?: "))
        estatura = float(input("¿Cuál es su estatura?: "))
        if peso > 52 and estatura >= 1.50:
            ingesta_licor_24h = input("¿Usted ha ingerido licor en las últimas 24 horas? (Sí/No): ").strip().lower()
            if ingesta_licor_24h == "no":
                cir_gas_tat_pir= input("¿Ha tenido cirugía, gastroscopia, tatuaje o perforación (piercing) en los últimos seis meses? (Sí/No): ").strip().lower()
                if cir_gas_tat_pir == "no":
                    genero = input("¿Es mujer? (Sí/No): ").strip().lower()
                    if genero == "no":
                        print("Se procederá con el proceso de registro de la persona.")
                    elif genero == "sí" or genero == "si":
                        embarazo_lactancia = input("¿Está embarazada o en período de lactancia? (Sí/No): ").strip().lower()
                        if embarazo_lactancia == "no":
                            print("Se procederá con el proceso de registro de la persona.")
                        else:
                            print("La persona no cumple el requisito.")
                else:
                    print("La persona no cumple el requisito.")
            else:
                print("La persona no cumple el requisito.")
        else:
            print("La persona no cumple el requisito.")
    else:
        print("La persona no cumple el requisito.")

#2. Función de registro de persona donante.
def registrar_donante(cedula, nombre, tipo_sangre, edad, sexo, fecha_registro, antecedente_medico):
    persona=[cedula,nombre,tipo_sangre, edad,sexo,fecha_registro,antecedente_medico]
    personas.append(persona)
    guardarArchivo(personas,"personas.txt")

    print ("Se ha agregado exitosamente el donante")
    print ("Cédula: ", cedula)
    print ("Nombre: ", nombre)
    print("Tipo grupo sanguíneo: ", tipo_sangre)

#3. Función consulta de persona donante.
def consultar_donante(cedula):
    global personas
    for donante in personas:
        if donante[0] == cedula:
            print("Identificación: ", donante [0])
            print("Nombre: ", donante [1])
            print ("Tipo Sangre: ", donante [2])
            print("Edad: ", donante[3])
            print("Sexo:", donante[4])
            print("Fecha registro: (formato: día/mes/año - > dd/mm/aaaa):", donante[5])
            print("Antecendes médicos:", donante[6])
            break

#4. Actualizar la información del donante sobre antecedentes médicos y tipo de sangre.
def actualizar_donante(cedula, antecedentes, tipo_sangre):
    global personas
    for donante in personas:
        if donante[0] == cedula:
            donante[6] = antecedentes
            donante[2] = tipo_sangre
            print ("Se ha actualizado los registros del donante: ") 
            print ("Cédula: ", cedula)
            print ("Tipo de sangre: ", tipo_sangre)
            print ("Antecedentes médicos: ", antecedentes)
            guardarArchivo(personas,"personas.txt")
            return

#5. Función: registrar una donación de sangre de una persona existente en la base de datos:
def registrar_entrada_donacion(cedula, fecha_donacion, unidades_donadas, tipo_sangre, provincia):
    if persona_existe(cedula):
        unidades_donadas = int(unidades_donadas)  
        if unidades_donadas <= 4:
            registrar_donacion(cedula, fecha_donacion, unidades_donadas, tipo_sangre, provincia)
            nueva_cantidad = actualizar_inventario(tipo_sangre, unidades_donadas)
            print("La donación de la persona", cedula, "ha sido satisfactoria.")
            print("Total unidades donadas: ", unidades_donadas)
            print("Nueva cantidad en inventario para", tipo_sangre, ":", nueva_cantidad)
        else:
            print("No se puede donar más de 4 unidades de sangre.")
    else:
        print("La persona no está registrada. Debe registrarse antes de donar.")

def persona_existe(cedula):
    with open("personas.txt", "r") as lista:
        for elemento in lista:
            datos = elemento.strip().split(',')
            if datos[0] == cedula:
                return True
    return False

def registrar_donacion(cedula, fecha_donacion, unidades_donadas, tipo_sangre, provincia):
    with open("donaciones.txt", "a") as archivo:
        archivo.write(f"{cedula},{fecha_donacion},{unidades_donadas},{tipo_sangre},{provincia}\n")

def actualizar_inventario(tipo_sangre, unidades_donadas):
    try:
        archivo = open("inventario_sangre.txt", "r")
    except FileNotFoundError:
        archivo = open("inventario_sangre.txt", "w")
        archivo.close()
        archivo = open("inventario_sangre.txt", "r")

    inventario_sangre = []
    for linea in archivo:
        tipo, unidades = linea.strip().split(',')
        inventario_sangre.append([tipo, int(unidades)])
    archivo.close()
    
    encontrado = False
    for elemento in inventario_sangre:
        if elemento[0] == tipo_sangre:
            elemento[1] += unidades_donadas
            encontrado = True
            nueva_cantidad = elemento[1]
            break
    
    if not encontrado:
        inventario_sangre.append([tipo_sangre, unidades_donadas])
        nueva_cantidad = unidades_donadas
    
    with open("inventario_sangre.txt", "w") as archivo:
        for elemento in inventario_sangre:
            archivo.write(f"{elemento[0]},{elemento[1]}\n")
    
    return nueva_cantidad

#6. Registro de donación de sangre a centros médicos:
def registrar_salida_unidades(fecha_salida, tipo_sangre, total_unidades, centro_medico):
    total_unidades = int(total_unidades) 
    if verificar_inventario(tipo_sangre, total_unidades):
        actualizar_inventario(tipo_sangre, -total_unidades)
        with open("salidas_sangre.txt", "a") as archivo:
            archivo.write(f"{fecha_salida},{tipo_sangre},{total_unidades},{centro_medico}\n")
        print("Se ha registrado con éxito la donación de sangre", tipo_sangre, "al centro médico", centro_medico)
    else:
        print("No hay suficientes unidades de sangre.")

def verificar_inventario(tipo_sangre, total_unidades):
    inventario_sangre = []
    with open("inventario_sangre.txt", "r") as archivo:
        for linea in archivo:
            tipo, unidades = linea.strip().split(",")
            inventario_sangre.append([tipo, int(unidades)])
    
    for elemento in inventario_sangre:
        if elemento[0] == tipo_sangre and elemento[1] >= total_unidades:
            return True
    return False

def actualizar_inventario(tipo_sangre, unidades_donadas):
    inventario_sangre = []
    try:
        with open("inventario_sangre.txt", "r") as archivo:
            for linea in archivo:
                tipo, unidades = linea.strip().split(',')
                inventario_sangre.append([tipo, int(unidades)])
    except FileNotFoundError:
        tipos_iniciales = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
        with open("inventario_sangre.txt", "w") as archivo:
            for tipo in tipos_iniciales:
                archivo.write(f"{tipo},0\n")
                inventario_sangre.append([tipo, 0])

    encontrado = False
    for elemento in inventario_sangre:
        if elemento[0] == tipo_sangre:
            elemento[1] += unidades_donadas
            encontrado = True
            break

    if not encontrado:
        inventario_sangre.append([tipo_sangre, unidades_donadas])

    with open("inventario_sangre.txt", "w") as archivo:
        for tipo, unidades in inventario_sangre:
            archivo.write(f"{tipo},{unidades}\n")

    for tipo, unidades in inventario_sangre:
        if tipo == tipo_sangre:
            return unidades

    
    for elemento in inventario_sangre:
        if elemento[0] == tipo_sangre:
            elemento[1] += unidades
            nueva_cantidad = elemento[1]
            break
    
    with open("inventario_sangre.txt", "w") as archivo:
        for elemento in inventario_sangre:
            archivo.write(f"{elemento[0]},{elemento[1]}\n")
    
    print("Inventario actualizado para", tipo_sangre, ". Nueva cantidad: ", nueva_cantidad)
    return nueva_cantidad

#Creación de funciones estadísticas mediante recursividad
#7. Estadísticas de banco de sangre:
#7. Total de unidades de sangre existentes en el inventario del banco de sangre
def total_unidades_inventario(archivo, tipos_de_sangre=None, indice=0):
    if tipos_de_sangre is None:
        tipos_de_sangre = []
    try:
        with open(archivo, "r") as f:
            cada_elemento = f.readlines()
            for elemento in cada_elemento:
                tipo, unidades = elemento.strip().split(",")
                tipos_de_sangre.append([tipo, int(unidades)])
        return tipos_de_sangre
    except FileNotFoundError:
        print("El archivo", archivo, "no se ha encontrado en el sistema")
        return []

def sumar_unidades_sangre(tipos_de_sangre, indice=0, total=0):
    if indice < len(tipos_de_sangre):
        tipo, unidades = tipos_de_sangre[indice]
        print("Tipo de sangre:", tipo, "Unidades:", unidades)
        return sumar_unidades_sangre(tipos_de_sangre, indice + 1, total + unidades)
    else:
        print("Total de unidades de sangre:", total)
        return total

#8. Cantidad de unidades de sangre donadas según provincia indicada
def total_unidades_segun_provincia(donaciones, inventario_sangre):
    Inventario_sangre = []

    try:
        with open(inventario_sangre, "r") as archivo_inventario:
            for linea_inventario in archivo_inventario:
                datos_inventario = linea_inventario.strip().split(",")
                provincia = datos_inventario[0].strip()
                unidades = int(datos_inventario[1])
                Inventario_sangre.append([provincia, unidades])

        Donaciones_por_provincia = []

        with open(donaciones, "r") as archivo_donaciones:
            for linea_donacion in archivo_donaciones:
                datos_donacion = linea_donacion.strip().split(",")
                provincia = datos_donacion[4].strip()
                unidades_donadas = int(datos_donacion[2].strip())

                unidades = 0
                for elemento in Inventario_sangre:
                    if elemento[0] == provincia:
                        unidades += elemento[1]

                provincia_encontrada = False
                for elemento in Donaciones_por_provincia:
                    if elemento[0] == provincia:
                        elemento[1] += unidades_donadas
                        provincia_encontrada = True
                        break

                if not provincia_encontrada:
                    Donaciones_por_provincia.append([provincia, unidades_donadas])

        for provincia, total_unidades in Donaciones_por_provincia:
            print("Provincia:", provincia, "Unidades donadas:", total_unidades)
    except FileNotFoundError:
        print("Archivo no encontrado.")
    except ValueError:
        print("Error en el formato de los datos.")

#9. Filtrado por tipo de sangre y centro médico:
def leer_archivo(nombre_archivo):
    with open(nombre_archivo, 'r') as archivo:
        lineas = archivo.readlines()
    return [linea.strip().split(',') for linea in lineas]

def filtrar_centro_medico(centro_medico, fecha, tipos_sangre, donaciones, index=0, unidades=None):
    if unidades is None:
        unidades = [0] * len(tipos_sangre)
    
    if index >= len(donaciones):
        print("Centro médico: ", centro_medico)
        print("Fecha:", fecha)
        print("Cantidad de unidades trasladadas, según tipo de sangre:")
        for i, tipo in enumerate(tipos_sangre):
            print(f"Tipo {tipo}: {unidades[i]} unidades")
        return
    
    donacion_fecha, tipo_sangre, unidades_donadas, donacion_centro = donaciones[index]
    
    if donacion_centro == centro_medico and donacion_fecha == fecha:
        for i in range(len(tipos_sangre)):
            if tipos_sangre[i] == tipo_sangre:
                unidades[i] += int(unidades_donadas)
                break
    
    filtrar_centro_medico(centro_medico, fecha, tipos_sangre, donaciones, index + 1, unidades)

#10. Filtrado de listado de donaciones por persona.
def filtrar_listado_donaciones_persona(cedula, archivo_donaciones):
    try:
        with open(archivo_donaciones, "r") as archivo:
            for donaciones in archivo:
                datos = donaciones.strip().split(",")
                if datos[0] == cedula:
                    fecha = datos[1] 
                    unidades = datos[2] 
                    provincia = datos[4]
                    print("Fecha: ", fecha, "Cantidad de unidades: ",unidades, "Provincia: ", provincia)
    except FileNotFoundError:
        print("El archivo",archivo_donaciones,"no se ha encontrado en el sistema.")

#Fichero personas
# Función para guardar la lista en el archivo personas.txt
def guardarArchivo(lista, nombreDelArchivo):
    with open(nombreDelArchivo, 'w') as archivo:
        for elemento in lista:
            archivo.write(','.join(elemento) + '\n')

# Función para leer la lista en el archivo personas.txt
def leerArchivo(nombre_archivo):
    lista = []
    try:
        with open(nombre_archivo, 'r') as archivo:
            for linea in archivo:
                lista.append(linea.strip().split(','))
    except FileNotFoundError:
        print(f"El archivo {nombre_archivo} no existe.")
    return lista

## Función para leer la lista en el archivo donaciones.txt
def leerArchivo(nombre_archivo):
    donaciones= []
    try:
        with open(nombre_archivo, 'r') as archivo:
            for linea in archivo:
                donaciones.append(linea.strip().split(','))
    except FileNotFoundError:
        print("El archivo", nombre_archivo, "no existe.")
    return donaciones
# Lista global de donantes
personas = leerArchivo("personas.txt")
donaciones = leerArchivo("donaciones.txt")
inventario_sangre= leerArchivo("inventario_sangre.txt")

#C. Visualizar menú principal
def main():
    while True:
        print("\nMenú Principal:")
        print("1. Verificación de donante")
        print("2. Registro de persona donante")
        print("3. Consulta de persona donante")
        print("4. Actualizar la información del donante")
        print("5. Registrar una donación de sangre")
        print("6. Registro de donación de sangre a centros médicos")
        print("7. Total de unidades por inventario ")
        print("8. Total de unidades según provincia ")
        print("9. Filtrado por tipo de sangre y centro médico")
        print("10. Filtrado de listado de donaciones por persona.")
        opcion = input("Selecciona una opción: ").strip()
        if opcion == "1":
            entrevistar_donante()
        elif opcion == "2":
            cedula= (input("Digite la cédula: "))
            nombre= (input ("Digite el nombre: "))
            tipo_sangre= (input ("Digite el tipo de sangre: "))
            edad= (input("Digite la edad: "))
            sexo= (input("Digite el sexo: "))
            fecha_registro= (input("Digite la fecha de registro: "))
            antecedente_medico= input("Digite los antecedentes médicos: ")
            registrar_donante(cedula, nombre, tipo_sangre, edad, sexo, fecha_registro, antecedente_medico)
        elif opcion == "3":
            cedula= input ("Digite el número de cédula a consultar: ")
            consultar_donante(cedula)
        elif opcion == "4":    
            cedula= input ("Digite el número de cédula a actualizar: ")
            antecedentes= input ("Digite los antecedentes a actualizar: ")
            tipo_sangre= input ("Digite el tipo de sangre a actualizar: ")
            actualizar_donante(cedula, antecedentes, tipo_sangre)
        elif opcion == "5":
                cedula= (input("Cédula: "))
                fecha_donacion= (input ("Fecha de donación: "))
                unidades_donadas= (input("Unidades donadas: "))
                tipo_sangre= (input ("Tipo de sangre: "))
                provincia= (input("Provincia: "))
                registrar_entrada_donacion(cedula, fecha_donacion, unidades_donadas, tipo_sangre, provincia)    
        elif opcion == "6":
            fecha_salida= input("Ingrese la fecha de salida: ")
            tipo_sangre= input("Ingrese el tipo de sangre: ")
            total_unidades= input("Ingrese el total de unidades: ")
            centro_medico= input("Ingrese el centro médico: ")
            registrar_salida_unidades(fecha_salida, tipo_sangre, total_unidades, centro_medico)
        elif opcion == "7":
            archivo = "inventario_sangre.txt"
            tipos_de_sangre = total_unidades_inventario(archivo)
            sumar_unidades_sangre(tipos_de_sangre)        
        elif opcion == "8":
            donaciones = "donaciones.txt"
            inventario_sangre = "inventario_sangre.txt"
            total_unidades_segun_provincia(donaciones, inventario_sangre)
        elif opcion == "9":
            salidas_sangre = leer_archivo("salidas_sangre.txt")
            tipos_sangre = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
            centro_medico= input("Digite el nombre del centro médico: ")
            fecha= input("Digite la fecha solicitada: ")
            filtrar_centro_medico(centro_medico, fecha, tipos_sangre, salidas_sangre)
        elif opcion == "10":
            archivo_donaciones = "donaciones.txt"
            cedula = input("Digite el número de cédula: ")
            print("La persona con cédula", cedula, "ha realizado las siguientes donaciones:")
            filtrar_listado_donaciones_persona(cedula, archivo_donaciones)
            
main()