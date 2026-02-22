# Clase padre
class Persona:
    # Definicion del metodo constructor
    def __init__(self, nombre, apaterno, amaterno, edad):
        # Establecemos los atributos
        self.__nombre = nombre
        self.__apaterno = apaterno
        self.__amaterno = amaterno
        self.__edad = edad

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @property
    def apaterno(self):
        return self.__apaterno

    @apaterno.setter
    def apaterno(self, nuevo_apaterno):
        self.__apaterno = nuevo_apaterno

    @property
    def amaterno(self):
        return self.__amaterno

    @amaterno.setter
    def amaterno(self, nuevo_amaterno):
        self.__amaterno = nuevo_amaterno

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nuevo_edad):
        self.__edad = nuevo_edad


# Clase subordinada
class Estudiante(Persona):
    # Metodo constructor
    def __init__(self, nombre, apaterno, amaterno, edad, num_expediente, semestre, carrera):
        super().__init__(nombre, apaterno, amaterno, edad)
        # Atributos de clase
        self.__num_expediente = num_expediente
        self.__semestre = semestre
        self.__carrera = carrera

    @property
    def num_expediente(self):
        return self.__num_expediente

    @num_expediente.setter
    def num_expediente(self, nuevo_numeroexpediente):
        self.__num_expediente = nuevo_numeroexpediente

    @property
    def semestre(self):
        return self.__semestre

    @semestre.setter
    def semestre(self, nuevo_semestre):
        self.__semestre = nuevo_semestre

    @property
    def carrera(self):
        return self.__carrera

    @carrera.setter
    def carrera(self, nuevo_carrera):
        self.__carrera = nuevo_carrera


class ControlEscolar:
    def __init__(self):
        self.lista_estudiantes = []

    def agregar_estudiante(self, estudiante):
        self.lista_estudiantes.append(estudiante)
        print('\nEstudiante agregado correctamente.')

    def mostrar_estudiantes(self):
        if not self.lista_estudiantes:
            print("\nLa lista está vacía.")
            return
        for estudiante in self.lista_estudiantes:
            print('Estos son los estudiantes registrados:')
            print(
                f'Nombre: {estudiante.nombre} | Apellido Paterno: {estudiante.apaterno} | Apellido Materno {estudiante.amaterno}'
                f' | Edad: {estudiante.edad} | Semestre: {estudiante.semestre}| Numero de expediente: {estudiante.num_expediente}| Carrera: {estudiante.carrera}')

    def actualizar_estudiante(self, expediente_buscar, nuevo_semestre, nueva_carrera):
        for estudiante in self.lista_estudiantes:
            if estudiante.num_expediente == expediente_buscar:
                estudiante.semestre = nuevo_semestre
                estudiante.carrera = nueva_carrera
                print("\nDatos académicos actualizados correctamente.")
                return
        print("\nEstudiante no encontrado.")


# Menu de opciones
def menu_opciones():
    print('\nMenu de opciones:')
    print('1. Agregar estudiante')
    print('2. Mostrar estudiantes registrados')
    print('3. Actualizar datos estudiantes (Semestre y Carrera)')
    print('4. Salir')


# Instanciamos la clase controladora
mi_control = ControlEscolar()

while True:
    menu_opciones()
    try:
        opcion = int(input("\nSeleccione una opción: "))
    except ValueError:
        print("Ingrese un número válido (1-4).")
        continue

    if opcion == 1:
        print("\nIngrese datos del estudiante:")
        nombre = input('Nombre: ')
        apaterno = input('Apellido Paterno: ')
        amaterno = input('Apellido Materno: ')
        edad = int(input('Edad: '))
        numero_expediente = int(input('Numero de expediente: '))
        semestre = int(input('Semestre: '))
        carrera = input('Carrera: ')

        nuevo_estudiante = Estudiante(nombre, apaterno, amaterno, edad, numero_expediente, semestre, carrera)
        mi_control.agregar_estudiante(nuevo_estudiante)

    elif opcion == 2:
        mi_control.mostrar_estudiantes()

    elif opcion == 3:
        if not mi_control.lista_estudiantes:
            print("\nNo hay estudiantes para actualizar.")
        else:
            try:
                expediente_buscar = int(input("\nIngrese el número de expediente a buscar: "))

                print("Ingrese los nuevos datos académicos:")
                n_semestre = int(input('Nuevo Semestre: '))
                n_carrera = input('Nueva Carrera: ')

                mi_control.actualizar_estudiante(expediente_buscar, n_semestre, n_carrera)
            except ValueError:
                print("Datos inválidos.")

    elif opcion == 4:
        print("Saliendo del programa.....")
        break
    else:
        print("\nOpción invalida. Ingrese un número válido (1-4).")