from app.usuarios.validaciones import (
    validar_nombre,
    validar_edad,
    validar_correo,
    ValidacionError,
)

class GestorUsuarios:
    def __init__(self):
        self._usuarios = []


    def registrar_usuario(self, nombre: str, edad, correo: str) -> dict:
        nombre_valido = validar_nombre(nombre)
        edad_valida = validar_edad(edad)
        correo_valido = validar_correo(correo)

        if self.buscar_usuario(nombre_valido) is not None:
            raise ValidacionError(
                f"Ya existe un usuario registrado con el nombre '{nombre_valido}'."
            )

        usuario = {
            "nombre": nombre_valido,
            "edad": edad_valida,
            "correo": correo_valido,
        }
        self._usuarios.append(usuario)
        return usuario
    
    def listar_usuarios(self) -> list:
        return list(self._usuarios)

    def buscar_usuario(self, nombre: str):
        if not nombre:
            return None

        nombre_normalizado = nombre.strip().lower()
        for usuario in self._usuarios:
            if usuario["nombre"].lower() == nombre_normalizado:
                return usuario
        return None
    def total_usuarios(self) -> int:
        return len(self._usuarios)
    

