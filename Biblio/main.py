from models import *
libros=[
    Libro(1,"Cien años de soledad",1967,True,"Gabriel García Márquez","978-0-06-088328-7","Realismo mágico"),
    Libro(2,"El principito",1943,True,"Antoine de Saint-Exupéry","978-0-15-601219-5","Fábula"),
    Libro(3,"1984",1949,False,"George Orwell","978-0-45-228285-3","Distopía"),
    Libro(4,"Don Quijote",1605,True,"Miguel de Cervantes","978-8-42-064118-4","Novela"),
    Libro(5,"Harry Potter",1997,True,"J.K. Rowling","978-0-43-970818-8","Fantasía"),
    Libro(6,"El código Da Vinci",2003,False,"Dan Brown","978-0-30-747427-9","Thriller"),
    Libro(7,"Orgullo y prejuicio",1813,True,"Jane Austen","978-0-14-143951-8","Romance"),
    Libro(8,"El alquimista",1988,True,"Paulo Coelho","978-0-06-231500-7","Ficción"),
    Libro(9,"Sapiens",2011,False,"Yuval Noah Harari","978-0-06-231609-7","Historia"),
    Libro(10,"La sombra del viento",2001,True,"Carlos Ruiz Zafón","978-8-40-832768-0","Misterio"),
]
revistas=[
    Revista(11,"National Geographic",2024,True,1,"Mensual"),
    Revista(12,"Scientific American",2023,True,5,"Mensual"),
    Revista(13,"Time",2024,False,12,"Semanal"),
    Revista(14,"Forbes",2023,True,3,"Mensual"),
    Revista(15,"Muy Interesante",2024,True,7,"Mensual"),
    Revista(16,"Nature",2023,False,2,"Semanal"),
    Revista(17,"Proceso",2024,True,45,"Semanal"),
    Revista(18,"Nexos",2023,True,8,"Mensual"),
    Revista(19,"Reader's Digest",2024,False,11,"Mensual"),
    Revista(20,"Expansión",2024,True,6,"Quincenal"),
]
materiales_digitales=[
    MaterialDigital(21,"Introducción a Python",2022,True,"PDF","https://lib.mx/python.pdf",15.4),
    MaterialDigital(22,"Diseño UX Moderno",2023,True,"EPUB","https://lib.mx/ux.epub",8.2),
    MaterialDigital(23,"Álgebra Lineal",2021,False,"PDF","https://lib.mx/algebra.pdf",22.1),
    MaterialDigital(24,"Historia de México",2020,True,"PDF","https://lib.mx/historia.pdf",18.7),
    MaterialDigital(25,"Física Cuántica",2023,True,"EPUB","https://lib.mx/fisica.epub",11.3),
    MaterialDigital(26,"Machine Learning",2024,False,"PDF","https://lib.mx/ml.pdf",30.5),
    MaterialDigital(27,"Economía Global",2022,True,"MP4","https://lib.mx/economia.mp4",500.0),
    MaterialDigital(28,"Arte Contemporáneo",2021,True,"PDF","https://lib.mx/arte.pdf",9.8),
    MaterialDigital(29,"Derecho Constitucional",2023,False,"EPUB","https://lib.mx/derecho.epub",14.6),
    MaterialDigital(30,"Biología Celular",2024,True,"PDF","https://lib.mx/biologia.pdf",25.3),
]
usuarios=[
    Usuario(1,"Ana Torres","ana@mail.com",5),
    Usuario(2,"Luis Pérez","luis@mail.com",3),
    Usuario(3,"María López","maria@mail.com",5),
    Usuario(4,"Carlos Ruiz","carlos@mail.com",2),
    Usuario(5,"Sofía Gómez","sofia@mail.com",5),
    Usuario(6,"Jorge Díaz","jorge@mail.com",3),
    Usuario(7,"Valeria Mora","valeria@mail.com",4),
    Usuario(8,"Diego Sánchez","diego@mail.com",5),
    Usuario(9,"Fernanda Cruz","fernanda@mail.com",2),
    Usuario(10,"Roberto Lara","roberto@mail.com",3),
]
bibliotecarios=[
    Bibliotecario(11,"Elena Vargas","elena@biblioteca.mx"),
    Bibliotecario(12,"Marco Reyes","marco@biblioteca.mx"),
    Bibliotecario(13,"Patricia Núñez","patricia@biblioteca.mx"),
    Bibliotecario(14,"Héctor Flores","hector@biblioteca.mx"),
    Bibliotecario(15,"Lucía Mendoza","lucia@biblioteca.mx"),
    Bibliotecario(16,"Andrés Castro","andres@biblioteca.mx"),
    Bibliotecario(17,"Carmen Ortiz","carmen@biblioteca.mx"),
    Bibliotecario(18,"Felipe Ramos","felipe@biblioteca.mx"),
    Bibliotecario(19,"Isabel Vega","isabel@biblioteca.mx"),
    Bibliotecario(20,"Tomás Herrera","tomas@biblioteca.mx"),
]
sucursales=[
    Sucursal(1,"Sucursal Centro"),
    Sucursal(2,"Sucursal Norte"),
    Sucursal(3,"Sucursal Sur"),
    Sucursal(4,"Sucursal Oriente"),
    Sucursal(5,"Sucursal Poniente"),
    Sucursal(6,"Sucursal Universidad"),
    Sucursal(7,"Sucursal Tecnológico"),
    Sucursal(8,"Sucursal Reforma"),
    Sucursal(9,"Sucursal Pedregal"),
    Sucursal(10,"Sucursal Satélite"),
]
for i,libro in enumerate(libros):
    sucursales[i%10].catalogoLocal.append(libro)
