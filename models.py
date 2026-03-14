# Hellow profe, aqui su gallo Luis, mostrandole las maravillas (y las estupideces) que escribo mientras hago estas obras dignas del retrete
# Empecemos con temas importantes, me voy pa recuperacion con Ariza, lo cual por algun extraño motivo, no me sorprende la verdad
# Pasando a temas de codigo, voy a narrar un poco sobre esto mientras escribo cosas bien pasaditas de tapioca
# Se que con esto me gano que me baje el codigo, por no ser "apropiado", una disculpa por ello, una vez pulidas las mejoras respecto a los codigos creeme que el resultado final sera de su agrado
# (Y con eso me refiero a cuando tenga interfaz grafica y sea un momento asi bien Sergio)

class Persona:
    def __init__(self, idPersona, nombre, email):
        self.idPersona = idPersona
        self.nombre = nombre
        self.email = email
        self.activo = False
        # Se define nuestra primera clase, claro que yes (es nuestro pilar para toda la cuestion de clientes y empleados)

    def __str__(self):
        return f"IDPersona: {self.idPersona}, Nombre: {self.nombre}, Email: {self.email}"

    def login(self):
        self.activo = True
        return f"{self.nombre} ha iniciado sesión."
    # Con esto definimos una accion o opcion (llamelo a o b, no importa) para nuestro main

    def actualizarPerfil(self, nombre, email):
        self.nombre = nombre
        self.email = email
        return f"{nombre} ha actualizado su perfil."
        # Lo mismo que lo anterior,(vivaln los copy paste),pero en este caso podemos actualizar nuestros datos si es que lo vemos necesario

class Cliente(Persona):
    # Aqui definimos nuestra clase hijo (hija o hije, no se que sea, pero pues nuestro padre es la clase persona)
    def __init__(self, idPersona, nombre, email, puntosFidelidad):
        super().__init__(idPersona, nombre, email)
        self.puntosFidelidad = puntosFidelidad
        self.historialPedidos = []
        # Empieza vacio para que al momento de iniciarlo se guarden los datos,porque no sabemos que pondra o pedira la gente

    def realizarPedido(self, pedido):
        self.historialPedidos.append(pedido)
        puntos_generados = int(pedido.total)
        self.puntosFidelidad += puntos_generados#La persona se le sumara puntos si es que pide algo (como en el oxxo w)
        return f"{self.nombre} ha realizado un pedido"
    # Con esto logramos que la persona pueda pedir un pedido

    def consultarHistorial(self):
        if len(self.historialPedidos) == 0:
            return f"Historial de pedidos de {self.nombre}: Sin pedidos"
        historial = ""#Si la persona pide su historial y no tiene nada, pues si, como vas a pedir historial si ni compras jaja
        for p in self.historialPedidos:
            historial += f"Pedido #{p.idPedido}: ${p.total} - Estado: {p.estado}\n"
        return historial#En este caso cuando ya llego a pedir algo aca, aunque sea un cafecito 

    def canjearPuntos(self, puntos):
        if self.puntosFidelidad >= puntos:
            self.puntosFidelidad -= puntos
            descuento = puntos * 0.5
            return f"{self.nombre} ha canjeado {puntos} puntos. Descuento: ${descuento}" #Para que pueda cangear sus mil ochomil puntos por un cafecito
        else:
            return f"No tienes suficientes puntos. Tienes: {self.puntosFidelidad}"#Si no a generado los puntos 

class Empleado(Persona):
    # Otra clase hijo, su padre sigue siendo la clase persona, pero en este caso solamente se necesita para el empleado
    # siendo sus unicos extras el rol, ya sea patron, mesero y esas cosas
    def __init__(self, idPersona, nombre, email, rol):
        super().__init__(idPersona, nombre, email)
        self.rol = rol
        self.idEmpleado = f"EMP-{idPersona}"

    def actualizarInventario(self, producto, cantidad):
        return f"El {self.rol} {self.nombre} ha actualizado el inventario: {producto} - {cantidad} unidades."
    # Una de las unicas maneras que se me ocurrio para que apareciera el rol, aunque no tiene mucho sentido

    def cambiarEstadoPedido(self, pedido_id, estado):
        return f"El {self.rol} {self.nombre} ha cambiado el estado del pedido {pedido_id} a {estado}."
    # La misma excusa que el parrafo anterior

