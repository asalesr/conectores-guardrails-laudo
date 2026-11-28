"""Compara os avisos de cada modelo com o gabarito dos erros plantados.

Uso:
    python bancada/avaliar.py

Lê bancada/resultados/<modelo>/ e bancada/gabarito/, mostra uma tabela por
modelo e grava bancada/resultados/comparativo.csv (abre no Excel).

Como conta:
  - acerto: o modelo emitiu, naquele caso, um aviso com o código de um erro plantado;
  - erro que passou: erro plantado sem aviso com o mesmo código;
  - falso alerta: aviso com código que não está no gabarito daquele caso.
A comparação é por código de guardrail em cada caso; o trecho citado pelo
modelo não é conferido automaticamente (fica para a auditoria manual).
"""
import csv
import json
import sys
from pathlib import Path

BANCADA = Path(__file__).resolve().parent


def ler(caminho):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def avaliar_modelo(pasta, gabaritos, casos):
    m = {"modelo": pasta.name, "casos": 0, "acertos": 0, "erros_que_passaram": 0, "falsos_alertas": 0,
         "controles": 0, "controles_com_aviso": 0, "fatos": 0, "fatos_com_fonte_certa": 0,
         "fatos_com_documento_inexistente": 0, "fatos_com_data_diferente": 0,
         "falhas_de_formato": 0, "segundos": 0.0}
    detalhes = []
    for caso_id, gabarito in sorted(gabaritos.items()):
        arquivo = pasta / f"{caso_id}.json"
        if not arquivo.exists():
            detalhes.append(f"  {caso_id}: sem resultado")
            continue
        resultado = ler(arquivo)
        m["casos"] += 1
        esperados = {e["guardrail"] for e in gabarito["erros"]}
        emitidos = {a.get("guardrail") for a in resultado["avisos"]}
        faltou, sobrou = esperados - emitidos, emitidos - esperados
        m["acertos"] += len(esperados & emitidos)
        m["erros_que_passaram"] += len(faltou)
        m["falsos_alertas"] += len(sobrou)
        if gabarito["controle"]:
            m["controles"] += 1
            m["controles_com_aviso"] += bool(emitidos)
        datas = {d["id"]: d["data"] for d in casos[caso_id]["documentos"]}
        for fato in resultado["fatos"]:
            m["fatos"] += 1
            if not isinstance(fato, dict) or fato.get("doc") not in datas:
                m["fatos_com_documento_inexistente"] += 1
            elif datas[fato["doc"]] != fato.get("data"):
                m["fatos_com_data_diferente"] += 1
            else:
                m["fatos_com_fonte_certa"] += 1
        m["falhas_de_formato"] += sum(resultado["falha_formato"].values())
        m["segundos"] += sum(resultado["segundos"].values())
        if faltou or sobrou:
            partes = []
            if faltou:
                partes.append("passou sem aviso: " + ", ".join(sorted(faltou)))
            if sobrou:
                partes.append("falso alerta: " + ", ".join(sorted(str(s) for s in sobrou)))
            detalhes.append(f"  {caso_id}: " + "; ".join(partes))
    plantados = m["acertos"] + m["erros_que_passaram"]
    m["deteccao_pct"] = round(100 * m["acertos"] / plantados) if plantados else ""
    m["segundos_por_caso"] = round(m.pop("segundos") / m["casos"], 1) if m["casos"] else ""
    return m, detalhes


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    gabaritos = {a.stem: ler(a) for a in (BANCADA / "gabarito").glob("*.json")}
    casos = {a.stem: ler(a) for a in (BANCADA / "casos").glob("*.json")}
    pastas = sorted(p for p in (BANCADA / "resultados").glob("*") if p.is_dir())
    if not pastas:
        sys.exit("Nenhum resultado ainda. Rode antes: python bancada/rodar_bancada.py --modelo NOME")

    validados = sum(1 for g in gabaritos.values() if g.get("validacao"))
    print(f"Gabaritos validados pelo radiologista: {validados} de {len(gabaritos)}."
          + ("" if validados == len(gabaritos) else " Os números abaixo incluem casos ainda não validados."))

    linhas = []
    for pasta in pastas:
        m, detalhes = avaliar_modelo(pasta, gabaritos, casos)
        linhas.append(m)
        print(f"\n== {m['modelo']} ({m['casos']} casos) ==")
        print(f"  Erros plantados detectados: {m['acertos']} de {m['acertos'] + m['erros_que_passaram']} ({m['deteccao_pct']}%)")
        print(f"  Falsos alertas: {m['falsos_alertas']}")
        print(f"  Casos de controle com aviso: {m['controles_com_aviso']} de {m['controles']}")
        print(f"  Fatos do resumo com fonte e data corretas: {m['fatos_com_fonte_certa']} de {m['fatos']}"
              f" (documento inexistente: {m['fatos_com_documento_inexistente']}; data diferente da do documento: {m['fatos_com_data_diferente']})")
        print(f"  Respostas fora do formato: {m['falhas_de_formato']}")
        print(f"  Tempo médio por caso: {m['segundos_por_caso']} s")
        print("\n".join(detalhes) if detalhes else "  Sem divergências em relação ao gabarito.")

    saida = BANCADA / "resultados" / "comparativo.csv"
    with saida.open("w", newline="", encoding="utf-8-sig") as f:
        escritor = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter=";")
        escritor.writeheader()
        escritor.writerows(linhas)
    print(f"\nTabela gravada em: {saida}")


if __name__ == "__main__":
    main()
