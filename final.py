diccionarioHerramientas = {        
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]}
diccionarioBodega = {
        'H001': [89990, 8], 'H002': [12990, 15], 'H003': [149990, 3],
        'H004': [199990, 0], 'H005': [34990, 6], 'H006': [79990, 4]
}
opcion = 0

def menu():


    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")

def leerOpcion():
    opcionValida = False
    while opcionValida ==False:

        try:
            opcion = int(input("ingrese su opcion: "))
            match opcion:
                case 1:
                    return 1
                case 2:
                    return 2
                case 3:
                    return 3
                case 4:
                    return 4
                case 5:
                    return 5
                case 6:
                    return 6
                case _:
                    print("Debe seleccionar una opción válida")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6")





#-opcion 1
def solicitarCategoria ():
    categoria = input("Ingrese el nombre de una categoria: ")
    return categoria




def unidadesCategoria(diccionarioHerramientas, diccionarioBodega, categoria):

    total = 0

    for codigo, datos in diccionarioHerramientas.items():

        if datos[1].lower() == categoria.strip().lower() and buscarCodigo(diccionarioBodega, codigo):

            total += diccionarioBodega[codigo][1]

    print(f"El total de unidades disponibles es: {total}")





def busquedaPrecio(herramientas, bodega, precioMinimo, precioMaximo):
    resultados = []
    for codigo, datos in bodega.items():
        precio, unidades = datos
        if precioMinimo <= precio <= precioMaximo and unidades > 0 and buscarCodigo(herramientas, codigo):
            resultados.append(f"{herramientas[codigo][0]}--{codigo}")
    resultados.sort(key=str.lower)
    if resultados:
        print(f"Las herramientas encontradas son: {resultados}")
    else:
        print("No hay herramientas en ese rango de precios.")




def actualizarPrecio(bodega, codigo, nuevoPrecio):
    if buscarCodigo(bodega, codigo):
        bodega[codigo][0] = nuevoPrecio
        return True
    return False

