diccionarioHerramientas = []
diccionarioBodega = []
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
    if esElectrica == "n":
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

def agregarHerramientas(codigo,nombre,categoria,subcategoria,marca,pais,eselectrica):
     
def agregarBodega():
     
#---------------------------------------
#-opcion 4
def opcion4 ():

    #agregar el codigo
    codigoValido = False
    while codigoValido ==False:
     codigo = input("ingrese el codigo de la herramienta: ")

     #validar que el codigo es valido y que no se repita
     if validarCodigo(codigo) ==True:
         codigoValido = True

         #
         #
         #
         #
         #
         #
         #

    

    #agregar el nombre
    nombreValido =False
    while nombreValido ==False:
        nombre = input("ingrese el nombre de la herramienta")
        if validarNombre(nombre) == True:
            nombreValido = True

    #agregar categoria






    #agregar herramientas
    agregarHerramientas()









for i in range(len(diccionario_1)):
    if i[nombre] == nombre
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





