class ProductoBase:
    # Se define la clase de productos, esto para que al momento de escribir las partes de lo que se vendera sea mas facil
    def __init__(self, idProducto, nombre, precioBase):
        self.idProducto = idProducto
        self.nombre = nombre
        self.precioBase = precioBase

class Bebida(ProductoBase):
    # Mucho texto solo para las bebidas, quiero una cocota porfa
    def __init__(self, idProducto, nombre, precioBase, tamaño, temperatura):
        super().__init__(idProducto, nombre, precioBase)
        self.tamaño = tamaño
        self.temperatura = temperatura
        self.modificadores = []
        # Con esto se logra que, al momento de pedir algo, mas adelante se cerraran los parametros a solo algunos

    def agregarExtra(self, extra):
        self.modificadores.append(extra)
        return f"Se agregó {extra} a {self.nombre}"
    #Con esto definimos a los modificadores y al extra, uninendolos en uno solo 

    def calcularPrecioFinal(self):
        precio_extras = len(self.modificadores) * 5
        precio_final = self.precioBase + precio_extras
        return precio_final #Para saber cuando se nos cobrara por aumnetarle, se decidio que con 5 pejecoins es suficiente

class Postre(ProductoBase):
    # El mismo caso que las bebidas, pero en este caso sobre los postres, claro que yes un copy pata como de que no 
    def __init__(self, idProducto, nombre, precioBase, esVegano, sinGluten):
        super().__init__(idProducto, nombre, precioBase)
        self.esVegano = esVegano
        self.sinGluten = sinGluten

    def mostrarInfo(self):
        vegano_texto = "Vegano" if self.esVegano else "Con ingredientes animal"
        gluten_texto = "Sin gluten" if self.sinGluten else "Con gluten"
        return f"[{self.idProducto}] {self.nombre} | ${self.precioBase} | {vegano_texto} | {gluten_texto}"
    # De igual manera, en este caso para evitar algun inconveniente, los productos se mostraran con las especificaciones

class Pedido:
    # Gestionamos la transaccion actual de forma ordenada
    def __init__(self, idPedido):
        self.idPedido = idPedido
        self.productos = []
        self.estado = "Pendiente"
        self.total = 0
        # Con esto logramos que el pedido se cree, y como estado base estara pendiente

    def agregarProducto(self, producto):
        self.productos.append(producto)

    def calcularTotal(self):
        #Se inicializa a 0 porque aqui no cobramos comision ni propina ni nadota 
        total = 0
        for producto in self.productos:
            if isinstance(producto, Bebida):
                total += producto.calcularPrecioFinal()
            else:
                total += producto.precioBase
        # Al aplicar un for in, logramos que la cantidad de producto aumente si es necesario
        self.total = total
        return self.total

class Inventario:
    # Control de suministros de la cafeteria
    def __init__(self):
        self.ingredientes = {
            "cafe": 30,
            "harina": 30
        }
        # Lo minimo e indispensable, no se pueden hacer mas combinaciones sin ir a caos

    def reducirStock(self, ingrediente, cantidad):
        if ingrediente in self.ingredientes:
            if self.ingredientes[ingrediente] >= cantidad:
                self.ingredientes[ingrediente] -= cantidad
                return f"Se usaron {cantidad} de {ingrediente}. Quedan {self.ingredientes[ingrediente]}"
            else:
                return self.notificarFaltante(ingrediente)
        else:
            return f"{ingrediente} no existe en el inventario"
        #Maldito codigo triple culiao, la miatd de tiempo que use oara el codgio, fue porque siempre en este apartado no jala 

    def notificarFaltante(self, ingrediente):
        return f"No hay suficiente {ingrediente} en el inventario"
    # Con esto se logra dar el aviso de que no se preparen mas productos

    def mostrarInventario(self):
        inventario_str = "INVENTARIO ACTUAL\n"
        for ingrediente, cantidad in self.ingredientes.items():
            inventario_str += f"{ingrediente}: {cantidad} unidades\n"
        return inventario_str
    #Y con esto definimos la funcion de mostrar inventario, as su vez la finalizacion del programa