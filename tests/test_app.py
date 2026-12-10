def test_saude(cliente):
    r = cliente.get("/saude")
    assert r.status_code == 200 and r.json["status"] == "ok"


def test_exemplos_para_download(cliente):
    with cliente.get("/exemplos/exemplo.csv") as r:
        assert r.status_code == 200
    with cliente.get("/exemplos/fundo-exemplo.png") as r:
        assert r.status_code == 200
    assert cliente.get("/exemplos/outro.txt").status_code == 404


def test_novo_modelo_nasce_com_exemplos(cliente):
    r = cliente.post("/api/modelos", json={"nome": "Teste"})
    assert r.status_code == 200
    assert r.json["planilha"] == "planilha.csv" and r.json["fundo"] == "fundo.png"


def test_mesma_pessoa_em_varias_linhas_gera_varios_pdfs(cliente):
    modelo = cliente.post("/api/modelos", json={"nome": "Teste"}).json
    r = cliente.post(f"/api/modelos/{modelo['id']}/gerar", json=modelo)
    assert r.status_code == 200
    itens = r.json
    assert len(itens) == 4
    maria = [i["arquivo"] for i in itens if i["nome"] == "Maria Exemplo"]
    assert maria == [
        "001_Maria_Exemplo_Tutorial_de_Python.pdf",
        "004_Maria_Exemplo_Palestra_de_Abertura.pdf",
    ]
