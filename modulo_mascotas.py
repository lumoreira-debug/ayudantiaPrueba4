import os, time

listar_mascotas = []

def limpiar():
    os.system("cls")

def pausar():
    time.sleep(2)


def mostrar_menu():
    print("""
========== MENÚ PRINCIPAL ==========
1. Agregar mascota
2. Buscar mascota
3. Eliminar mascota
4. Actualizar estados
5. Mostrar mascotas
6. Salir
===================================== """)
    
def leer_opcion():
    try:
        opcion = int(input("Ingrese opción:\n"))
        if opcion >= 1 and opcion <= 6:
            return opcion
        else:
            print("ERROR, debe ingresar una de las opciones")
    except:
        print("ERROR, debe ser un valor númerico")

def validar_nombre(nombre):
    if len(nombre) > 0:
        return True
    else:
        print("ERROR, no debe estar vacio")

def validar_especie(especie):
    if len(especie) >0:
        return True
    else:
        print("ERROR no debe estar vacio")

def validar_edad(edad):
    if (edad) >0:
        return True
    else:
        print("ERROR, no debe estar vacio")

def validar_peso(peso):
    if (peso)>0:
        return True
    else:
        print("ERROR, no debe estar vacio")
def agregar_mascota():
    while True:
        nombre=str(input("Ingrese mascota:\n")).strip()
        if validar_nombre(nombre):
            break
        
    while True:
        especie=str(input("Ingrese especie de su mascota:\n")).strip()
        if validar_especie(especie):
            break
        
    while True:
        try:
            edad=int(input("Ingrese edad:\n"))
            if validar_edad(edad):
                break
        except:
            print("ERROR, debe ser numerico")
    
    while True:
        try:
            peso=float(input("Ingrese peso:\n"))
            if validar_peso(peso):
                break
        except:
            print("ERROR, debe ser numerico")
    #--- aqui voy a crear mi diccionario
    mascota ={
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
        "peso": peso,
        "saludable": False
    }
    listar_mascotas.append(mascota)
    print("<<mascota agregado exitosamente>>")

def buscar_mascota(nombre):
    # m es el indice (0, 1, 2, 3...)
    #recorro la lista de mascotas
    for m in range(len(listar_mascotas)):
        if listar_mascotas[m]["nombre"] == nombre:
            return m
    return -1
    
def eliminar_mascota():
    pass

def actualizar_datos():
    pass



