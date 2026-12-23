# -*- coding: utf-8 -*-
"""
Cada etapa tem a sua celula «Sua vez» sem preencher. Roda sem Docker e sem
bibliotecas:

    python3 tests/test_sua_vez.py   (ou pytest)
"""
import contextlib
import glob
import importlib
import importlib.util
import io
import json
import os
import re
import sys
import types
from unittest import mock

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARCA = "# Sua vez"
VARIAVEL_DE = {"n_hipoteses": "hipoteses"}    # o campo que sai de outra variavel


def codigo(n):
    caminho, = glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % n))
    with open(caminho, encoding="utf-8") as fh:
        return ["".join(c["source"]) for c in json.load(fh)["cells"] if c["cell_type"] == "code"]


def lacunas(n):
    return [f for f in codigo(n) if f.startswith(MARCA)]


def test_toda_etapa_vem_sem_preencher():
    for n in range(1, 10):
        celulas = lacunas(n)
        assert len(celulas) == 1, "etapa %d: esperava uma celula «Sua vez»" % n
        chamada = celulas[0].split("registrar(%d," % n)
        assert len(chamada) == 2, "etapa %d: a «Sua vez» nao grava a resposta" % n
        campos = re.findall(r"\b(\w+)=", chamada[1])
        assert campos, "etapa %d: nenhum campo na resposta" % n
        for campo in campos:
            variavel = VARIAVEL_DE.get(campo, campo)
            assert re.search(r"^%s = (None|\[\])(\s|$)" % variavel, celulas[0], re.M), \
                "etapa %d: o campo %s ja vem preenchido" % (n, campo)



def ler(*partes):
    with open(os.path.join(RAIZ, *partes), encoding="utf-8") as fh:
        return fh.read()


@contextlib.contextmanager
def sem_bibliotecas():
    """Importa os modulos de liga/ com o banco de mentira."""
    pacote = types.ModuleType("liga")
    pacote.__path__ = [os.path.join(RAIZ, "liga")]
    banco = mock.MagicMock()
    with mock.patch.dict(sys.modules, {"liga": pacote, "liga.banco": banco}):
        for nome in [n for n in sys.modules if n.startswith("liga.") and n != "liga.banco"]:
            del sys.modules[nome]                 # o patch.dict devolve no fim
        yield banco


def test_hipotese_precisa_de_dado_recorte_e_indicador_sem_repetir():
    with sem_bibliotecas():
        contar = importlib.import_module("liga.hipoteses").contar_hipoteses
    boa = "Dado: uf. Recorte: últimos 45 dias. Indicador: taxa de devolução"
    with contextlib.redirect_stdout(io.StringIO()):
        assert contar(["a", "b", "c"]) == 0
        assert contar([boa, boa, boa.upper()]) == 1
        assert contar(["Dado: uf. Recorte: base inteira", "Dado: . Recorte: x. Indicador: y"]) == 0
        assert contar([boa, "canal; base inteira; % sem idade",
                       "**Dado:** `valor_total` · Recorte: faixas · Indicador: taxa"]) == 3
    assert "contar_hipoteses(hipoteses)" in lacunas(6)[0]


def test_a_c4_fala_de_uma_faixa_que_tem_pedido():
    """O corte da sugestao e o mesmo da faixa baixa da etapa 4 (abaixo dele ha pedidos)."""
    corte = re.search(r"valor_total < (\d+) THEN 'baixo'", ler("liga", "referencia.py")).group(1)
    celula = [f for f in codigo(8) if f.startswith("baratos =")][0]
    assert re.search(r'\["valor_total"\] < ([\d_]+)', celula).group(1).replace("_", "") == corte
    assert "abaixo de R$ 10.000" in ler("ia", "sugestoes.md") and corte == "10000"


def test_a_c3_compara_os_dois_periodos():
    celula = [f for f in codigo(8) if '"transportadora"' in f][0]
    assert "2026-07-18" in celula


