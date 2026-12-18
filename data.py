headers = {
    "Content-Type": "application/json"
}

user_body = {
    "firstName": "Andrea",
    "phone": "+11234567890",
    "address": "123 Elm Street, Hilltop"
}

kit_body = {
    "name": "Mi conjunto"
}

# Valores de prueba para las pruebas 2 y 4
name_511 = "Abcd" * 127 + "Abc"   # 511 caracteres
name_512 = "Abcd" * 128           # 512 caracteres
