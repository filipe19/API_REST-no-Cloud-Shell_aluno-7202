from app import IDENTIFICADOR, app


def test_aluno_id_autenticidade():
    assert IDENTIFICADOR == "aluno-9999"


def test_health_retorna_200_e_header():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.headers.get("X-Aluno-Id") == "aluno-7202"
    assert resp.get_json()["aluno"] == "aluno-7202"


def test_put_sem_nome_retorna_400():
    client = app.test_client()
    resp = client.put(
        "/items/1",
        json={"descricao": "sem campo nome"},
        headers={"X-Aluno-Id": "aluno-7202"},
    )
    assert resp.status_code == 400
    assert resp.get_json()["aluno"] == "aluno-7202"