def test_as_duas_listas_de_vazamento_valem():
    with sem_bibliotecas():
        conferir = importlib.import_module("liga.conferir")
        aceitos = sys.modules["liga.referencia"].etapa7()["vazamentos"]
    spec = {"tipo": "conjunto"}
    base = "dias_atraso, dt_devolucao, motivo_devolucao, status"
    assert conferir._bate(spec, base, aceitos)
    assert conferir._bate(spec, base + ", transportadora", aceitos), "a lista com transportadora reprova"
    assert not conferir._bate(spec, base + ", canal", aceitos)
    assert not conferir._bate(spec, "status", aceitos)


def test_registrar_aceita_array_do_numpy_e_index_do_pandas():
    class Vetor:                                 # como np.array e pd.Index: tem tolist()
        def tolist(self):
            return ["status", "dias_atraso"]

    with sem_bibliotecas() as banco:
        achados = importlib.import_module("liga.achados")
        with contextlib.redirect_stdout(io.StringIO()):
            achados.registrar(7, vazamentos=Vetor())
    gravados = [c.args[1] for c in banco.conexao().cursor().execute.call_args_list if len(c.args) > 1]
    assert (7, "vazamentos", "dias_atraso, status") in gravados, gravados


def test_o_material_do_aluno_nao_adianta_a_resposta():
    comentarios = "\n".join(l for l in ler("carga", "eda", "50_loja.sql").splitlines() if l.startswith("--"))
    assert not re.search(r"(?i)etapa \d|plantio|\bem U\b|eletronicos|app novo|ausencia", comentarios)
    assert "50_loja.sql" not in ler("dados", "loja.md")
    assert "em U" not in ler("desafios", "desafios.md")
    assert "despacho" in ler("dados", "loja.md")


def test_com_solucao_sem_as_celulas_falha_antes_de_mexer_em_nada():
    """make testar-com-solucao passa --com-solucao: sem a solucao no clone, sai com erro."""
    falso = mock.MagicMock()
    modulos = {nome: falso for nome in (
        "nbformat", "nbconvert", "nbconvert.preprocessors", "liga",
        "liga.banco", "liga.conferir", "liga.contrato")}
    modulos["liga.gabarito"] = None                      # import falha, como sem a solucao

    def nao_podia(*a, **k):
        raise AssertionError("seguiu em frente sem a solucao")

    spec = importlib.util.spec_from_file_location("trilha_em_teste", os.path.join(RAIZ, "tests", "testar_trilha.py"))
    with mock.patch.dict(sys.modules, modulos), mock.patch.object(sys, "argv", ["x", "--com-solucao"]):
        trilha = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(trilha)
        for nome in ("rodar", "limpar_trabalho", "reset", "executar"):
            setattr(trilha, nome, nao_podia)
        with contextlib.redirect_stdout(io.StringIO()):
            assert trilha.main() == 1, "saiu com sucesso sem a solucao"
    receita = ler("Makefile").split("\ntestar-com-solucao:")[1].split("\n\n")[0]
    assert "--com-solucao" in receita, "o Makefile nao exige a solucao"


def test_nao_manda_desfazer_a_pasta_dos_notebooks():
    """O checkout da pasta inteira apagaria o codigo do aluno."""
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in {".git", "__pycache__", "saida", "tests"}]
        for nome in nomes:
            if nome.endswith((".py", ".md", ".sh")):
                with open(os.path.join(raiz, nome), encoding="utf-8", errors="replace") as fh:
                    assert not re.search(r"git (checkout|restore)( --)? notebooks/?(?![\w%/.])", fh.read()), nome


if __name__ == "__main__":
    falhas = 0
    for nome, teste in sorted(globals().items()):
        if not nome.startswith("test_"):
            continue
        try:
            teste()
        except Exception as e:                    # noqa: BLE001
            falhas += 1
            print("❌ %s: %s" % (nome, str(e)[:600]))
    if falhas:
        sys.exit(1)
    print("✅ as 9 etapas vêm sem preencher e os achados da revisão estão cobertos")
