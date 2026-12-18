import data
import sender_stand_request


# Devuelve un cuerpo de solicitud con el "name" indicado
def get_kit_body(name):
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body


# Prueba positiva: código 201 y el "name" de la respuesta coincide con el de la solicitud
def positive_assert(name):
    kit_body = get_kit_body(name)
    auth_token = sender_stand_request.get_new_user_token()
    kit_response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert kit_response.status_code == 201
    assert kit_response.json()["name"] == kit_body["name"]


# Prueba negativa: código 400
def negative_assert_code_400(kit_body):
    auth_token = sender_stand_request.get_new_user_token()
    kit_response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert kit_response.status_code == 400


# Prueba 1. El número permitido de caracteres (1)
def test_create_kit_1_letter_in_name_get_success_response():
    positive_assert("a")


# Prueba 2. El número permitido de caracteres (511)
def test_create_kit_511_letters_in_name_get_success_response():
    positive_assert(data.name_511)


# Prueba 3. El número de caracteres es menor que la cantidad permitida (0)
def test_create_kit_empty_name_get_error_response():
    negative_assert_code_400(get_kit_body(""))


# Prueba 4. El número de caracteres es mayor que la cantidad permitida (512)
def test_create_kit_512_letters_in_name_get_error_response():
    negative_assert_code_400(get_kit_body(data.name_512))


# Prueba 5. Se permiten caracteres especiales
def test_create_kit_special_symbols_in_name_get_success_response():
    positive_assert("\"№%@\",")


# Prueba 6. Se permiten espacios
def test_create_kit_spaces_in_name_get_success_response():
    positive_assert(" A Aaa ")


# Prueba 7. Se permiten números
def test_create_kit_numbers_in_name_get_success_response():
    positive_assert("123")


# Prueba 8. El parámetro no se pasa en la solicitud
def test_create_kit_no_name_get_error_response():
    kit_body = data.kit_body.copy()
    kit_body.pop("name")
    negative_assert_code_400(kit_body)


# Prueba 9. Se ha pasado un tipo de parámetro diferente (número)
def test_create_kit_number_type_name_get_error_response():
    negative_assert_code_400(get_kit_body(123))
