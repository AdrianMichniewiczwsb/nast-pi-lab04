def test_protected_without_token(client):
    r = client.get("/users/me")
    assert r.status_code == 401

def test_tasks_are_scoped_to_current_user(client):
    client.post("/auth/register", json={"email": "u1@example.com", "name": "U1", "password": "Haslo123!"})
    token1 = client.post("/auth/login", data={"username": "u1@example.com", "password": "Haslo123!"}).json()["access_token"]
    headers1 = {"Authorization": f"Bearer {token1}"}

    client.post("/auth/register", json={"email": "u2@example.com", "name": "U2", "password": "Haslo123!"})
    token2 = client.post("/auth/login", data={"username": "u2@example.com", "password": "Haslo123!"}).json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    r_create = client.post("/tasks", json={"title": "Task U1"}, headers=headers1)
    assert r_create.status_code == 201
    task_id = r_create.json()["id"]

    r_get = client.get("/tasks", headers=headers2)
    assert r_get.status_code == 200
    assert len(r_get.json()) == 0

    r_del = client.delete(f"/tasks/{task_id}", headers=headers2)
    assert r_del.status_code == 403
