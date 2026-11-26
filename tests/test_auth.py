def test_register(client):
    r = client.post("/auth/register", json={
        "email": "a@example.com", "name": "Anna", "password": "Haslo123!"
    })
    assert r.status_code == 201
    assert "password" not in r.json()
    assert "hashed_password" not in r.json()

def test_short_password_is_422(client):
    r = client.post("/auth/register", json={
        "email": "b@example.com", "name": "Bartek", "password": "123"
    })
    assert r.status_code == 422

def test_duplicate_email(client):
    client.post("/auth/register", json={"email": "dup@example.com", "name": "Test", "password": "Haslo123!"})
    r = client.post("/auth/register", json={"email": "dup@example.com", "name": "Test2", "password": "Haslo123!"})
    assert r.status_code == 409

def test_login_and_me(client):
    client.post("/auth/register", json={"email": "c@example.com", "name": "Cezary", "password": "Haslo123!"})
    r_login = client.post("/auth/login", data={"username": "c@example.com", "password": "Haslo123!"})
    assert r_login.status_code == 200
    token = r_login.json()["access_token"]

    r_me = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert r_me.status_code == 200
    assert r_me.json()["email"] == "c@example.com"
