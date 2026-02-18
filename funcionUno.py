#Funcion para crear una lista de diccionarios
def crear_Lista_de_Diccionarios(id,documento,nombres,esBecado,cantidadstudiantes):  
    estudiantes=[]
    for i in range(cantidadEstudiantes):
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("documento: ")
        estudiante["esBecado"]=input("esBecado: ")
        estudiante["nombres"]=input("nombres: ")
        estudiantes.append(estudiante)
    return estudiantes
