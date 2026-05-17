#Definición de variables de datos de tipo lista:
# 1. Lista para almacenar los expedientes médicos
Expedientes = []
Citas = []
Diagnósticos = []

# 2. Definir todas las funciones de la tarea 2
def agregar_expediente(expediente):
    global Expedientes
    Expedientes.append (expediente) 
    print ("Se ha agregado exitosamente a la persona: ", expediente[0], "= ", expediente[1])

def consultar_expediente(id_paciente):
    global Expedientes
    for expediente in Expedientes:
        if expediente[0] == id_paciente:
            print("El ID del paciente es:", expediente[0])
            print("Nombre del paciente:", expediente[1])
            print("Edad:", expediente[2])
            print("Sexo:", expediente[3])
            print("Antecedentes:", expediente[4])
            print("Medicamentos:", expediente[5])
            break

def actualizar_expediente(id_paciente, antecedentes, medicamentos):
    global Expedientes
    for expediente in Expedientes:
        if expediente[0] == id_paciente:
            expediente[4] = medicamentos
            expediente[5] = antecedentes
            print("Se ha actualizado los registros de antedecentes/medicamento del paciente cedula:",expediente [0], " Nombre: ", expediente [1])
            break
    
def eliminar_expediente(id_paciente):
    global Expedientes
    pacientes_Aceptados=[]
    for paciente in Expedientes:
        if paciente[0]!=id_paciente:
            pacientes_Aceptados.append(paciente)
        else:
            print("Se ha eliminado exitosamente el paciente cédula: ", paciente [0]," Nombre: ", paciente [1])
            
    Expedientes= pacientes_Aceptados

def total_personas():
    global Expedientes_pacientes
    total_de_pacientes = len(Expedientes_pacientes)
    masculinos_totales = sum (1 for paciente in Expedientes_pacientes if paciente[3] == "Masculino")
    femeninos_totales = sum (1 for paciente in Expedientes_pacientes if paciente[3]== "Femenino")

    porcentaje_masculino = (masculinos_totales / total_de_pacientes) * 100 
    porcentaje_femenino = (femeninos_totales / total_de_pacientes) * 100

    print("\n")
    print("Total Pacientes: ", total_de_pacientes)
    print("Total pacientes masculinos: ", masculinos_totales, " para un ", f"{porcentaje_masculino:.2f}%" )
    print("Total pacientes femeninos: ", femeninos_totales, " para un ", f"{porcentaje_femenino:.2f}%")
    print("\n")
    
def estadisticas_edades():
    global Expedientes
    edades = [paciente[2] for paciente in Expedientes]
    edad_promedio = sum(edades) / len(Expedientes)
    edad_maxima = max(edades)
    edad_minima = min(edades)

    print("\n")
    print(f"Edad promedio: {edad_promedio:.2f}")
    print(f"Edad máxima: {edad_maxima}")
    print(f"Edad mínima: {edad_minima}")
    print("\n")

def filtrar_por_enfermedad(enfermedad):
    global Expedientes
    enfermedad = [paciente for paciente in Expedientes if enfermedad in paciente[4][0] or enfermedad in paciente[4][1]]
    if enfermedad:
        print(f"Pacientes afectados por {enfermedad}:")
        for i, paciente in enumerate(enfermedad, 1):
            print(f"Paciente {i}: {paciente[0]}, {paciente[1]}")
        print(f"Total pacientes diagnosticados: {len(enfermedad)}")
    else:
        print(f"No se encontraron pacientes con {enfermedad}")               

def imprimir_receta(medicamento):
    global Expedientes
    pacientes_con_medicamento = [paciente for paciente in Expedientes if medicamento in paciente[5][0] or medicamento in paciente[5][1]]
    if pacientes_con_medicamento:
        print(f"Pacientes con receta: {medicamento}")
        for i, paciente in enumerate(pacientes_con_medicamento, 1):
            print(f"Paciente {i}: {paciente[0]}, {paciente[1]}")
        print(f"Total pacientes recetados: {len(pacientes_con_medicamento)}")
    
    else : 
        return ("Salir del sistema")


