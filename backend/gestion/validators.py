import re

COEFICIENTES_CEDULA = [2, 1, 2, 1, 2, 1, 2, 1, 2]
PATRONES_BLOQUEADOS = [
    r"<script",
    r"javascript:",
    r"['\";`]",
]


def validar_cedula_ecuatoriana(cedula: str) -> tuple[bool, str]:
    valor = (cedula or "").strip()

    if not valor.isdigit():
        return False, "Solo debes ingresar números en el campo de cédula."

    if len(valor) != 10:
        return False, "La cédula ecuatoriana debe tener exactamente 10 dígitos."

    digitos = [int(d) for d in valor]
    provincia = digitos[0] * 10 + digitos[1]
    tercer_digito = digitos[2]

    if provincia < 1 or provincia > 24:
        return False, "La cédula no corresponde a una provincia válida de Ecuador."

    if tercer_digito >= 6:
        return False, "Cédula ecuatoriana inválida para persona natural."

    suma = 0
    for idx, coef in enumerate(COEFICIENTES_CEDULA):
        producto = digitos[idx] * coef
        if producto >= 10:
            producto -= 9
        suma += producto

    residuo = suma % 10
    digito_verificador = 0 if residuo == 0 else 10 - residuo

    if digito_verificador != digitos[9]:
        return False, "Cédula ecuatoriana inválida."

    return True, "Cédula ecuatoriana válida."


def tiene_patron_no_permitido(texto: str) -> bool:
    contenido = texto or ""
    return any(re.search(patron, contenido, re.IGNORECASE) for patron in PATRONES_BLOQUEADOS)