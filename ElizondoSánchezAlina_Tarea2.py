print("Programa 1. Gestión de Expedientes Médicos")
#Crea un programa que permita registrar información detallada de 
#pacientes, incluyendo su id (cédula), nombre, edad, sexo, antecedentes
#médicos y medicamentos recetados e implementar funciones para, 
#consultar, agregar, actualizar, eliminar expedientes médicos y finalmente porcentaje de pacientes.

Expedientes = []

def main():
    global Expedientes
    paciente([5013203352,"Jorge Perez Soto",30, "Masculino", ["Diabetes","Cáncer"],["Insulina","Aspirina"]])
    paciente([609830473, "Abigaíl Espinoza Chinchilla", 36, "Femenina", ["Artritis", "Hipertensión"],["Dicoflenaco", "Enalapril Maleato 5mg"]])
    paciente([706340264, "Christian Ortiz Cascante", 25, "Masculino", ["Neumonía", "Asma"], ["Cefotaxima", "Salbutanol"]])
    paciente([403450244, "Carmen Solís Estrada", 45, "Femenina", ["Diabetes", "Endometriosis"], ["Insulina", "Dienogest"]])
    paciente([101230456, "Fabián Esquivel Duarte", 50, "Masculino", ["Diabetes", "Cáncer de próstata"], ["Insulina", "Goreselina"]])
    paciente([204670467, "Anastacia Villareal Ríos", 48, "Femenina", ["Mastitis", "Cáncer"], ["Metotrexato", "Aspirina"]])
    paciente([503470456, "Leandro Dinarte Ramírez", 27, "Masculino", ["Diabetes", "Hipertensión"], ["Insulina", "Enalapril Maleato 5mg"]])
    paciente([607850545, "Ulises Torres Castro", 65, "Masculino", ["Diabetes", "Neumonía"], ["Insulina", "Cefotaxima"]])
    paciente([805740467, "Aurora Jiménez Espinoza", 65, "Femenina", ["Diabetes", "Hipertensión"], ["Insulina", "Enalapril Maleato 5mg"]])
    paciente([908780606, "Bryan Castro Hernández", 36, "Masculino", ["Úlcera", "Cáncer"], ["Cimetidina", "Aspirina"]])
    

print()
#a. agregar_expediente(id_paciente, nombre, edad, sexo, antecedentes, medicamentos)id_paciente es la cedula
print ("AGREGAR EXPEDIENTE")

def agregar_expediente(paciente):
    global Expedientes
    Expedientes.append(paciente)
    print("Se ha agregado exitosamente a la persona: ", paciente[0],paciente[1])

main ()

print()
#B. CONSULTAR_EXPEDIENTE(ID_PACIENTE)
print("CONSULTAR EXPEDIENTE")
def consultar_expediente(id_paciente):
    for paciente in Expedientes:
        if paciente[0] == id_paciente:
            return paciente


id_paciente = 609830473
consultar_expediente = consultar_expediente(id_paciente)

if consultar_expediente:
   print("ID Paciente:",consultar_expediente [0])
   print("Nombre:" ,consultar_expediente[1]) 
   print("Edad:" ,consultar_expediente[2] )
   print("Sexo:" ,consultar_expediente[3])
   print("Antecedentes Médicos:",consultar_expediente [4])
   print("Medicamentos Recetados:",consultar_expediente[5])

                     
print()
#C. ACTUALIZAR_EXPEDIENTE(ID_PACIENTE, ANTECEDENTES, MEDICAMENTOS)
print ("ACTUALIZAR EXPEDIENTE")
def actualizar_expediente(id_paciente, antecedentes, medicamentos):
    global Expedientes
    for l in range(0, len(Expedientes)):
        paciente_temp= Expedientes[3]
        if paciente_temp[0] == id_paciente:
            paciente_temp[4]=antecendentes
            paciente_temp[5]=antecendentes
            Expedientes[3]=paciente_temp