# 3. Sub_menú 1. Gestionar expediente médico
def menu_gestionar_expediente():
    while True:
        print("\nGestionar Expediente Médico:")
        print("a. Agregar expediente")
        print("b. Consultar expediente")
        print("c. Actualizar expediente")
        print("d. Eliminar expediente")
        print("e. Total de personas")
        print("f. Estadísticas de edades")
        print("g. Filtrar por enfermedad")
        print("h. Imprimir receta")
        print("i. Volver al menú principal")
        opcion = input("Selecciona una opción: ").strip().lower()

        if opcion == 'a':
            agregar_expediente([5013203352,"Jorge Perez Soto",30, "Masculino", ["Diabetes","Cáncer"],["Insulina","Aspirina"]])
            agregar_expediente([609830473, "Abigaíl Espinoza Chinchilla", 36, "Femenino", ["Artritis", "Hipertensión"],["Dicoflenaco", "Enalapril Maleato 5mg"]])
            agregar_expediente([706340264, "Christian Ortiz Cascante", 25, "Masculino", ["Neumonía", "Asma"], ["Cefotaxima", "Salbutanol"]])
            agregar_expediente([403450244, "Carmen Solís Estrada", 45, "Femenino", ["Diabetes", "Endometriosis"], ["Insulina", "Dienogest"]])
            agregar_expediente([101230456, "Fabián Esquivel Duarte", 50, "Masculino", ["Diabetes", "Cáncer de próstata"], ["Insulina", "Goreselina"]])
            agregar_expediente([204670467, "Anastacia Villareal Ríos", 48, "Femenino", ["Mastitis", "Cáncer"], ["Metotrexato", "Aspirina"]])
            agregar_expediente([503470456, "Leandro Dinarte Ramírez", 27, "Masculino", ["Diabetes", "Hipertensión"], ["Insulina", "Enalapril Maleato 5mg"]])
            agregar_expediente([607850545, "Ulises Torres Castro", 65, "Masculino", ["Diabetes", "Neumonía"], ["Insulina", "Cefotaxima"]])
            agregar_expediente([805740467, "Aurora Jiménez Espinoza", 65, "Femenino", ["Diabetes", "Hipertensión"], ["Insulina", "Enalapril Maleato 5mg"]])
            agregar_expediente([908780606, "Bryan Castro Hernández", 36, "Masculino", ["Úlcera", "Cáncer"], ["Cimetidina", "Aspirina"]]) 
            print ("Total de expedientes: ", (len(Expedientes)))         
            
        elif opcion == 'b':
            id_paciente = int(input("Ingresa el ID del paciente a consultar: "))
            consultar_expediente (id_paciente)
        elif opcion == 'c':
            id_paciente = int(input("ID del paciente: "))
            antecedentes = input("Nuevos antecedentes: ")
            medicamentos = input("Nuevos medicamentos: ")
            actualizar_expediente(id_paciente, antecedentes, medicamentos)
        elif opcion == 'd':
            id_paciente = int(input("ID del paciente: "))
            eliminar_expediente(403450244)
        elif opcion == 'e':
            total_personas()
        elif opcion == 'f':
            estadisticas_edades()
        elif opcion == 'g':
            enfermedad = input("Enfermedad: ")
            filtrar_por_enfermedad(enfermedad)
        elif opcion == 'h':
            pacientes_con_medicamento = input("Medicamento: ")
            imprimir_receta(pacientes_con_medicamento)
            
        elif opcion == 'i':
            break
        else:
            print("Opción no válida, por favor selecciona una opción válida.")
            
