
# UrbanGrocers - Pruebas automatizadas 

Repositorio desarrollado durante el séptimo sprint del curso, enfocado en automatizar pruebas para la aplicación
Urban Grocers, validando la funcionalidad de creación de kits de productos y el comportamiento del campo name


## Estructura del proyecto

Arhivos y directorios principales

- .venv: Entorno virtual de Python que contiene las dependencias del proyecto.

- configuration.py: Archivo que gestiona configuraciones clave del proyecto.

- data.py: Archivo encargado de manejar los datos del proyecto.

- create_kit_test.py: Script para ejecutar pruebas relacionadas con un "kit".

- sender_stand_request.py: Archivo que gestiona solicitudes HTTP (para interacción con una API).
## Tecnologias utilizadas

- Pycharm: Entorno de Desarrollo Integrado para trabajar con Python

- Python: Lenguaje de programación principal del proyecto.

- Pytest: Framework de pruebas utilizado para automatizar y gestionar las pruebas.

- Requests: Biblioteca de Python para realizar solicitudes HTTP.
## Instrucciones de instalacion

1. Clonar el repositorio del proyecto:
```bash
git clone <https://github.com/carlosdavid12128-spec/qa-project-Urban-Grocers-app-esp>

```
2. Navegar al directorio del proyecto:
```bash
cd qa-project-Urban-Grocers-app-es

```
3. Crear un entorno virtual y activarlo:
```bash
python -m venv .venv
source .venv\Scripts\activate

```
4. Instalar la biblioteca "requests" de python: 
```bash
pip install requests

```
5. Instalar el framework "Pytest":
```bash
pip install pytest
```
## Como ejecutar el proyecto 

1. Asegúrate de estar en el entorno virtual (.venv).

2. Ejecutar las pruebas con pytest:
```bash
pytest
```
3. En el archivo "create_kit_name_kit_test.py" importar los archivos:
```bash
import sender_stand_request
import data
```
4. Crea una función que cambiará el contenido del cuerpo de solicitud:
```bash
def get_kit_body(name):
current_kit_body = data.kit_body.copy()
current_kit_body["name"] = name
return current_kit_body
```
5. Crea una función para recibir el token:
```bash
def get_new_user_token():
user_body = data.user_body
response = sender_stand_request.post_create_new_user(user_body)
return response.json()["authToken"]
```
6. Crea la lógica de las pruebas positivas (201) con la siguiente función:
```bash
def positive_assert(kit_body):
response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
assert response.status_code == 201
assert response.json()["name"] == kit_body("name")
```
7. Crea la lógica de las pruebas negativas (400) con la siguiente función:
```bash
def negative_assert_code_400(kit_body):
response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
assert response.status_code == 400
```

### Prueba no. 1
```bash
def test_crear_un_kit_con_1_letras():
    new_kit_body = get_kit_body("A")
    positive_assert(new_kit_body)

```
### Prueba no. 2
```bash
def test_crear_un_kit_con_511_letras():
    new_kit_body = get_kit_body("Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcda"
                                "bcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdab"
                                "cdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                                "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdab"
                                "cdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcd"
                                "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                                "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                                "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcda"
                                "bcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabc"
                                "dabcdabcdabcdabC")
    positive_assert(new_kit_body)

```
### Prueba no. 3
```bash
def test_crear_un_kit_con_menos_de_1_letra():
    new_kit_body = get_kit_body("")
    negative_assert_code_400(new_kit_body)

```
### Prueba no. 4
```bash
def test_crear_un_kit_con_mas_de_512_letras():
    new_kit_body = get_kit_body("Abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabc"
                                "dabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                                "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcda"
                                "bcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdab"
                                "cdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcd"
                                "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabc"
                                "dabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabc"
                                "dabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabc"
                                "dabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
                                "abcdabcdabcdabcdabcdabcD")
    negative_assert_code_400(new_kit_body)

```
### Prueba no. 5
```bash
def test_crear_un_kit_con_caracteres_especiales():
    new_kit_body = get_kit_body('""№%@","')
    positive_assert(new_kit_body)

```
### Prueba no. 6
```bash
def test_crear_un_kit_con_espacios():
    new_kit_body = get_kit_body(" A Aaa ")
    positive_assert(new_kit_body)

```
### Prueba no. 7
```bash
def test_crar_un_kit_con_numeros():
    new_kit_body = get_kit_body("123")
    positive_assert(new_kit_body)

```
### Prueba no. 8
```bash
def test_crear_un_kit_cuando_el_parametro_esta_vacio():
    new_kit_body = get_kit_body({})
    negative_assert_code_400(new_kit_body)

```
### Prueba no. 9
```bash
def test_crear_un_tipo_de_parametro_diferente():
    new_kit_body = get_kit_body(123) #Se ingresan datos int en lugar de string
    negative_assert_code_400(new_kit_body)

```


#### Carlos Flores, cohorte 33, Sprint 7
