import os
import random

class player:
    def __init__(self, nombre, ataque):
        self.nombre     = nombre
        self.ataque     = ataque
        self.inventario = []

class enemy:
    def __init__(self, nombre, ataque):
        self.nombre = nombre
        self.ataque = ataque
        self.vida = 100

def creador_enemigos():
    nombres = ["sorbes","tolios","garatus","ermios","curios"]
    nombre = random.choice(nombres)
    ataque = random.randint(1,10)
    enemigo = enemy(nombre,ataque)
    return enemigo

def limitador_ataque():
    while True:
        try:
            ataque = int(input("puntos de ataque (max 10): "))
            if ataque <= 10:
                return ataque
            else:
                print("muy alto")
        except ValueError:
            print("el sistema solo admite numeros :c")

def limpiador_consola():
    os.system("cls" if os.name == "nt" else "clear")

def menu():
    print("---menu---")
    print("1.-stats")
    print("2.-cambiar de arma")
    print("3.-buscar enemigo")

    print("\n911.-datos del sistema")

def historia(jugador):
    inventario = jugador.inventario
    print("--bienvenido...")
    print("-para para, que? que dices? no entiendo... como que bienvenido? bienvenido a donde?")
    print("--bienvenido al mundo de las almas perdidas\nhas muerto... lo siento")
    print("-como que mori? no puede ser... ahora que hare?")
    nombre = input("--podrias empezar por contarme tu nombre: ")
    jugador.nombre = nombre
    print(f"--me gusta ese nombre {jugador.nombre}, suena fresco")
    print(f"--mira {jugador.nombre} igual y podemos hacer algo?")
    print("-claro, que haremos?")
    print("--necesito un favor, fijate soy orcurus... portero de este mundo... tuve un problema... aveces se me escapan algunas almas")
    querer = input("--quieres ayudarme a buscarlas y traerlas aca? si o no? ")
    if querer == "si":
        print("bien manos a la obra")
        print("te dare una espada especial... podras herirlos y mandarlos aqui")
        inventario.append("espada especial")
        print("ve y trelos de vuelta")
        while True:
            menu()
            try:
                opcion = int(input("que quieres hacer? "))
            except ValueError:
                print("el sistema solo admite numeros")
                continue

            if opcion == 0:
                print("saliendo...")
                break
            elif opcion == 10:
                limpiador_consola()
            elif opcion == 1:
                print(f"tu nombre es: {jugador.nombre}")
                print(f"tu nivel de ataque es: {jugador.ataque}")
                print(f"tienes en el inventario: {jugador.inventario}")
            elif opcion == 3:
                enemigo = creador_enemigos()
                print(f"encontraste a {enemigo.nombre}")
                while True:
                    decision_pelear = input("quieres pelear?")
                    if decision_pelear == "si":
                        enemigo.vida -= jugador.ataque
                        print(f"has atacado a {enemigo.nombre} el enemigo pierde{enemigo.vida}")
                        if enemigo.vida == 0:
                            print("mataste al enemigo")
                            break
                    
                    
            elif opcion == 911:
                print("para limpiar la consola marque 10, para salir del todo marque 0")
        

    else:
        print("bueno... nada que hacer, que te vaya bien en este mundo")


pj1 = player("",limitador_ataque())

historia(pj1)