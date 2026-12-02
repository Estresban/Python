from pathlib import Path


# Mismo nivel
#ruta_ejemplo = "Python/Entornos Sintaxis (Fran)/clase_11226.py"

# SUBIR 1 NIVEL
#ruta_ejemplo = "../Python/Entornos Sintaxis (Fran)/clase_11226.py"

# SUBIR 2 NIVELES
#ruta_ejemplo = "../../Python/Entornos Sintaxis (Fran)/clase_11226.py"


'''with open("fichero_nuevo_w.txt","w", encoding="utf-8") as fichero:
    fichero.write(f"Bienvenidos a mi primer fichero con permiso de escritura\n")
    fichero.seek(0)
    #contenido = fichero.readline()
    #contenido = fichero.readlines()
    contenido = fichero.read()
    print (contenido)
    pass'''
    
'''with open("fichero_nuevo_w.txt","w", encoding="utf-8") as fichero:
    lineas = fichero.readlines()
    for linea in lineas:
        print(linea)'''
        
'''ruta = Path("fichero_nuevo_r.txt")
if ruta.exists():
    with open(ruta, "r", encoding="utf-8") as fichero:
        lineas = fichero.readlines()
        for linea in lineas:
            print(linea)'''
            
'''ruta = Path("Esteban")
#ruta.mkdir(parents=True, exist_ok=True)
ruta.touch("fichero_nuevo_r.txt")'''

from datetime import datetime
import time    
usuario_logueado = False

def login():
    global usuario_logueado
    usuario = input("Usuario: ")
    clave = input("Ingresa tu clave: ")

    # Modo lectura "r", en "w" borra el archivo
    with open("usuario.txt", "r", encoding="utf-8") as fichero_usuarios:
        for linea in fichero_usuarios:
            
            usuario_guardado, clave_guardada = linea.strip().split(",")

            if usuario == usuario_guardado and clave == clave_guardada:
                print("Usuario logueado")
                usuario_logueado = True
                crear_log(usuario)
                return usuario

    if not usuario_logueado:
        print("Usuario no logueado")
        crear_log(f"{usuario} (NO)")

def crear_log(usuario):
    with open("log_app.txt", "a", encoding="utf-8") as fichero:
        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        fichero.write(f"{fecha_hora} - Usuario {usuario} se ha logueado\n")

def registro():
    with open("usuario.txt", "a", encoding="utf-8") as fichero_usuarios:
        usuario = input("Registrate como usuario: ")
        clave = input("Ingresa tu clave: ")
        fichero_usuarios.write(f"{usuario},{clave}\n")
        print("Usuario registrado")
        
        
def menu():
    while True:
        print("\n1. Login")
        print("2. Registro")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            login()
        elif opcion == "2":
            registro()
        elif opcion == "3":
            print("Adios...")
            break
        else:
            print("Opción no válida")

if __name__ == "__main__":
    menu()

    
    