# 4.Nuevas funciones
Expedientes_pacientes= [([5013203352,"Jorge Perez Soto",30, "Masculino", ["Diabetes","Cáncer"],["Insulina","Aspirina"]])
             ,([609830473, "Abigaíl Espinoza Chinchilla", 36, "Femenino", ["Artritis", "Hipertensión"],["Dicoflenaco", "Enalapril Maleato 5mg"]])
             ,([706340264, "Christian Ortiz Cascante", 25, "Masculino", ["Neumonía", "Asma"], ["Cefotaxima", "Salbutanol"]])
             ,([403450244, "Carmen Solís Estrada", 45, "Femenino", ["Diabetes", "Endometriosis"], ["Insulina", "Dienogest"]])
             ,([101230456, "Fabián Esquivel Duarte", 50, "Masculino", ["Diabetes", "Cáncer de próstata"], ["Insulina", "Goreselina"]])
             ,([204670467, "Anastacia Villareal Ríos", 48, "Femenino", ["Mastitis", "Cáncer"], ["Metotrexato", "Aspirina"]])
             ,([503470456, "Leandro Dinarte Ramírez", 27, "Masculino", ["Diabetes", "Hipertensión"], ["Insulina", "Enalapril Maleato 5mg"]])
             ,([607850545, "Ulises Torres Castro", 65, "Masculino", ["Diabetes", "Neumonía"], ["Insulina", "Cefotaxima"]])
             ,([805740467, "Aurora Jiménez Espinoza", 65, "Femenino", ["Diabetes", "Hipertensión"], ["Insulina", "Enalapril Maleato 5mg"]])
             ,([908780606, "Bryan Castro Hernández", 36, "Masculino", ["Úlcera", "Cáncer"], ["Cimetidina", "Aspirina"]]) ] 

def mostrar_lista_expedientes():
    global Expedientes
    expedientes_ordenados = sorted(Expedientes, key=lambda x: x[1])
    print("Cédula. Nombre.")
    for cedula, nombre, _, _, _, _ in expedientes_ordenados:
        print(f"Cédula: {cedula}. Nombre: {nombre}")
    print(f"Total pacientes existentes: {len(expedientes_ordenados)}")
    
def agregar_cita_medica(cita):
    global Citas
    id_paciente, fecha, hora, centro_medico, especialidad, nombre_especialista = cita
    Citas.append(cita)
    print("Se ha registrado exitosamente la cita médica del paciente cédula: ", id_paciente)
    print("Fecha: ", fecha, "y hora", hora)
    print("Lugar: ", centro_medico)
    print("Nombre de especialista: ", nombre_especialista)

def cancelar_cita_medica(id_paciente, fecha):
    global Citas
    cancelar_cita_medica=[]
    for paciente in Citas:
        if paciente[0]!=id_paciente:
            cancelar_cita_medica.append(paciente)
            print("La cita del paciente", id_paciente [0], fecha [1] , "ha sido cancelada") 
        else:
            print("La cita del paciente", id_paciente [0], fecha [1] , " no ha sido cancelada")    
    
    Citas= cancelar_cita_medica

def mostrar_citas_medicas(fecha, centro_medico):
    global Citas
    citas_agregadas = [cita for cita in Citas if cita[1] == fecha and cita[3] == centro_medico]
    citas_agregadas = sorted(citas_agregadas, key=lambda x: x[2])
    print("Fecha:", fecha, "Citas en el Centro Médico: ", centro_medico)
    for cita in citas_agregadas:
        print(f"Cédula: {cita[0]}, Nombre: {cita[5]}")
    print("Total citas programadas: ", len(citas_agregadas))
    
def registrar_diagnostico(id_paciente, diagnostico, fecha_de_registro, estado):
    global Diagnósticos
    Diagnósticos.append([id_paciente, diagnostico, fecha_de_registro, estado])
    print("Se ha registrado exitosamente el diagnóstico del paciente:", id_paciente)

def imprimir_diagnosticos(id_paciente):
    global Diagnósticos
    diagnosticos = [paciente for paciente in Diagnósticos if paciente[0] == id_paciente]
    diagnosticos = sorted(diagnosticos, key=lambda x: x[1])
    if diagnosticos:
        print("Fecha registro, diagnóstico, estado")
        for diagnostico in diagnosticos:
            print(f"{diagnostico[2]}, {diagnostico[1]}, {diagnostico[3]}")
    else:
        print("No se encontraron diagnósticos para el paciente con ID", id_paciente)

def actualizar_diagnostico(id_paciente, diagnostico, estado):
    global Diagnósticos
    for diagnosticos in Diagnósticos:
        if diagnosticos[0] == id_paciente:
            diagnosticos[1] = diagnostico
            diagnosticos[3] = estado
            print("Se ha actualizado satisfactoriamente el diagnóstico del paciente con ID:", id_paciente,
                "al nuevo estado (activo/inactivo):", estado)
            break
    else:
        print("No se encontraron diagnósticos para el paciente con ID", id_paciente)