for i,revista in enumerate(revistas):
    sucursales[i%10].catalogoLocal.append(revista)
prestamos=[
    Prestamo(1,"2026-03-01","2026-03-15",usuarios[0],libros[0]),
    Prestamo(2,"2026-03-02","2026-03-16",usuarios[1],libros[1]),
    Prestamo(3,"2026-03-03","2026-03-17",usuarios[2],revistas[0]),
    Prestamo(4,"2026-03-04","2026-03-18",usuarios[3],libros[2]),
    Prestamo(5,"2026-03-05","2026-03-19",usuarios[4],materiales_digitales[0]),
    Prestamo(6,"2026-03-06","2026-03-20",usuarios[5],libros[3]),
    Prestamo(7,"2026-03-07","2026-03-21",usuarios[6],revistas[1]),
    Prestamo(8,"2026-03-08","2026-03-22",usuarios[7],libros[4]),
    Prestamo(9,"2026-03-09","2026-03-23",usuarios[8],materiales_digitales[1]),
    Prestamo(10,"2026-03-10","2026-03-24",usuarios[9],libros[5]),
]
penalizaciones=[
    Penalizacion(prestamos[0],50.0,"Devolución tardía"),
    Penalizacion(prestamos[1],30.0,"Devolución tardía"),
    Penalizacion(prestamos[2],100.0,"Material dañado"),
    Penalizacion(prestamos[3],20.0,"Devolución tardía"),
    Penalizacion(prestamos[4],75.0,"Material perdido"),
    Penalizacion(prestamos[5],15.0,"Devolución tardía"),
    Penalizacion(prestamos[6],40.0,"Material dañado"),
    Penalizacion(prestamos[7],10.0,"Devolución tardía"),
    Penalizacion(prestamos[8],60.0,"Material perdido"),
    Penalizacion(prestamos[9],25.0,"Devolución tardía"),
]
catalogo=Catalogo(sucursales)
def menu():
    # menu principal, se repite hasta que el usuario decida salir
    while True:
        print("BIBLIOTECA DIGITAL")
        print("1. Ver materiales")
        print("2. Ver usuarios")
        print("3. Ver sucursales")
        print("4. Buscar por autor")
        print("5. Buscar en todas las sedes")
        print("6. Registrar prestamo")
        print("7. Ver prestamos")
        print("8. Ver penalizaciones")
        print("9. Bloquear usuario")
        print("0. Salir")

        opcion = input("Selecciona una opcion: ") 

        if opcion == "1":
            # muestra todos los materiales disponibles
            print("Libros:")
            for l in libros:
                print(f"  [{l.idMaterial}] {l.titulo} - {l.autor} | {'Disponible' if l.disponible else 'No disponible'}")
            print("Revistas:")
            for r in revistas:
                print(f"  [{r.idMaterial}] {r.titulo} Ed.{r.edicion} | {'Disponible' if r.disponible else 'No disponible'}")
            print("Materiales Digitales:")
            for m in materiales_digitales:
                print(f"  [{m.idMaterial}] {m.titulo} ({m.tipoArchivo}) | {'Disponible' if m.disponible else 'No disponible'}")

        elif opcion == "2":
            # muestra todos los usuarios con su estado
            print("Usuarios:")
            for u in usuarios:
                print(f"  [{u.idPersona}] {u.nombre} | {u.email} | Limite: {u.limitePrestamos} | {'Bloqueado' if u.bloqueado else 'Activo'}")

        elif opcion == "3":
            # muestra sucursales y cuantos materiales tienen
            print("Sucursales:")
            for s in sucursales:
                print(f"  [{s.idSucursal}] {s.nombre} | Materiales: {len(s.catalogoLocal)}")

        elif opcion == "4":
            # busca libros por autor en todo el catalogo
            autor = input("Ingresa el nombre del autor: ")
            resultados = catalogo.buscarPorAutor(autor)
            if resultados:
                for r in resultados:
                    print(f"  {r.titulo} | {'Disponible' if r.disponible else 'No disponible'}")
            else:
                print("No se encontraron libros de ese autor.")

        elif opcion == "5":
            # busca materiales por titulo en todas las sucursales
            titulo = input("Ingresa el titulo a buscar: ")
            resultados = catalogo.buscarEnTodasSucursales(titulo)
            if resultados:
                for sede, material in resultados:
                    print(f"  {material.titulo} -> {sede}")
            else:
                print("No se encontro el material en ninguna sucursal.")

        elif opcion == "6":
            # registro de un nuevo prestamo con validaciones
            try:
                id_usuario = int(input("ID del usuario: "))
                id_material = int(input("ID del material (1-30): "))
                usuario_sel = next((u for u in usuarios if u.idPersona == id_usuario), None)
                todos_materiales = libros + revistas + materiales_digitales  # junta todo en una sola lista
                material_sel = next((m for m in todos_materiales if m.idMaterial == id_material), None)

                if not usuario_sel:
                    print("Usuario no encontrado.")
                elif usuario_sel.bloqueado:
                    print("Usuario bloqueado, no puede realizar prestamos.")
                elif not material_sel:
                    print("Material no encontrado.")
                elif not material_sel.disponible:
                    print("Material no disponible.")
                elif len(usuario_sel.listaActiva) >= usuario_sel.limitePrestamos:
                    print("El usuario alcanzo su limite de prestamos.")
                else:
                    # si todo esta bien, se crea el prestamo
                    fecha_inicio = input("Fecha de inicio (YYYY-MM-DD): ")
                    fecha_devolucion = input("Fecha de devolucion (YYYY-MM-DD): ")
                    nuevo_id = len(prestamos) + 1
                    nuevo_prestamo = Prestamo(nuevo_id, fecha_inicio, fecha_devolucion, usuario_sel, material_sel)
                    prestamos.append(nuevo_prestamo)
                    usuario_sel.listaActiva.append(nuevo_prestamo)
                    material_sel.disponible = False  # se marca como no disponible
                    print(f"Prestamo #{nuevo_id} registrado para {usuario_sel.nombre}.")
            except ValueError:
                # error si el usuario mete algo que no es numero
                print("Entrada invalida, ingresa numeros donde se pide.")

        elif opcion == "7":
            # muestra todos los prestamos registrados
            print("Prestamos:")
            for p in prestamos:
                print(f"  [#{p.idPrestamo}] {p.usuario.nombre} -> {p.material.titulo} | {p.fechaInicio} al {p.fechaDevolucion}")

        elif opcion == "8":
            # muestra todas las penalizaciones
            print("Penalizaciones:")
            for p in penalizaciones:
                print(f"  {p.prestamo.usuario.nombre} | ${p.monto:.2f} | {p.motivo} | {'Pagada' if p.pagada else 'Pendiente'}")

        elif opcion == "9":
            # bloquea manualmente a un usuario
            try:
                id_usuario = int(input("ID del usuario a bloquear: "))
                usuario_sel = next((u for u in usuarios if u.idPersona == id_usuario), None)
                if not usuario_sel:
                    print("Usuario no encontrado.")
                elif usuario_sel.bloqueado:
                    print("El usuario ya esta bloqueado.")
                else:
                    usuario_sel.bloqueado = True
                    print(f"Usuario {usuario_sel.nombre} bloqueado.")
            except ValueError:
                print("Ingresa un ID valido.")

        elif opcion == "0":
            print("Hasta luego.")
            break
        else:
            print("Opcion no valida, intenta de nuevo.")
menu()  # se ejecuta el menu