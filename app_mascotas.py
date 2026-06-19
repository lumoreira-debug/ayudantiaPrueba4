import modulo_mascotas as ma

ma.limpiar()

while True:
    ma.mostrar_menu()
    opcion = ma.leer_opcion()
    
    match (opcion):
        case 1:
            print("---AGREGAR MASCOTA---")
            ma.agregar_mascota()
            
        case 2:
            nombre=input("----Ingrese mascota a buscar por su nombre----\n")
            posicion =ma.buscar_mascota(nombre)
            if ma.buscar_mascota(nombre) != -1:
                print(f"Mascota encontrada en la posicion {posicion}")
                print(ma.listar_mascotas[posicion])
            else:
                print("NO se encontro ninguna mascota con ese nombre")
            ma.pausar()
        case 3:
            pass
        case 4:
            pass
        case 5:
            pass
        case 6:
            break