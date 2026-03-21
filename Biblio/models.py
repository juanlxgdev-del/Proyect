class Material:
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible):
        # constructor base, aquí se inicializa lo general de cualquier material
        self.idMaterial = idMaterial
        self.titulo = titulo
        self.añoPublicacion = añoPublicacion
        self.disponible = disponible 

class Libro(Material):
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible,autor, isbn, genero):
        # hereda de Material y le agrega datos propios de libro
        super().__init__(idMaterial, titulo, añoPublicacion, disponible)
        self.autor = autor
        self.isbn = isbn
        self.genero = genero

class Revista(Material):                        
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible,edicion, periodicidad):
        # igual que libro pero para revistas
        super().__init__(idMaterial, titulo, añoPublicacion, disponible)
        self.edicion = edicion
        self.periodicidad = periodicidad

class MaterialDigital(Material):                
    def __init__(self, idMaterial, titulo, añoPublicacion, disponible,tipoArchivo, urlDescarga, tamañoMB):
        # material digital con datos extra como tipo de archivo y link
        super().__init__(idMaterial, titulo, añoPublicacion, disponible)
        self.tipoArchivo = tipoArchivo
        self.urlDescarga = urlDescarga
        self.tamañoMB = tamañoMB

class Persona:
    def __init__(self, idPersona, nombre, email):
        # base para cualquier persona del sistema
        self.idPersona = idPersona
        self.nombre = nombre
        self.email = email

class Usuario(Persona):
    def __init__(self, idPersona, nombre, email, limitePrestamos):
        # usuario con control de préstamos y estado (bloqueado o no)
        super().__init__(idPersona, nombre, email)
        self.limitePrestamos = limitePrestamos   
        self.listaActiva = []                    
        self.bloqueado = False

class Bibliotecario(Persona):                  
    def __init__(self, idPersona, nombre, email):
        # bibliotecario (usa lo mismo que persona)
        super().__init__(idPersona, nombre, email)

    def gestionarPrestamo(self, prestamo):
        # simula la gestión de un préstamo
        print(f"Gestionando préstamo {prestamo.idPrestamo}")

    def transferirMaterial(self, material, sucursalDestino):
        # mueve material de una sucursal a otra
        sucursalDestino.catalogoLocal.append(material)
        print(f"Material '{material.titulo}' transferido a {sucursalDestino.nombre}")

class Sucursal:                                 
    def __init__(self, idSucursal, nombre):
        # representa una sucursal con su catálogo propio
        self.idSucursal = idSucursal
        self.nombre = nombre
        self.catalogoLocal = []                 

class Prestamo:                                
    def __init__(self, idPrestamo, fechaInicio, fechaDevolucion,usuario: Usuario, material: Material):
        # relación entre usuario y material en un periodo de tiempo
        self.idPrestamo = idPrestamo
        self.fechaInicio = fechaInicio
        self.fechaDevolucion = fechaDevolucion
        self.usuario = usuario
        self.material = material

class Penalizacion:                              
    def __init__(self, prestamo: Prestamo, monto, motivo):
        # penalización asociada a un préstamo
        self.prestamo = prestamo               
        self.monto = monto
        self.motivo = motivo
        self.pagada = False

    def calcularMulta(self, diasRetraso, tarifaDiaria=5.0):
        # calcula multa en base a días de retraso
        self.monto = diasRetraso * tarifaDiaria
        return self.monto

    def bloquearUsuario(self):
        # bloquea al usuario si incumple
        self.prestamo.usuario.bloqueado = True
        print(f"Usuario {self.prestamo.usuario.nombre} bloqueado.")

class Catalogo:                                   
    def __init__(self, sucursales: list):
        # recibe todas las sucursales para búsquedas globales
        self.sucursales = sucursales              

    def buscarPorAutor(self, autor: str):
        # busca libros por autor en todas las sucursales
        resultados = []
        for sucursal in self.sucursales:
            for material in sucursal.catalogoLocal:
                if isinstance(material, Libro) and material.autor.lower() == autor.lower():
                    resultados.append(material)
        return resultados

    def buscarEnTodasSucursales(self, titulo: str):
        # busca por coincidencia de título en todas las sucursales
        resultados = []
        for sucursal in self.sucursales:
            for material in sucursal.catalogoLocal:
                if titulo.lower() in material.titulo.lower():
                    resultados.append((sucursal.nombre, material))
        return resultados