ingredientes_disponibles = ["Tomate","Cebolla","Ajo", "Zanahoria","Papa","Pollo","Sal","Pimienta","Aceite","Arroz"]

procesos_disponibles = ["Cortar","Picar","Mezclar", "Cocinar", "Sofreir","Condimentar","Servir"]
ingredientes = []
mi_nueva_receta = []
procesos = []
orden = []
cont = 1


# Listas de procesos

Cortar = ["Cebolla","Tomate","Ajo","Zanahoria","Papa","Pollo"]
Picar = ["Cebolla","Tomate","Ajo","Zanahoria","Papa","Pollo"]
Mezclar = ["Sal","Pimienta","Aceite"]
Cocinar = ["Pollo", "Papa", "Arroz","Tomate"]
Sofreir = ["Cebolla", "Tomate", "Aceite"]
Condimentar = ["Arroz", "Pollo"]


# Lista de los procesos a hacer

cortar = []
picar = []
mezclar = []
cocinar = []
sofreir = []
condimentar = []

orden = []


while True:
    cont = 1
    for ingrediente in ingredientes_disponibles:
    
        print(f"{cont}.{ingrediente}")
        cont+=1
    ingredientes = (input("Ingresa el alimento que deseas utilizar:\n-"))
    
    if ingredientes in ingredientes_disponibles:
        mi_nueva_receta.append(ingredientes)
        ingredientes_disponibles.remove(ingredientes)
    elif ingredientes == "FIN":
    
        break
    else:
        print("Ingrediente no valido")
    print("Si deseas terminar escribe 'FIN'")
    print("Llevas los siguientes productos: ")
    for ing in mi_nueva_receta:
        print(ing, end=", ")
    print()

while True:
    cont = 1
    for proceso in procesos_disponibles:
    
        print(f"{cont}.{proceso}")
        cont+=1
    proce = input("Ingrese el proceso que desea utilizar:\n")

    if proce == "Cortar":
        print("Estos son los ingredientes que puedes cortar")
        for ingred in Cortar:
            if ingred in mi_nueva_receta:
                print(f"{ingred}")
        acortar = input("Que ingrediente desea Cortar:\n-")
        if acortar in mi_nueva_receta:
            print(F"Se esta cortando {acortar}")
            cortar.append(acortar)
            mi_nueva_receta.remove(acortar)

    elif proce == "Picar":
        print("Estos son los ingredientes que puedes Picar")
        for ingred in Picar:
            if ingred in mi_nueva_receta:
                print(f"{ingred}")
        apicar = input("Que ingrediente desea Picar:\n-")
        if apicar in mi_nueva_receta:
            print(F"Se esta Picando {apicar}")
            picar.append(apicar)
            mi_nueva_receta.remove(apicar)


    elif proce == "Mezclar":
        print("Estos son los ingredientes que puedes Mezclar")
        for ingred in Mezclar:
            if ingred in mi_nueva_receta:
                print(f"{ingred}")
        amezclar = input("Que ingrediente desea Mezclar:\n-")
        if amezclar in mi_nueva_receta:
            print(F"Se esta Mezclando {amezclar}")
            mezclar.append(amezclar)
            mi_nueva_receta.remove(amezclar)

    elif proce == "Cocinar":
            print("Estos son los ingredientes que puedes Cocinar")
            for ingred in Cocinar:
                if ingred in mi_nueva_receta:
                    print(f"{ingred}")
            acocinar = input("Que ingrediente desea cocinar:\n-")
            if acocinar in mi_nueva_receta:
                print(F"Se esta cocinando {acocinar}")
                cocinar.append(acocinar)
                mi_nueva_receta.remove(acocinar)


    elif proce == "Sofreir":
            print("Estos son los ingredientes que puedes Sofreir")
            for ingred in Sofreir:
                if ingred in mi_nueva_receta:
                    print(f"{ingred}")
            asofreir = input("Que ingrediente desea Sofreir:\n-")
            if asofreir in mi_nueva_receta:
                print(F"Se esta sofriendo {asofreir}")
                sofreir.append(asofreir)
                mi_nueva_receta.remove(asofreir)


    elif proce == "Condimentar":
            print("Estos son los ingredientes que puedes Condimentar")
            for ingred in Condimentar:
                if ingred in mi_nueva_receta:
                    print(f"{ingred}")
            acondimentar = input("Que ingrediente desea Condimentar:\n-")
            if acondimentar in mi_nueva_receta:
                print(F"Se esta condimentando {acondimentar}")
                condimentar.append(acondimentar)
                mi_nueva_receta.remove(acondimentar)

    elif proce == "Servir":

        break
       


    else:
        print("Acción no permitida")
contado = 0
conta = 1
if len(cortar) > 0 :
    print(f"{conta}. Cortar ",end="")
    conta +=1
    for objetos in cortar:

        print (f"{contado} == {len(cortar)-1}")
        if contado == len(cortar)-1:
            print(objetos, end=" ")
        else:
            print(objetos, end=" y ")
        contado += 1
    print("")

if len(picar) > 0 :
    print(f"{conta}. Picar ",end=" ")
    conta +=1
    for objetos in picar:
        print(objetos, end=" y ")
    print("")


if len(mezclar) > 0 :
    print(f"{conta}. Mezclar ",end=" ")
    conta +=1
    for objetos in mezclar:
        print(objetos, end=" y ")
    print("")



if len(cocinar) > 0 :
    print(f"{conta}. Cocinar ",end=" ")
    conta +=1
    for objetos in Cocinar:
            print(objetos, end=" y ")
    print("")



if len(sofreir) > 0 :
    print(f"{conta}. Sofreir ",end=" ")
    conta +=1
    for objetos in sofreir:
        print(objetos, end=" y ")
    print("")



if len(condimentar) > 0 :
    print(f"{conta}. Condimentar ",end=" ")
    conta +=1
    for objetos in condimentar:
        print(objetos, end=" y ")      
    print("")










