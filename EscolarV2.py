#Clase padre
class Persona:
    def _init_(self, nombre, edad, apellido_paterno, apellido_materno):
        self.__nombre = nombre
        self.__edad = edad
        self.__apellido_paterno = apellido_paterno
        self.__apellido_materno = apellido_materno

    @property
    def nombre(self):
        return self.__nombre
    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @property
    def edad(self):
        return self.__edad
    @edad.setter
    def edad(self, nueva_edad):
        self.__edad = nueva_edad

    @property
    def apellido_paterno(self):
        return self.__apellido_paterno
    @apellido_paterno.setter
    def apellido_paterno(self, nuevo_apellido):
        self.__apellido_paterno = nuevo_apellido

    @property
    def apellido_materno(self):
        return self.__apellido_materno
    @apellido_materno.setter
    def apellido_materno(self, nuevo_apellido):
        self.__apellido_materno = nuevo_apellido

    def mostrar_datos(self):
        print('Nombre:', self.__nombre)
        print('Edad:', self.__edad)
        print('Apellido Paterno:', self.__apellido_paterno)
        print('Apellido Materno:', self.__apellido_materno)

#Clase subordinada
class Estudiante(Persona):
    def _init_(self, nombre, edad, apellido_paterno, apellido_materno, expediente, carrera, promedio):
        super()._init_(nombre, edad, apellido_paterno, apellido_materno)

        self.__expediente = expediente
        self.__carrera = carrera
        self.__promedio = promedio

    @property
    def expediente(self):
        return self.__expediente
    @expediente.setter
    def expediente(self, nuevo_expediente):
        self.__expediente = nuevo_expediente

    @property
    def carrera(self):
        return self.__carrera
    @carrera.setter
    def carrera(self, nueva_carrera):
        self.__carrera = nueva_carrera

    @property
    def promedio(self):
        return self.__promedio
    @promedio.setter
    def promedio(self, nuevo_promedio):
        self.__promedio = nuevo_promedio

#clase control escolar
class ControlEscolar:
    def mostrar_datos_estudiante(self, lista_estudiante):
        if len(lista_estudiante) == 0:
            print('No hay estudiantes registrados')
            return

        for estudiante in lista_estudiante:
            print('\nDATOS DEL ESTUDIANTE')
            estudiante.mostrar_datos()
            print('Numero de expediente:', estudiante.expediente)
            print('Carrera Profesional:', estudiante.carrera)
            print('Promedio del Estudiante:', estudiante.promedio)

    def cambiar_datos_estudiante(self, lista_estudiante, expediente, nueva_carrera, nuevo_promedio):
        for estudiante in lista_estudiante:
            if estudiante.expediente == expediente:
                estudiante.carrera = nueva_carrera
                estudiante.promedio = nuevo_promedio
                print('\nLos datos del estudiante han sido cambiados')
                return

        print('\nNo se encontró un estudiante con ese expediente')

def menu_opciones():
    print('\n1 - Registrar los datos del estudiante')
    print('2 - Mostrar los datos del estudiante')
    print('3 - Cambiar datos del estudiante')
    print('4 - Salir del Sistema')

lista_estudiante = []

control = ControlEscolar()

while True:
    menu_opciones()
    opcion = input('Ingresa la opcion: ')

    if opcion == '1':
        nombre = input('Ingresa el nombre: ')
        edad = int(input('Ingresa la edad: '))
        apellido_paterno = input('Ingresa Apellido Paterno: ')
        apellido_materno = input('Ingresa Apellido Materno: ')
        expediente = input('Ingresa el numero de expediente: ')
        carrera = input('Ingresa la carrera del estudiante: ')
        promedio = float(input('Ingresa el promedio del estudiante: '))

        nuevo_estudiante = Estudiante(nombre, edad, apellido_paterno, apellido_materno,
                                      expediente, carrera, promedio)

        lista_estudiante.append(nuevo_estudiante)
        print('\nEl estudiante ha sido registrado de manera exitosa!')

    elif opcion == '2':
        control.mostrar_datos_estudiante(lista_estudiante)

    elif opcion == '3':
        if len(lista_estudiante) == 0:
            print('\nNo hay estudiantes registrados')
        else:
            expediente = input('Ingresa el numero de expediente: ')
            nueva_carrera = input('Ingresa la nueva carrera: ')
            nuevo_promedio = float(input('Ingresa el nuevo promedio: '))

            control.cambiar_datos_estudiante(lista_estudiante, expediente,
                                             nueva_carrera, nuevo_promedio)

    elif opcion == '4':
        print('Saliendo del sistema.')
        break

    else:
        print('Opción inválida. Elige 1, 2, 3 o 4')