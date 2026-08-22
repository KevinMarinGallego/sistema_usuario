from app.config.settings import mostrar_info_app, ADMIN_USER
from app.usuarios.gestor import GestorUsuarios
from app.usuarios.validaciones import ValidacionError

def mostrar_menu():
    print("\n===== " + mostrar_info_app() + " =====")
    print("1. Registrar usuario")
    print("2. Listar usuarios")
    print("3. Buscar usuario")
    print("4. Salir")

def registrar_usuario(gestor: GestorUsuarios):
    print("\n--- Registrar nuevo usuario ---")
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    correo = input("Correo electrónico: ")

    try:
        usuario = gestor.registrar_usuario(nombre, edad, correo)
        print(f"✅ Usuario '{usuario['nombre']}' registrado con éxito.")
    except ValidacionError as error:
        print(f"❌ Error de validación: {error}")

def listar_usuarios(gestor: GestorUsuarios):
    print("\n--- Lista de usuarios ---")
    usuarios = gestor.listar_usuarios()

    if not usuarios:
        print("No hay usuarios registrados todavía.")
        return

    for i, usuario in enumerate(usuarios, start=1):
        print(f"{i}. {usuario['nombre']} | Edad: {usuario['edad']} | Correo: {usuario['correo']}")

    print(f"\nTotal de usuarios: {gestor.total_usuarios()}")

def buscar_usuario(gestor: GestorUsuarios):
    print("\n--- Buscar usuario ---")
    nombre = input("Nombre a buscar: ")
    usuario = gestor.buscar_usuario(nombre)

    if usuario:
        print(f"✅ Encontrado: {usuario['nombre']} | Edad: {usuario['edad']} | Correo: {usuario['correo']}")
    else:
        print("❌ No se encontró ningún usuario con ese nombre.")

def main():
    gestor = GestorUsuarios()

    print(f"Bienvenido/a. Sesión iniciada como administrador: {ADMIN_USER}")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-4): ").strip()

        if opcion == "1":
            registrar_usuario(gestor)
        elif opcion == "2":
            listar_usuarios(gestor)
        elif opcion == "3":
            buscar_usuario(gestor)
        elif opcion == "4":
            print("👋 Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("⚠️ Opción inválida. Intenta de nuevo.")
if __name__ == "__main__":
    main()