"""Bancada da Fase 1: roda um modelo local nos casos fictícios.

Uso:
    python bancada/rodar_bancada.py --modelo NOME_DO_MODELO

Para cada caso de bancada/casos faz duas chamadas ao modelo:
  1. resumo: extrai os fatos dos documentos, cada um com fonte e data;
  2. avisos: confronta o rascunho do laudo com esses fatos e o catálogo.
Grava um arquivo por caso em bancada/resultados/<modelo>/.

O gabarito (bancada/gabarito) nunca é lido aqui: o modelo não vê a resposta.
Usa só a biblioteca padrão do Python; a única instalação necessária é o
servidor do modelo (Ollama ou outro com API compatível com OpenAI).
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

BANCADA = Path(__file__).resolve().parent
CATALOGO = BANCADA.parent / "guardrails" / "catalogo.json"


def ler(caminho):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def chamar_modelo(url, modelo, prompt, timeout):
    """Devolve (texto da resposta, segundos gastos, contagem de tokens)."""
    corpo = {
        "model": modelo,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "response_format": {"type": "json_object"},
    }
    requisicao = urllib.request.Request(
        url.rstrip("/") + "/chat/completions",
        data=json.dumps(corpo).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    inicio = time.perf_counter()
    with urllib.request.urlopen(requisicao, timeout=timeout) as resposta:
        dados = json.load(resposta)
    segundos = round(time.perf_counter() - inicio, 1)
    return dados["choices"][0]["message"]["content"], segundos, dados.get("usage", {})


def extrair_json(texto):
    """Lê o objeto JSON da resposta; devolve None se o modelo não respeitou o formato."""
    achado = re.search(r"\{.*\}", texto or "", re.DOTALL)
    if not achado:
        return None
    try:
        return json.loads(achado.group(0))
    except json.JSONDecodeError:
        return None


def texto_exame(caso):
    exame = caso["exame_atual"]
    return f'{exame["exame"]}, realizado em {exame["data"]}. Indicação: {exame["indicacao"]}'


def texto_documentos(caso):
    return "\n\n".join(
        f'[{d["id"]}] {d["tipo"]} — {d["fonte"]} — {d["data"]}\n{d["texto"]}'
        for d in caso["documentos"]
    )


def rodar_caso(caso, catalogo, prompts, url, modelo, timeout):
    niveis = {g["codigo"]: g["nivel"] for g in catalogo["guardrails"]}
    texto_catalogo = "\n".join(f'- {g["codigo"]}: {g["descricao"]}' for g in catalogo["guardrails"])

    prompt_resumo = (
        prompts["resumo"]
        .replace("{{EXAME_ATUAL}}", texto_exame(caso))
        .replace("{{DOCUMENTOS}}", texto_documentos(caso))
    )
    bruto_resumo, seg_resumo, tok_resumo = chamar_modelo(url, modelo, prompt_resumo, timeout)
    resumo = extrair_json(bruto_resumo)
    fatos = resumo.get("fatos", []) if isinstance(resumo, dict) else []

    prompt_avisos = (
        prompts["guardrails"]
        .replace("{{CATALOGO}}", texto_catalogo)
        .replace("{{EXAME_ATUAL}}", texto_exame(caso))
        .replace("{{FATOS}}", json.dumps(fatos, ensure_ascii=False, indent=1))
        .replace("{{RASCUNHO}}", caso["rascunho_laudo"])
    )
    bruto_avisos, seg_avisos, tok_avisos = chamar_modelo(url, modelo, prompt_avisos, timeout)
    resposta_avisos = extrair_json(bruto_avisos)
    avisos = resposta_avisos.get("avisos", []) if isinstance(resposta_avisos, dict) else []
    avisos = [a for a in avisos if isinstance(a, dict)]
    for aviso in avisos:
        aviso["nivel"] = niveis.get(aviso.get("guardrail"))  # None = código fora do catálogo

    return {
        "caso": caso["id"],
        "modelo": modelo,
        "fatos": fatos,
        "resumo": resumo.get("resumo", "") if isinstance(resumo, dict) else "",
        "avisos": avisos,
        "falha_formato": {"resumo": resumo is None, "avisos": resposta_avisos is None},
        "segundos": {"resumo": seg_resumo, "avisos": seg_avisos},
        "tokens": {"resumo": tok_resumo, "avisos": tok_avisos},
        "resposta_bruta": {"resumo": bruto_resumo, "avisos": bruto_avisos},
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Roda um modelo local nos casos fictícios da bancada.")
    parser.add_argument("--modelo", required=True, help="nome do modelo no servidor local (ex.: o nome mostrado por 'ollama list')")
    parser.add_argument("--url", default=os.environ.get("LLM_URL", "http://localhost:11434/v1"),
                        help="endereço da API compatível com OpenAI")
    parser.add_argument("--timeout", type=int, default=1800, help="segundos de espera por chamada")
    args = parser.parse_args()

    catalogo = ler(CATALOGO)
    prompts = {
        nome: (BANCADA / "prompts" / f"{nome}.md").read_text(encoding="utf-8")
        for nome in ("resumo", "guardrails")
    }
    pasta_saida = BANCADA / "resultados" / re.sub(r'[\\/:*?"<>|]', "_", args.modelo)
    pasta_saida.mkdir(parents=True, exist_ok=True)

    arquivos = sorted((BANCADA / "casos").glob("*.json"))
    for numero, arquivo in enumerate(arquivos, 1):
        caso = ler(arquivo)
        if "FICTÍCIO" not in caso.get("marca", ""):
            sys.exit(f'PARADO: {arquivo.name} não traz a marca "FICTÍCIO". A bancada só roda casos fictícios.')
        print(f"[{numero}/{len(arquivos)}] {caso['id']} ...", end=" ", flush=True)
        resultado = rodar_caso(caso, catalogo, prompts, args.url, args.modelo, args.timeout)
        (pasta_saida / f"{caso['id']}.json").write_text(
            json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
        tempo = resultado["segundos"]["resumo"] + resultado["segundos"]["avisos"]
        print(f"{len(resultado['avisos'])} aviso(s), {tempo:.0f} s")

    print(f"\nResultados em: {pasta_saida}")
    print("Para comparar com o gabarito: python bancada/avaliar.py")


if __name__ == "__main__":
    main()
