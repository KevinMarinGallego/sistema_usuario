class ValidacionError(Exception):
    
    """Excepción personalizada para errores de validación de datos."""
    pass

def validar_nombre(nombre: str) -> str:
    if nombre is None or nombre.strip() == "":
        raise ValidacionError("El nombre no puede estar vacío.")

    nombre_limpio = nombre.strip()

    if any(caracter.isdigit() for caracter in nombre_limpio):
        raise ValidacionError("El nombre no puede contener números.")

    if len(nombre_limpio) < 2:
        raise ValidacionError("El nombre debe tener al menos 2 caracteres.")

    return nombre_limpio

def validar_edad(edad) -> int:
    try:
        edad_int = int(edad)
    except (ValueError, TypeError):
        raise ValidacionError("La edad debe ser un número entero.")

    if edad_int < 0 or edad_int > 120:
        raise ValidacionError("La edad debe estar entre 0 y 120 años.")

    return edad_int

def validar_correo(correo: str) -> str:
    if correo is None or correo.strip() == "":
        raise ValidacionError("El correo no puede estar vacío.")

    correo_limpio = correo.strip()

    if " " in correo_limpio:
        raise ValidacionError("El correo no puede contener espacios.")

    if "@" not in correo_limpio or "." not in correo_limpio.split("@")[-1]:
        raise ValidacionError("El correo no tiene un formato válido.")

    return correo_limpio