actualizar= "403450244"
Expedientes [3][4]=["Neumonía","Asma"]
Expedientes [3][5]=["Cefotaxima","Salbutanol"]
print ("Se ha actualizado los registros de antecedente/medicamento del paciente", "ID Paciente:", Expedientes [3][0], "Nombre:", Expedientes [3][1])
print()

# d. ELIMINAR_EXPEDIENTE(id_paciente)
print ("ELIMINAR EXPEDIENTE")
print ("Eliminar datos del Paciente 6: Anastacia Villareal Ríos")
def eliminar_expediente (id_paciente_5):
 global Expedientes
 Expedientes= [paciente for paciente  in Expedientes if Expedientes[0]!= 204670467]
print ("Se ha eliminado exitosamente el paciente cédula", "ID Paciente: ", Expedientes[5][0], "Nombre: ", Expedientes[5][1])
print(len (Expedientes))

#e. TOTAL_PERSONAS()
#Total de pacientes en general
print ("TOTAL DE PACIENTES: ")
def total_personas(Expedientes):
    return (len(Expedientes))
Total =  total_personas(Expedientes)
print ("Total Pacientes:", Total)

#Total pacientes masculinos
def total_masculinos(Expedientes):
    contador_masculinos = 0
    for paciente in Expedientes:
        if paciente[3] == "Masculino":
            contador_masculinos += 1
    return contador_masculinos

total_pacientes_masculinos = total_masculinos(Expedientes)
print("Total de pacientes masculinos:", total_pacientes_masculinos)
print ("Porcentaje: ", total_pacientes_masculinos*100/len(Expedientes),"%") 

#Total pacientes femeninas
def total_femeninas(Expedientes):
    contador_femeninas = 0
    for paciente in Expedientes:
        if paciente[3] == "Femenina":
            contador_femeninas += 1
    return contador_femeninas

total_pacientes_femeninas = total_femeninas(Expedientes)
print("Total de pacientes femeninas:", total_pacientes_femeninas)
print ("Porcentaje: ", total_pacientes_femeninas*100/len(Expedientes),"%")


print("PROGRAMA2.Estadísticas de Edades:")

#Edad promedio
edades = [expediente [2]for expediente in Expedientes]
promedio= sum(edades)/len (edades)
print ("Edad promedio:", promedio)


#Edad máxima
edad_max= max(edades)
print ("Edad máxima:", edad_max)


#Edad mínima
edad_min= min(edades)
print ("Edad mínima:", edad_min)



print()
#Programa3.Filtrado de Pacientes por Enfermedad:
print("PROGRAMA 3.Filtrado de Pacientes por Enfermedad:")
#Escribe un programa que permita a los Gerentes en SIS filtrar pacientes por una enfermedad específica
#y mostrar la lista de pacientes afectados por esa enfermedad.
print("Pacientes afectados por diabetes:")
def filtrar_por_enfermedad (Antecedente, Diabetes):
    return [enfermedad for enfermedad in Expedientes if Diabetes in enfermedad[4]]

Pacientes_con_diabetes = filtrar_por_enfermedad(Expedientes, "Diabetes")
print (Pacientes_con_diabetes)
print ("Total pacientes diagnosticados:", len(Pacientes_con_diabetes))


print()

#Programa4.Filtrado de pacientes por receta médica:
print("PROGRAMA 4.Filtrado de pacientes por receta médica:")
#Implementa un sistema de consultas de medicamentos que permita imprimir los pacientes que
#han recibido una receta con un medicamento en específico    

print ("Pacientes con receta: Insulina")    
def imprimir_receta(Expedientes, Insulina):
    return [receta for receta in Expedientes
            if Insulina in receta[5]]

Pacientes_con_receta = imprimir_receta(Expedientes, "Insulina")
print ("Pacientes recetados con insulina", (Pacientes_con_receta)) 
print ("Total pacientes recetados:", len(Pacientes_con_receta))

agregar_expediente (Expedientes)
