import sender_stand_request
import data

def get_kit_body(name):
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body

def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body)
    return response.json()["authToken"]

#Esta funcion nos ayuda a comparar que el nombre que le hayamos asigando al kit sea igual al nombre con el que se creo
#Tambien nos ayuda a comparar que el status.code sea 201
def positive_assert(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body,get_new_user_token())
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]
    print(response.status_code)

#Esta funcion nos ayuda a comparar que el status.code sea 400
def negative_assert_code_400(kit_body):
    response = sender_stand_request.post_new_client_kit(kit_body, get_new_user_token())
    assert response.status_code == 400

def test_crear_un_kit_con_1_letras():
    new_kit_body = get_kit_body("A")
    positive_assert(new_kit_body)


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

def test_crear_un_kit_con_menos_de_1_letra():
    new_kit_body = get_kit_body("")
    negative_assert_code_400(new_kit_body)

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

def test_crear_un_kit_con_caracteres_especiales():
    new_kit_body = get_kit_body('""№%@","')
    positive_assert(new_kit_body)

def test_crear_un_kit_con_espacios():
    new_kit_body = get_kit_body(" A Aaa ")
    positive_assert(new_kit_body)

def test_crar_un_kit_con_numeros():
    new_kit_body = get_kit_body("123")
    positive_assert(new_kit_body)

def test_crear_un_kit_cuando_el_parametro_esta_vacio():
    new_kit_body = get_kit_body({})
    negative_assert_code_400(new_kit_body)

def test_crear_un_tipo_de_parametro_diferente():
    new_kit_body = get_kit_body(123) #Se ingresan datos int en lugar de string
    negative_assert_code_400(new_kit_body)




