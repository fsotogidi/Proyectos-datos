# Proyecto final módulo 3: Sistema de Gestión de Contactos. Felipe Soto Gidi

# 1. Creación de clase Contacto
class Contacto:
    def __init__(self, nombre, telefono, correo, direccion):
        if isinstance(nombre, str):
            self.__nombre = nombre
        else:
            self.__nombre = 'Sin nombre'
            print(f'Error: Nombre debe ser un texto')
        if telefono.isdigit():
            self.__telefono = telefono
        else:
            self.__telefono = 'Sin teléfono'
            print('Error: Teléfono solo debe contener números')
        if '@' in correo and '.' in correo:
            self.__correo = correo
        else:
            self.__correo = 'Sin correo'
            print('Error: Formato de correo inválido')
        self.direccion = direccion

    # 1.1 Getter
    def get_nombre(self):
        return self.__nombre

    def get_telefono(self):
        return self.__telefono

    def get_correo(self):
        return self.__correo

    def get_direccion(self):
        return self.direccion

    # 1.2 Setter
    def set_telefono(self, nuevo_telefono):
        if nuevo_telefono.isdigit():
            self.__telefono = nuevo_telefono
        else:
            print('Error: Nuevo teléfono solo debe contener números')

    def set_correo(self, nuevo_correo):
        if '@' in nuevo_correo and '.' in nuevo_correo:
            self.__correo = nuevo_correo
        else:
            print('Error: Nuevo correo tiene un formato inválido')

    def mostrar_datos(self):
        print('-' * 30)
        print(f'--- FICHA DE CONTACTO ---')
        print(f'Nombre: {self.__nombre}')
        print(f'Teléfono: {self.__telefono}')
        print(f'Correo: {self.__correo}')
        print(f'Dirección: {self.direccion}')
        print('-' * 30)

# 2. Creación Agenda de contactos
class Agenda:
    def __init__(self):
        self.__lista_contactos = {}

    #2.1 Crear contactos
    def agregar_contacto(self, nuevo_contacto):
        id_contacto = nuevo_contacto.get_nombre()
        self.__lista_contactos[id_contacto] = nuevo_contacto
        print(f'Contacto {id_contacto} creado con éxito')

    def obtener_contacto(self, nombre):
        return self.__lista_contactos.get(nombre)

    # 2.2 Modificar contactos
    def modificar_contacto(self, nombre_modificar, nuevo_telefono, nuevo_correo, nueva_direccion):
        if nombre_modificar in self.__lista_contactos:
            contacto = self.__lista_contactos[nombre_modificar]
            contacto.set_telefono(nuevo_telefono)
            contacto.set_correo(nuevo_correo)
            contacto.direccion = nueva_direccion
            print(f'Contacto {nombre_modificar} modificado con éxito')
        else:
            print(f'El contacto {nombre_modificar} no existe')

    # 2.3 Eliminar contactos
    def eliminar_contacto(self, nombre_eliminar):
        if nombre_eliminar in self.__lista_contactos:
            del self.__lista_contactos[nombre_eliminar]
            print(f'Contacto {nombre_eliminar} eliminado con éxito')
        else:
            print(f'Error: No se pudo eliminar. Contacto {nombre_eliminar} no existe')

    #2.4 Buscar contactos por nombre y teléfono
    def buscar_contacto(self, nombre_buscar):
        if nombre_buscar in self.__lista_contactos:
            contacto = self.__lista_contactos[nombre_buscar]
            contacto.mostrar_datos()
        else:
            print(f'El contacto {nombre_buscar} no existe en la agenda')

    def buscar_telefono(self, telefono_buscar):
        for contacto in self.__lista_contactos.values():
            if contacto.get_telefono() == telefono_buscar:
                contacto.mostrar_datos()
                return
        print(f'El teléfono {telefono_buscar} no está en la lista')

# 3. Menú funcional
agenda_contactos = Agenda()

opcion = ''
while opcion !='6':
    print('\n--- MENÚ AGENDA ---')
    print('1. Agregar contacto')
    print('2. Modificar contacto')
    print('3. Eliminar contacto')
    print('4. Buscar por nombre')
    print('5. Buscar por teléfono')
    print('6. Salir')

    opcion = input("Elija una opción: ")

    if opcion == '1':
        nombre = input('Nombre: ')
        telefono = input('Teléfono: ')
        correo = input('Correo: ')
        direccion = input('Dirección: ')
        nuevo = Contacto(nombre, telefono, correo, direccion)
        agenda_contactos.agregar_contacto(nuevo)

    elif opcion == '2':
        nombre = input('Ingrese Nombre del contacto que desea modificar: ')
        contacto = agenda_contactos.obtener_contacto(nombre)
        if contacto:
            print(f'\nModificando a: {nombre}')
            print('a. Cambiar Teléfono')
            print('b. Cambiar Correo')
            print('c. Cambiar Dirección')
            sub = input('Elija una opción: ')

            if sub == 'a':
                nuevo_telefono = input('Nuevo teléfono: ')
                contacto.set_telefono(nuevo_telefono)
            elif sub == 'b':
                nuevo_correo = input('Nuevo correo: ')
                contacto.set_correo(nuevo_correo)
            elif sub == 'c':
                contacto.direccion = input('Nueva dirección: ')

            print(f'Contacto {nombre} modificado con éxito.')
        else:
            print(f'Error: El contacto "{nombre}" no existe.')

    elif opcion == '3':
        nombre = input('Ingrese el Nombre del contacto que desea eliminar: ')
        agenda_contactos.eliminar_contacto(nombre)

    elif opcion == '4':
        nombre = input('Ingrese Nombre: ')
        agenda_contactos.buscar_contacto(nombre)

    elif opcion == '5':
        telefono = input('Ingrese teléfono: ')
        agenda_contactos.buscar_telefono(telefono)

    elif opcion == '6':
        print('Saliendo del sistema')

    else:
        print('Opción inválida')


