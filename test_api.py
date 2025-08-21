import requests

BASE = "https://reqres.in/api"

def test_list_users_status_200():
    r = requests.get(f"{BASE}/users", params={"page": 2}, timeout=10)
    assert r.status_code == 200
    body = r.json()
    assert "data" in body and isinstance(body["data"], list)

def test_single_user_has_basic_fields():
    r = requests.get(f"{BASE}/users/2", timeout=10)
    assert r.status_code == 200
    user = r.json().get("data", {})
    for key in ("id", "email", "first_name", "last_name", "avatar"):
        assert key in user

def test_register_missing_password_returns_4xx():
    payload = {"email": "eve.holt@reqres.in"}
    r = requests.post(f"{BASE}/register", json=payload, timeout=10)
    assert r.status_code in (400, 401)
    assert "error" in r.json()