def eliminarHerramienta(herramientas, bodega, codigo):
    if buscarCodigo(herramientas, codigo) and buscarCodigo(bodega, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False


#----------------------------------------
#validadores para la opcion 4
def validarCodigo(codigo):
    if codigo.strip() != "":
        return True
    else:
        return False

def buscarCodigo(diccionarioHerramienta, codigo):
    for clave in diccionarioHerramienta:
        if clave == codigo:
            return True

    return False
    

def validarNombre(nombre):
    if nombre.strip() != "":
        return True
    else:
        return False

def validarCategoria(categoria):
    if categoria.strip() != "":
            return True
    else:
            return False

def validarSubCategoria(subcategoria):
    if subcategoria.strip() != "":
            return True
    else:
            return False

def validarMarca(marca):
    if marca.strip() != "":
            return True
    else:
            return False

def validarPaisOrigen(pais):
    if pais.strip() != "":
            return True
    else:
            return False

def validarEsElectrica(esElectrica):
    return esElectrica.strip().lower() in ("s","n")
    

def validarPrecio(precio):
     if precio >0:
          return True
     else:
          return False

def validarUnidades(unidades):
     if unidades >=0:
          return True
     else:
          return False

def agregarHerramientas(diccionarioHerramientas, diccionarioBodega, codigo, nombre,
                        categoria, subcategoria, marca, pais, esElectrica, precio, unidades):

    if buscarCodigo(diccionarioHerramientas, codigo) == True or buscarCodigo(diccionarioBodega, codigo) == True:
        return False

    diccionarioHerramientas[codigo] = [
        nombre,
        categoria,
        subcategoria,
        marca,
        pais,
        esElectrica
    ]

    diccionarioBodega[codigo] = [precio, unidades]

    return True
     
#---------------------------------------
#-opcion 4
def opcion4(diccionarioHerramientas, diccionarioBodega):

    #agregar el codigo
    codigoValido = False
    while codigoValido ==False:
        codigo = input("ingrese el codigo de la herramienta: ").strip().upper()

     #validar que el codigo es valido y que no se repita


        if validarCodigo(codigo) == False:
            print("codigo invalido, no puede estar vacio")
        elif buscarCodigo(diccionarioHerramientas, codigo) == True or buscarCodigo(diccionarioBodega, codigo) == True:
            print("¡El código ya existe! Ingrese otro.")
        else: codigoValido =True

    #agregar el nombre
    nombreValido =False
    while nombreValido ==False:
        nombre = input("ingrese el nombre de la herramienta: ").strip()
        if validarNombre(nombre) == True:
            nombreValido = True
        else:
             print("El nombre no puede estar vacío")

    #agregar categoria
    categoriaValida = False
    while categoriaValida ==False:
            categoria = input("ingrese la categoria: ").strip()
            if validarCategoria(categoria) ==True:
                categoriaValida =True
            else:
                 print("La categoría no puede estar vacía")

    subcategoriaValida = False
    while subcategoriaValida ==False:
            subcategoria = input("ingrese la subcateguria: ").strip()
            if validarSubCategoria(subcategoria) ==True:
                subcategoriaValida =True
            else:
                 print("La subcategoría no puede estar vacía")
    marcaValida = False
    while marcaValida == False:
            marca = input("ingrese la marca: ").strip()
            if validarMarca(marca) ==True:
               marcaValida =True
            else:
                print("La marca no puede estar vacía")
                                            #terminar de poner los else y mensajes de error
    paisValido = False
    while paisValido ==False:
            pais = input("ingrese el pais: ").strip()
            if validarPaisOrigen(pais) ==True:
                paisValido = True
            else:
                print("El país de origen no puede estar vacío")

    esElectricaValida = False
    
    while esElectricaValida == False:
        esElectrica = input("¿Es eléctrica? s/n: ").strip().lower()

        if validarEsElectrica(esElectrica) == True:
            esElectricaValida = True

            if esElectrica == "s":
                esElectrica = True
            else:
                esElectrica = False

        else:
            print("Debe ingresar s o n")

    precioValido = False
    while precioValido ==False:
         try:
                precio = int(input("ingrese el precio: "))
                if validarPrecio(precio) ==True:
                    precioValido =True
                else:
                        print("El precio debe ser mayor que cero")
         except ValueError:
              print("error, tiene que ser un numero mayor a 0")

    unidadesValidas =False
    while unidadesValidas ==False:
            try:
                    unidades = int(input("ingrese las unidades restantes: "))
                    if validarUnidades(unidades) ==True:
                        unidadesValidas =   True
                    else:
                         print("ingrese un valor valido")
            except ValueError:
                 print("Las unidades deben ser mayores o iguales a cero")


  
    if agregarHerramientas(diccionarioHerramientas, diccionarioBodega, codigo, nombre,
                           categoria, subcategoria, marca, pais, esElectrica, precio, unidades):
        print("¡Herramienta agregada con éxito!")
    else:
        print("No se pudo agregar, código duplicado.")

    


















#-----------------------------------------


















while opcion != 6:
    menu()



    opcion = leerOpcion()

    match opcion:
        case 1:
            categoria = solicitarCategoria()
            unidadesCategoria(diccionarioHerramientas, diccionarioBodega, categoria)

        case 2:
              #buscar el precio


            while True:
                try:
                    precioMinimo = int(input("Ingrese precio mínimo: "))
                    precioMaximo = int(input("Ingrese precio máximo: "))
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue
                if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                    print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    continue
                break
            busquedaPrecio(diccionarioHerramientas, diccionarioBodega, precioMinimo, precioMaximo)




        case 3:
            while True:
                codigo = input("Ingrese código de la herramienta: ").strip().upper()
                while True:
                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))
                    except ValueError:
                        print("Debe ingresar valores enteros")
                        continue
                    if nuevoPrecio <= 0:
                        print("El precio debe ser mayor que cero")
                        continue
                    break
                if actualizarPrecio(diccionarioBodega, codigo, nuevoPrecio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
                while True:
                    repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if repetir in ("s", "n"):
                        break
                    print("Debe ingresar s o n")
                if repetir == "n":
                    break

        case 4:
            opcion4(diccionarioHerramientas, diccionarioBodega)

        case 5:
            codigo = input("Código de herramienta a eliminar: ").strip().upper()
            if eliminarHerramienta(diccionarioHerramientas, diccionarioBodega, codigo):
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        case 6:
              print("Programa Finalizado")
        case _:
              print("Debe seleccionar una opción válida")


















