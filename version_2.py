diccionarioHerramientas = {}
diccionarioBodega = {}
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
    opcion_Valida = False
    while opcion_Valida ==False:

        try:
            opcion = int(input("ingrese su opcion: "))
            match opcion:
                case "1":
                    return 1
                case "2":
                    return 2
                case "3":
                    return 3
                case "4":
                    return 4
                case "5":
                    return 5
                case "6":
                    return 6
                case _:
                    print("¡Opción inválida! Ingrese un número entre 1 y 6")
        except TypeError:print("¡Opción inválida! Ingrese un número entre 1 y 6")

#-opcion 1
def solicitarCategoria ():
    categoria = input("Ingrese el nombre de una categoria")
    return categoria




#----------------------------------------
#validadores para la opcion 4
def validarCodigo(codigo):
    if codigo.strip() != "":
        return True
    else:
        return False

def buscarCodigo(diccionarioherramientas, codigo):
    for herramienta in diccionarioherramientas:
        if herramienta['codigo'] == codigo:
            return True
        else:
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
    if esElectrica == "s":
         return True
    elif esElectrica == "n":
         return False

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
                        categoria, subcategoria, marca, pais, eselectrica, precio, unidades):

    if buscarCodigo(diccionarioHerramientas, codigo) == True or buscarCodigo(diccionarioBodega, codigo) == True:
        return False

    diccionarioHerramientas[codigo] = [
        nombre,
        categoria,
        subcategoria,
        marca,
        pais,
        eselectrica
    ]

    diccionarioBodega[codigo] = [precio, unidades]

    return True
     
#---------------------------------------
#-opcion 4
def opcion4():

    #agregar el codigo
    codigoValido = False
    while codigoValido ==False:
        codigo = input("ingrese el codigo de la herramienta: ").strip().upper()

     #validar que el codigo es valido y que no se repita
  

        if validarCodigo(codigo) == True:

            if buscarCodigo(diccionarioHerramientas, codigo) == False:
                codigoValido = True
            else:
                print("¡El código ya existe! Ingrese otro.")
              
         

    

    #agregar el nombre
    nombreValido =False
    while nombreValido ==False:
        nombre = input("ingrese el nombre de la herramienta")
        if validarNombre(nombre) == True:
            nombreValido = True

    #agregar categoria
    categoriaValida = False
    while categoriaValida ==False:
         categoria = input("ingrese la categoria")
         if validarCategoria(categoria) ==True:
              categoriaValida =True

    subcategoriaValida = False
    while subcategoriaValida ==False:
         subcategoria = input("ingrese la subcateguria")
         if validarSubCategoria(subcategoria) ==True:
              subcategoriaValida =True

    marcaValida = False
    while marcaValida == False:
          marca = input("ingrese la marca")
          if validarMarca(marca) ==True:
               marcaValida =True

    paisValido = False
    while paisValido ==False:
         pais = input("ingrese el pais")
         if validarPaisOrigen(pais) ==True:
              paisValido = True

    eselectricaValida = False
    while eselectricaValida ==False:
         eselectrica = input("es electrica? s/n: ")
         if validarEsElectrica(eselectrica) ==True:
              eselectricaValida =True

    precioValido = False
    while precioValido ==False:
         precio = input("ingrese el precio")
         if validarPrecio(precio) ==True:
              precioValido =True

    unidadesValidas =False
    while unidadesValidas ==False:
         unidades = input("ingrese las unidades restantes")
         if validarUnidades(unidades) ==True:
              unidadesValidas =True





    #agregar herramientas















#-----------------------------------------


















while opcion != 6:
    menu



    opcion = leerOpcion 

    match opcion:
        case 1:

        case 2:

        case 3:

        case 4:

        case 5:

        case 6:
              print("Programa Finalizado")





















