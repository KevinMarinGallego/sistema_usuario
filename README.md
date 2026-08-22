# Sistema Usuarios

Breve descripción de qué hace el proyecto.

## Estructura del proyecto
sistema_usuario
.vnv\
app\ dentro esta config y usuarios. aparte este el otro __init__.py .env    .env.example    .gitignore  main.py readme.md   requirements.txt

config tiene el __init__.py
y usuarios tiene  __init__.py   gestor.py   validaciones.py

sistema_usuarios/
│── app/
│   │── __init__.py
│   │── usuarios/
│   │   │── __init__.py
│   │   │── gestor.py
│   │   │── validaciones.py
│   │
│   │── config/
│       │── __init__.py
│       │── settings.py
│
│── .env
│── main.py


## Cómo crear el entorno virtual
-primero cree la carpeta donde se desarrollaria el entorno 
-luego cree el entorno con este codigo python3 -m venv venv

-instale el python doten con pip install python-dotenv
-luego genere el primer archivo pip freeze > requirements.txt


## Cómo activar el entorno virtual
-lo active con venv\Scripts\activate.bat

## Cómo instalar las dependencias
-instale el python doten con pip install python-dotenv
-luego genere el primer archivo pip freeze > requirements.txt
(pip install -r requirements.txt)

## Cómo configurar las variables de entorno
(explica que hay un .env.example, y qué variables existen: APP_NAME, APP_VERSION, ADMIN_USER)

## Cómo ejecutar el proyecto
(python main.py)

## Explicación de módulos y paquetes
- ¿Qué hace settings.py?
- ¿Qué hace validaciones.py?
- ¿Qué hace gestor.py?
- ¿Qué hace main.py?

## Funcionalidades
- Registrar usuario
- Listar usuarios
- Buscar usuario
- Validaciones y manejo de errores