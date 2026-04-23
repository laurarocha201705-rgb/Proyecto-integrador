# ---------------------------------------------
# AUTORA: Laura Rocha
# FECHA: 2025-10-23
# ARCHIVO: validaciones_login.py
# ---------------------------------------------
import re

# ============================================================
# 🔹 VALIDACIÓN DEL LOGIN
# ============================================================
def f_ValidarLogin(email: str, contrasena: str):
    """Valida los campos del formulario de inicio de sesión."""

    if not email or not contrasena:
        return False, "Por favor, completa todos los campos."

    # Validar formato del correo
    patron_email = r'^[\w\.-]+@[\w\.-]+\.(com|co)$'
    if not re.match(patron_email, email.strip(), re.IGNORECASE):
        return False, "El correo debe tener un formato válido (ejemplo@dominio.com o .co)."

    # Validar longitud mínima y complejidad de contraseña
    if len(contrasena) < 6:
        return False, "La contraseña debe tener al menos 6 caracteres."

    tiene_letra = bool(re.search(r'[A-Za-zÁÉÍÓÚáéíóúñÑ]', contrasena))
    tiene_numero = bool(re.search(r'\d', contrasena))

    if not (tiene_letra and tiene_numero ):
        return False, "La contraseña debe incluir letras, números y al menos un símbolo."

    return True, ""


# ============================================================
# 🔹 VALIDACIÓN DEL REGISTRO
# ============================================================
def f_ValidarRegistro(datos: dict):
    """
    Valida los campos del formulario de registro.
    Recibe un diccionario con todos los valores del formulario.
    Retorna (True, "") si todo está correcto o (False, "mensaje de error") si algo falla.
    """

    # --- VALIDAR NOMBRES Y APELLIDOS ---
    patron_letras = r'^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$'
    campos_texto = {
        "Primer nombre": datos.get("vNombres01"),
        "Primer apellido": datos.get("vApellidos01")
    }

    for campo, valor in campos_texto.items():
        if not valor or not re.match(patron_letras, valor.strip()):
            return False, f"{campo} solo debe contener letras."

    # --- VALIDAR EMAIL ---
    email = datos.get("vEmailNuevo", "").strip()
    email_conf = datos.get("vEmailNuevoConf", "").strip()
    patron_email = r'^[\w\.-]+@[\w\.-]+\.(com|co)$'
    if not re.match(patron_email, email, re.IGNORECASE):
        return False, "El correo debe tener un formato válido (ejemplo@dominio.com o .co)."
    if email != email_conf:
        return False, "Los correos electrónicos no coinciden."

    # --- VALIDAR CONTRASEÑA ---
    contrasena = datos.get("vContraNueva", "")
    if len(contrasena) < 6:
        return False, "La contraseña debe tener al menos 6 caracteres."
    tiene_letra = bool(re.search(r'[A-Za-zÁÉÍÓÚáéíóúñÑ]', contrasena))
    tiene_numero = bool(re.search(r'\d', contrasena))
    tiene_simbolo = bool(re.search(r'[!@#$%^&*()_\-+=<>?/.,;:{}[\]~]', contrasena))
    if not (tiene_letra and tiene_numero and tiene_simbolo):
        return False, "La contraseña debe incluir letras, números y un símbolo."

    # --- VALIDAR DIRECCIÓN ---
    direccion = datos.get("vDireccion", "").lower().strip()
    palabras_validas = ["calle", "carrera", "transversal", "diagonal", "manzana", "casa", "apartamento"]
    if not any(p in direccion for p in palabras_validas):
        return False, "La dirección debe tener un formato válido (Ejemplo: 'Calle 10 #5-20', 'Carrera 7 Diagonal 23')."

    # --- VALIDAR TELÉFONO ---
    telefono = datos.get("vNumero", "").strip()
    if not re.match(r'^[3]\d{9}$', telefono):
        return False, "El número de celular debe tener 10 dígitos y comenzar por 3 (Ejemplo: 3101234567)."

    # --- VALIDAR AUTORIZACIÓN ---
    if not datos.get("vAutorizacion"):
        return False, "Debes autorizar el tratamiento de datos personales."

    return True, ""
