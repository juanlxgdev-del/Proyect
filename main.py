from models import *

# Lista de people importante
clientes = [
    Cliente(11, "Kim Wexler", "kim@law", 10),
    Cliente(12, "Nacho Varga", "nacho@cartel", 8),
    Cliente(13, "Lalo Salamanca", "lalo@cartel", 12),
    Cliente(14, "Chuck McGill", "chuck@law", 5),
    Cliente(15, "Howard Hamlin", "howard@hhm", 9),
    Cliente(16, "Andrea Cantillo", "andrea@abq", 7),
    Cliente(17, "Brock Cantillo", "brock@school", 4),
    Cliente(18, "Jane Margolis", "jane@tattoo", 6),
    Cliente(19, "Ted Beneke", "ted@company", 3),
    Cliente(20, "Gretchen Schwartz", "gretchen@graymatter", 11)
]
empleados = [#Lo mismo pero de people chambeadora
    Empleado(21, "Jesse Pinkman", "jesse@breakingbad", "MESERO"),
    Empleado(22, "Walter White", "heisenberg@breakingbad", "GERENTE"),
    Empleado(23, "Skyler White", "skyler@breakingbad", "BARISTA"),
    Empleado(24, "Hank Schrader", "hank@dea", "MESERO"),
    Empleado(25, "Marie Schrader", "marie@purple", "BARISTA"),
    Empleado(26, "Saul Goodman", "saul@lawyer", "GERENTE"),
    Empleado(27, "Gustavo Fring", "gus@pollos", "GERENTE"),
    Empleado(28, "Mike Ehrmantraut", "mike@security", "MESERO"),
    Empleado(29, "Tuco Salamanca", "tuco@crazy", "MESERO"),
    Empleado(30, "Hector Salamanca", "hector@bell", "BARISTA")
]
bebidas = [
    Bebida(1, "Cafe", 25, "grande", "caliente"),
    Bebida(2, "Capuccino", 30, "mediano", "caliente"),
    Bebida(3, "Latte", 28, "grande", "caliente"),
    Bebida(4, "Espresso", 22, "pequeño", "caliente"),
    Bebida(5, "Chocolate caliente", 26, "mediano", "caliente"),
    Bebida(6, "Latte vainilla", 27, "grande", "caliente"),
    Bebida(7, "Cafe americano", 24, "mediano", "caliente"),
    Bebida(8, "Cafe negro", 20, "pequeño", "caliente"),
    Bebida(9, "Cafe doble", 35, "grande", "caliente"),
    Bebida(10, "Te", 18, "pequeño", "caliente")
]
postres = [
    Postre(1, "Carlota", 30, True, True),
    Postre(2, "Pastel de chocolate", 40, False, False),
    Postre(3, "Pay de limón", 25, False, True),
    Postre(4, "Brownie", 22, False, False),
    Postre(5, "Cupcake", 28, True, False),
    Postre(6, "Cheesecake", 35, False, False),
    Postre(7, "Galleta", 18, False, False),
    Postre(8, "Flan", 26, False, True),
    Postre(9, "Pastel de vainilla", 32, False, False),
    Postre(10, "Gelatina", 20, True, True)
]
inventario = Inventario()
pedidos = []#lo usaremos mas adelante, nos sirve que siempre inicie vacio
cliente_actual = None
empleado_actual = None
# FUNCIONES("Top 5 ya valio vrga")
def login_cliente():#Se empieza definiendo un inicio de sesion para los cientes
    global cliente_actual#Se hace global para procesos mas adelante
    email = input("Email: ")
    for c in clientes:#Se define como c a la lista 
        if c.email == email:
            cliente_actual = c
            print(c.login())#Se hace la verificacion, si es que coincide o no con algun nombre pre definido de la lista 
            return True
    print("Cliente no encontrado")
    return False

def login_empleado():#De la misma manera se hace un copia y pega del login de clientes, pero ahora con los empleados
    global empleado_actual
    email = input("Email: ")
    for e in empleados:
        if e.email == email:#Para ser unicos y detergentes y evitar problemas con python, llamamos a la lista de empleados con e
            empleado_actual = e
            print(e.login())
            return True
    print("Empleado no encontrado")
    return False#Copypaste claro que yes

