from app.core.security import create_token, decode_token, hash_password, verify_password


def test_password_hash_and_verify_roundtrip():
    hashed = hash_password("correct-horse-battery-staple")
    assert hashed != "correct-horse-battery-staple"
    assert verify_password("correct-horse-battery-staple", hashed)
    assert not verify_password("wrong-password", hashed)


def test_access_token_roundtrip():
    token = create_token("user-123", "access", {"roles": ["Executive"]})
    payload = decode_token(token)
    assert payload["sub"] == "user-123"
    assert payload["type"] == "access"
    assert payload["roles"] == ["Executive"]


def test_decode_token_rejects_garbage():
    assert decode_token("not-a-real-token") is None
