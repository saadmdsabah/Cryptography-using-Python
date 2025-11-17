import bcrypt


def hash_password(password: str) -> bytes:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=10))


def verify_password(password: str, hashed: bytes) -> bool:
    return bcrypt.checkpw(password.encode(), hashed)


if __name__ == "__main__":
    hashed_password = hash_password("password")
    print(hashed_password)
    print(verify_password("password", hashed_password))
