import base64
import hashlib
import hmac
import secrets
import sqlite3


_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_SCRYPT_SALT_BYTES = 16
_SCRYPT_KEY_BYTES = 64
_SCRYPT_MAXMEM = 64 * 1024 * 1024


def gerar_hash_senha(senha):
    """Gera o valor que deve ser armazenado na coluna password."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    salt = secrets.token_bytes(_SCRYPT_SALT_BYTES)
    chave = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_SCRYPT_KEY_BYTES,
        maxmem=_SCRYPT_MAXMEM,
    )
    salt_codificado = base64.b64encode(salt).decode("ascii")
    chave_codificada = base64.b64encode(chave).decode("ascii")
    return f"scrypt-v1${salt_codificado}${chave_codificada}"


def _verificar_senha(senha, hash_armazenado):
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, salt_codificado, chave_codificada = hash_armazenado.split("$", 2)
        if algoritmo != "scrypt-v1":
            return False

        salt = base64.b64decode(salt_codificado, validate=True)
        chave_armazenada = base64.b64decode(chave_codificada, validate=True)
        if len(salt) != _SCRYPT_SALT_BYTES or len(chave_armazenada) != _SCRYPT_KEY_BYTES:
            return False
    except (ValueError, TypeError):
        return False

    chave_calculada = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_SCRYPT_KEY_BYTES,
        maxmem=_SCRYPT_MAXMEM,
    )
    return hmac.compare_digest(chave_calculada, chave_armazenada)


def fazer_login(usuario, senha, caminho_banco="banco_de_dados.db"):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    conexao = sqlite3.connect(caminho_banco)
    try:
        cursor = conexao.execute(
            "SELECT password FROM usuarios WHERE username = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and _verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."