def menu_cliente():#La parte de puro print, aqui definimos el menu que le aparecerea al cliente, en este caso simplemente definimos nombres con puro print
    global cliente_actual
    while True:
        print("\n= MENU CLIENTE =")
        print("1. Comprar bebida")
        print("2. Comprar postre")
        print("3. Ver historial")
        print("4. Ver puntos")
        print("5. Canjear puntos")
        print("6. Volver")
        
        opcion = input("Opcion: ")
        
        if opcion == "1":#Aqui la parte interesante, despues de definir las opciones, vamos a definir que hacer cada uno, dependiendo de lo que escoja nuestra gente
            print("\n--- BEBIDAS ---")
            for b in bebidas:#De la misma manera se hace un print de la lista, pero esta vez de las bebidas
                print(f"{b.idProducto}. {b.nombre} - ${b.precioBase}")
            
            try:
                bid = int(input("Selecciona bebida: "))
                for b in bebidas:
                    if b.idProducto == bid:
                        if inventario.ingredientes["cafe"] > 0:#Para evitar hacer un programa super exacto, lo unico que se reducira es el cafe
                            pedido = Pedido(len(pedidos) + 1)#Se hace la suma en la parte del pedido, esto nos ayuda para cuando hagamos el menu de empleado
                            pedido.agregarProducto(b)#Damos un llamado de nuestras clases en cada apartado
                            pedido.calcularTotal()
                            inventario.reducirStock("cafe", 1)#este es el motivo por el cual solamente el cafe, es para no hacer mas funciones para cada caso del inventario
                            cliente_actual.realizarPedido(pedido)#Esto nos ayudara
                            pedidos.append(pedido)
                            print(f"Pedido creado. Total: ${pedido.total}")
                        else:
                            print(inventario.notificarFaltante("cafe"))#se usa la noti de faltante, a su vez se indica el unico elemento, en este caso el cafe
                        break#Como se dijo antes, el cafe en el caso de bebidas fue para hacer una base, pero en general se podria hacer con una lista de inventario, pero el cual define un proceso diferente, ya que no se haria un llamado a la lista de models, si no a la lista del mismo main
            except:
                print("Error en la seleccion")#Muy largo el comentario de arriba que nada que ver, una disculpa 

        elif opcion == "2":#Me gustaria decir que era un copipata del inventario de bebidas, y como si lo es pues lo dire xd
            print("\n--- POSTRES ---")
            for p in postres:
                print(p.mostrarInfo())#Un llamado a la lista p de postres que creamos anteriormente, el cual mostrara todo al cliente
            
            try:
                pid = int(input("Selecciona postre: "))
                for p in postres:
                    if p.idProducto == pid:
                        if inventario.ingredientes["harina"] > 0:#Al igual que en el caso del cafe, solo se seleccionara harina por temas de comodidad
                            pedido = Pedido(len(pedidos) + 1)
                            pedido.agregarProducto(p)
                            pedido.calcularTotal()
                            inventario.reducirStock("harina", 1)
                            cliente_actual.realizarPedido(pedido)
                            pedidos.append(pedido)
                            print(f"Pedido creado. Total: ${pedido.total}")
                        else:
                            print(inventario.notificarFaltante("harina"))
                        break#En efecto, un copi pata ouh yeah
            except:
                print("Error en la seleccion")

        elif opcion == "3":#Diferentes llamados, pero todos cumplen lo mismo
            print(cliente_actual.consultarHistorial())

        elif opcion == "4":#Osea no, pero usted me entiende
            print(f"Puntos de fidelidad: {cliente_actual.puntosFidelidad}")

        elif opcion == "5":#Si es que tienen claro, aqui haremos la cuestion de puntos
            try:
                puntos = int(input("Puntos a canjear: "))
                print(cliente_actual.canjearPuntos(puntos))
            except:#Si es que no tiene ni donde caerse, pues le cae un error
                print("Error")

        elif opcion == "6":#Para terminar el programa 
            break

def menu_empleado():#Una version chica del menu del cliente, pero ahora para la gente chambeadora
    global empleado_actual
    while True:#Esto nos sirve para que el programa simpremente no se corte de la nada, y que pueda existir la opcion de bucle 
        print("\n=MENU CHAMBEADOR")
        print("1. Ver inventario")
        print("2. Agregar inventario")
        print("3. Ver pedidos")
        print("4. Volver")
        
        opcion = input("Opcion: ")#Pa que escoja
        
        if opcion == "1":#Se mostrara la clase de inventario 
            print(inventario.mostrarInventario())

        elif opcion == "2":#AHORA LO COMPLICAO
            ingrediente = input("Ingrediente: ")
            try:
                cantidad = int(input("Cantidad: "))#Con todo esto, se checa en el inventario y la persona tendra que decir la cantidad de alimento que quiera agregar
                if ingrediente in inventario.ingredientes:#Nuestra funcion de models
                    print(empleado_actual.actualizarInventario(ingrediente, cantidad))#Con esto simplemente se mostrara lo que agrego
                    inventario.ingredientes[ingrediente] += cantidad#El aumento de cantidad
                else:#Si es que no ingreso bien los datos 
                    print("Ingrediente no existe")
            except:#Y si pone cualquier cosa pues otro error 
                print("Error")

        elif opcion == "3":#Para esto fue la ayuda en la parte anterior del codigo, se verificaran si hay o no pedidos 
            if len(pedidos) == 0:
                print("No hay pedidos")#Si no hay, pues no hay nada 
            else:#Si eso es diferente de 0, osea que sea falso nos dirigira a otra funcion
                for p in pedidos:#Se verificaran los pedidos
                    print(f"Pedido #{p.idPedido} - Total: ${p.total} - Estado: {p.estado}")

        elif opcion == "4":
            break

def menu_principal():#Para terminar lo mas sencillo, el inicio de sesion 
    while True:
        print("\n= CAFETERIA LA DOBLE P =")
        print("1. Cliente")
        print("2. Empleado")
        print("3. Salir")
        
        opcion = input("Selecciona: ")
        
        if opcion == "1":#Si es que se inicia con esto pues nos mandara a lo que hicimos ("El menu y esas cosas chachipitachis")
            if login_cliente():
                menu_cliente()
        elif opcion == "2":#Lo que dije anteriormente po 2
            if login_empleado():
                menu_empleado()
        elif opcion == "3":
            print("Adios")
            break

#Aqui se rompio una taza y yo me voy a dormir, un saludo a la facu de carrera de ingenieria en ciencias de la computacion
menu_principal()