#5. Sub_menú 2. Gestionar citas
def gestionar_citas ():
    while True:
        print("1. Ordenar nombres")
        print ("2. Agregar cita médica")
        print ("3. Cancelar una cita médica")
        print ("4. Mostrar citas médicas programas por el centro médico")
        print ("5.Registrar diagnóstico médico por paciente ")
        print("6.Imprimir el detalle de los diagnósticos existentes de un paciente")
        print ("7. Actualizar diagnóstico")
        print("8. Salir del sistema")
        opcion = input("Selecciona una opción: ")


        if opcion == "1":
            mostrar_lista_expedientes()
    
        elif opcion == "2":
        #id_paciente = (int(input("Ingrese el id_paciente: ")))
        #fecha = (input("Ingrese la fecha en formato: "))
        #hora = (input("Hora: "))
        ##centro_medico = input("Centro médico: ")
        #nombre_especialista = input("Nombre del especialista: ")
        #print ("Nombre especialista: ", nombre_especialista)
        #print("Se ha registrado exitosamente la cita médica del paciente cédula:", id_paciente, "la fecha y hora" , fecha , hora, "en el lugar: ", centro_medico)
            agregar_cita_medica([5013203352, "10/10/24", "10:30", "Hospital Monseñor Sanabria", "Oncología", "Andrés Hernández"])
            agregar_cita_medica([609830473, "10/11/24", "10:45", "Hospital Monseñor Sanabria", "Cardiología", "Camila Estrada"])
            agregar_cita_medica([706340264, "20/12/24", "14:15", "ASMO", "Medicina General", "Kristel Garita"])
            print ("Total de citas médicas registrados actualmente: " , len(Citas))

        elif opcion == "3":
            id_paciente = int(input("Ingrese el ID del paciente: "))
            fecha= input("Ingrese la fecha de la cita a cancelar: ")
            cancelar_cita_medica("5013203352","10/10/24")
            print("La cita del paciente", id_paciente, fecha , "ha sido cancelada")
    
        elif opcion == "4":
            fecha= input ("Seleccione la fecha de la cita a mostrar: ")
            centro_medico= input ("Seleccione el centro medico de la cita a mostrar: ")
    
            mostrar_citas_medicas(fecha, centro_medico)

        elif opcion == "5":
            id_paciente = input("Ingrese el número de ID: ")
            diagnostico = input("Ingrese el diagnóstico: ")
            fecha_de_registro = input("Ingrese la fecha: ")
            estado = input("Ingrese el estado (Activo/Inactivo: ")

            registrar_diagnostico(id_paciente,diagnostico, fecha_de_registro, estado)

            registrar_diagnostico(5013203352,["Diabetes","Cáncer"] , "10/10/24", "Activo")
            registrar_diagnostico(609830473,["Artritis", "Hipertensión"],"10/11/24", "Activo")
            registrar_diagnostico(706340264, ["Neumonía", "Asma"], "20/12/24", "Inactivo")
            print ("Total de diagnósticos registrados actualmente: " , len(Diagnósticos))

        elif opcion == "6":
            id_paciente = int (input("Ingrese el ID del paciente: "))
            imprimir_diagnosticos(id_paciente) 
    
        elif opcion == "7":
            id_paciente= int(input("Ingrese el número de ID del paciente: "))
            diagnostico= input("Ingrese el nuevo diagnóstico: ")
            estado=input("Ingrese el estado (activo/inactivo): ")
        
            actualizar_diagnostico(id_paciente, diagnostico, estado)

#6. Visualizar menú principal
def main():
    while True:
        print("\nMenú Principal:")
        print("1. Gestionar expediente médico")
        print("2. Gestionar citas y diagnósticos médicos")
        print("3. Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == '1':
            menu_gestionar_expediente()
        elif opcion == '2':
            gestionar_citas ()
        elif opcion == '3':
            print("Salir")
            break
        else:
            print("Opción no válida, por favor selecciona una opción válida.")
main()
