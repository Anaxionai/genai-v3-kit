"""Passwords and sign-in tokens for DocAnswer live (task 7).

Passwords are stored only as hashes (pwdlib, argon2). Tokens are JWTs signed with JWT_SECRET
(HS256) that expire after TOKEN_MINUTES. Import pwdlib and jwt inside the functions, so the tests
run before you `uv add pyjwt "pwdlib[argon2]"`.
"""

import os  # noqa: F401
from datetime import UTC, datetime, timedelta  # noqa: F401

ALGORITHM = "HS256"
TOKEN_MINUTES = 60


def hash_password(password: str) -> str:
    """The argon2 hash of password from pwdlib's PasswordHash.recommended(). Never store the password."""
    raise NotImplementedError("TODO(task 7): hash a password with pwdlib")


def verify_password(password: str, password_hash: str) -> bool:
    """True when password matches password_hash, else False."""
    raise NotImplementedError("TODO(task 7): check a password against its hash")


def create_token(username: str, team: str) -> str:
    """A JWT with sub=username, team and exp = now (UTC) + TOKEN_MINUTES, signed with
    os.environ["JWT_SECRET"] and ALGORITHM."""
    raise NotImplementedError("TODO(task 7): make a signed token that expires")


def read_token(token: str) -> dict:
    """The token's claims (sub, team, exp). Raises jwt.InvalidTokenError for a forged, damaged or
    expired token (jwt.ExpiredSignatureError is one); pass algorithms=[ALGORITHM]."""
    raise NotImplementedError("TODO(task 7): check a token and return its claims")
