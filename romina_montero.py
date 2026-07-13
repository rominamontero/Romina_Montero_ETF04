
peliculas={''
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]}
cartelera={
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3]}


#validaciones

def validar_codigo(codigo):
    codigo=codigo.strip().upper()
    if codigo.stripp() == " ":
        return False
    if codigo in peliculas:
        return False
    
def validar_titulo(titulo):
    titutlo=titulo.strip()
    if titutlo == "":
        return False

def validar_genero(genero):
    genero=genero.strip()
    if genero.strip()== "":
        return False
    
def validar_duracion(duracion):
    duracion=int(duracion)
    if duracion <=0:
        return False
    
def validar_clasificacion(clasificacion):
    clasificacion=clasificacion.strip().upper()
    if clasificacion == "A":
        return True
    elif clasificacion == "B":
        return True
    elif clasificacion == "C":
        return True
    else:
        return False


def validar_idioma(idioma):
    idioma=idioma.strip()
    if idioma.strip()=="":
        return False
    
def validar_3d(tresd):
    tresd=tresd.strip().lower()
    if tresd == "s":
        return True
    elif tresd =="n":
        return False
    
def validar_precio(precio):
    precio=int(precio)
    if precio <0:
        return False
    
def validar_cupos(cupos):
    cupos=int(cupos)
    if cupos <0:
        return False
  


#Funciones¿

def mostrar_menu():
    print("""
========== MENÚ PRINCIPAL ==========
1. Cupos por género
2. Búsqueda de películas por rango de precio
3. Actualizar precio de película
4. Agregar película
5. Eliminar película
6. Salir
=====================================""")
    
def cupos_genero(genero): #Listo funciona bn
    
    cupos=0
    for codigo in peliculas:
        buscar=peliculas[codigo][1]
        if genero in buscar:
            cupos+=cartelera[codigo][1]
    print(f"Hay {cupos} cupos para peliculas de {genero}")


def busqueda_precio(p_min, p_max): #bn
    peliculas_encontradas=[]
    for codigo in cartelera:
        precio=cartelera[codigo][0]
        cupos=cartelera[codigo][1]
        titulo=peliculas[codigo][0]
        if p_min < precio < p_max and cupos > 0:
            peliculas_encontradas.append(f"{titulo}--{codigo}")   
        peliculas_encontradas.sort()
    if len(peliculas_encontradas) == 0:
        print("No hay peliculas ene ste rango de precio")
    else:
        print(peliculas_encontradas)


def actualizar_precio(codigo, nuevo_precio): #bn 
    codigo=codigo.strip().upper()
    nuevo_precio=int(nuevo_precio)
    if codigo in cartelera:
        cartelera[codigo][0]=nuevo_precio
        print(f"el nuevo precio es: {cartelera[codigo][0]}")
        return True
    else:
        return False
        

def pedir_pelicula():
    codigo=input("Ingrese el codigo de la pelicula: ")
    titulo=input("Ingrese el titulo de la pelicula: ")
    genero=input("Ingrese el genero de la pelicula: ")
    duracion=input("Ingrese la duracion de la pelicula: ")
    clasificacion=input("Ingrese la clasificacion de la pelicula: ")
    idioma=input("Ingrese el idioma de la pelicula")
    tresd=input("Ingrese si la pelicula es 3d (s/n): ")
    precio=input("Ingrese el precio de la pelicula: ")
    cupos=input("Ingrese los cupos de la pelicula: ")

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, tresd, precio, cupos):
    if validar_codigo(codigo) == False:
        print("El formato de codigo no es valido")
        return 
    elif codigo in peliculas:
        print("El codigo ya existe")
        return
    elif validar_titulo(titulo) == False:
        print("El titulo no puede estar vacio")
        return 
    elif validar_genero(genero) == False:
        print("El genero no puede estar vacio o tener espacios en blanco")
        return 
    elif validar_duracion(duracion) == False:
        print("La duracion debe ser mayor a 0")
        return 
    elif validar_clasificacion(clasificacion) == False:
        print("La clasificacion debe ser A, B o C")
        return
    elif validar_idioma(idioma) == False:
        print("EL idioma no puede estar vacio o tener espacios en blanco")
        return 
    elif validar_precio() == False:
        print("El precio debe ser mayor que 0")
        return 
    elif validar_cupos(cupos) == False:
        print("El cupo debe ser mayor o igual a 0")
        return 
    else:
        peliculas[codigo]=[titulo,genero,duracion,clasificacion,idioma,tresd]
        cartelera[codigo]=[precio,cupos]
    
def eliminar_pelicula():
    codigo=input("Ingrese el codigo de la pelicula: ").strip().upper()
    if codigo not in peliculas:
        return False
    del peliculas(codigo)
    if codigo in cartelera:
        del cartelera(codigo)


while True:
    mostrar_menu()
    try:
        op=int(input("Seleccione una opcion: "))
        match op:
            case 1:
                genero=input("Ingrese el genero: ").strip().lower()
                cupos_genero(genero)
            case 2:
                try:
                    p_min=int(input("Ingrese el precio minimo: "))
                    p_max=int(input("Ingrese el precio maximo: "))
                    busqueda_precio(p_min, p_max)
                except ValueError:
                    print("Debe ingresar valores numericos")
            case 3:
                codigo=input("Ingrese el codigo de la pelicula: ")
                nuevo_precio=int(input("Ingrese rel nuevo precio: "))
                actualizar_precio(codigo, nuevo_precio)
            case 4:
                codigo=input("Ingrese el codigo de la pelicula: ")
                titulo=input("Ingrese el titulo de la pelicula: ")
                genero=input("Ingrese el genero de la pelicula: ")
                duracion=input("Ingrese la duracion de la pelicula: ")
                clasificacion=input("Ingrese la clasificacion de la pelicula: ")
                idioma=input("Ingrese el idioma de la pelicula")
                tresd=input("Ingrese si la pelicula es 3d (s/n): ")
                precio=input("Ingrese el precio de la pelicula: ")
                cupos=input("Ingrese los cupos de la pelicula: ")
                agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,tresd,precio,cupos)
            case 5:
                eliminar_pelicula()
            case 6:
                print("Saliendo")
                break
            case _:
                print("Opcion no valida")
    except ValueError:
        print("Debe ingresar una opcion numerica")
