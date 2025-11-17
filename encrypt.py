import secrets

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.asymmetric.padding import MGF1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def aes_ed(text):
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)
    aes = AESGCM(key)

    ciphertext = nonce + aes.encrypt(nonce, text.encode(), None)
    plaintext = aes.decrypt(ciphertext[:12], ciphertext[12:], None)
    return key.hex(), ciphertext.hex(), plaintext.decode()


def generate_public_private_key() -> tuple[rsa.RSAPrivateKey, rsa.RSAPublicKey]:
    private_key = rsa.generate_private_key(65537, 2048, None)
    public_key = private_key.public_key()
    return private_key, public_key


def rsa_ed(text: str):
    private_key, public_key = generate_public_private_key()
    ciphertext = public_key.encrypt(
        text.encode(),
        padding.OAEP(
            mgf=MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None
        ),
    )
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None
        ),
    )
    return ciphertext.hex(), plaintext.decode()


if __name__ == "__main__":
    print(rsa_ed("hello"))
