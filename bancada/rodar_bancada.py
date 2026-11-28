"""Bancada da Fase 1: roda um modelo local nos casos fictícios.

Uso:
    python bancada/rodar_bancada.py --modelo NOME_DO_MODELO

Para cada caso de bancada/casos faz duas chamadas ao modelo:
  1. resumo: extrai os fatos dos documentos, cada um com fonte e data;
  2. avisos: confronta o rascunho do laudo com esses fatos e o catálogo.
Grava um arquivo por caso em bancada/resultados/<modelo>/.

O gabarito (bancada/gabarito) nunca é lido aqui: o modelo não vê a resposta.
Usa só a biblioteca padrão do Python. O modelo pode estar em um servidor local
(Ollama) ou em um serviço com API compatível com OpenAI, como o OpenRouter:

    python bancada/rodar_bancada.py --url https://openrouter.ai/api/v1 --modelo ID_DO_MODELO

Em serviço externo, a chave vem da variável de ambiente LLM_API_KEY. Ela nunca
é escrita em arquivo, na linha de comando nem na saída. Serviço externo só
recebe caso fictício: o script para se algum caso não trouxer a marca.
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BANCADA = Path(__file__).resolve().parent
CATALOGO = BANCADA.parent / "guardrails" / "catalogo.json"


def ler(caminho):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


ESPERAS_SE_OCUPADO = (15, 30, 60, 120)  # segundos; fila cheia (429) ou serviço indisponível (503)


def enviar(url, corpo, timeout, chave):
    cabecalhos = {"Content-Type": "application/json"}
    if chave:
        cabecalhos["Authorization"] = f"Bearer {chave}"
    dados = json.dumps(corpo).encode("utf-8")
    for espera in (*ESPERAS_SE_OCUPADO, None):
        requisicao = urllib.request.Request(url.rstrip("/") + "/chat/completions", data=dados, headers=cabecalhos)
        try:
            with urllib.request.urlopen(requisicao, timeout=timeout) as resposta:
                return json.load(resposta)
        except urllib.error.HTTPError as erro:
            if erro.code not in (429, 503) or espera is None:
                raise
            print(f"(servidor ocupado, aguardando {espera} s)", end=" ", flush=True)
            time.sleep(espera)


def chamar_modelo(url, modelo, prompt, timeout, chave=None):
    """Devolve (texto da resposta, segundos gastos, contagem de tokens)."""
    corpo = {
        "model": modelo,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "response_format": {"type": "json_object"},
    }
    inicio = time.perf_counter()
    try:
        try:
            dados = enviar(url, corpo, timeout, chave)
        except urllib.error.HTTPError as erro:
            if erro.code != 400:
                raise
            # Alguns provedores recusam o modo JSON; tenta de novo sem ele.
            corpo.pop("response_format")
            dados = enviar(url, corpo, timeout, chave)
    except urllib.error.HTTPError as erro:
        detalhe = erro.read().decode("utf-8", "replace")[:400]
        sys.exit(f"\nPARADO: o servidor respondeu HTTP {erro.code}. {detalhe}")
    except urllib.error.URLError as erro:
        sys.exit(f"\nPARADO: não consegui falar com {url} ({erro.reason}).")
    segundos = round(time.perf_counter() - inicio, 1)
    if not dados.get("choices"):
        sys.exit(f"\nPARADO: resposta sem conteúdo. {json.dumps(dados, ensure_ascii=False)[:400]}")
    return dados["choices"][0]["message"].get("content") or "", segundos, dados.get("usage", {})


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


def rodar_caso(caso, catalogo, prompts, url, modelo, timeout, chave, versao_prompts):
    niveis = {g["codigo"]: g["nivel"] for g in catalogo["guardrails"]}
    texto_catalogo = "\n".join(f'- {g["codigo"]}: {g["descricao"]}' for g in catalogo["guardrails"])

    prompt_resumo = (
        prompts["resumo"]
        .replace("{{EXAME_ATUAL}}", texto_exame(caso))
        .replace("{{DOCUMENTOS}}", texto_documentos(caso))
    )
    bruto_resumo, seg_resumo, tok_resumo = chamar_modelo(url, modelo, prompt_resumo, timeout, chave)
    resumo = extrair_json(bruto_resumo)
    fatos = resumo.get("fatos", []) if isinstance(resumo, dict) else []

    prompt_avisos = (
        prompts["guardrails"]
        .replace("{{CATALOGO}}", texto_catalogo)
        .replace("{{EXAME_ATUAL}}", texto_exame(caso))
        .replace("{{FATOS}}", json.dumps(fatos, ensure_ascii=False, indent=1))
        .replace("{{RASCUNHO}}", caso["rascunho_laudo"])
    )
    bruto_avisos, seg_avisos, tok_avisos = chamar_modelo(url, modelo, prompt_avisos, timeout, chave)
    resposta_avisos = extrair_json(bruto_avisos)
    avisos = resposta_avisos.get("avisos", []) if isinstance(resposta_avisos, dict) else []
    avisos = [a for a in avisos if isinstance(a, dict)]
    for aviso in avisos:
        aviso["nivel"] = niveis.get(aviso.get("guardrail"))  # None = código fora do catálogo

    return {
        "caso": caso["id"],
        "modelo": modelo,
        "versao_prompts": versao_prompts,
        "documentos_usados": [d["id"] for d in caso["documentos"]],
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
    parser.add_argument("--continuar", metavar="PASTA",
                        help="nome de uma pasta de bancada/resultados cuja rodada parou no meio; só roda os casos que faltam")
    args = parser.parse_args()

    catalogo = ler(CATALOGO)
    prompts = {
        nome: (BANCADA / "prompts" / f"{nome}.md").read_text(encoding="utf-8")
        for nome in ("resumo", "guardrails")
    }
    # Identifica a versão do que o modelo recebe (os dois prompts e a lista de guardrails),
    # para não comparar rodadas diferentes sem saber. Notas e níveis do catálogo não entram.
    lista_guardrails = "\n".join(f'- {g["codigo"]}: {g["descricao"]}' for g in catalogo["guardrails"])
    versao_prompts = hashlib.sha256(
        (prompts["resumo"] + prompts["guardrails"] + lista_guardrails).encode("utf-8")
    ).hexdigest()[:10]

    servidor = urllib.parse.urlparse(args.url).hostname or ""
    externo = servidor not in ("localhost", "127.0.0.1", "::1")
    chave = os.environ.get("LLM_API_KEY") if externo else None
    if externo and not chave:
        sys.exit(f"PARADO: {servidor} é um serviço externo e a variável de ambiente LLM_API_KEY não está definida.")

    arquivos = sorted((BANCADA / "casos").glob("*.json"))
    casos = [ler(a) for a in arquivos]
    for arquivo, caso in zip(arquivos, casos):  # confere todos antes de enviar qualquer um
        if "FICTÍCIO" not in caso.get("marca", ""):
            sys.exit(f'PARADO: {arquivo.name} não traz a marca "FICTÍCIO". A bancada só roda casos fictícios.')

    # Uma pasta por modelo, versão de prompt e rodada: repetir ou mudar o prompt não apaga nada.
    if args.continuar:
        pasta_saida = BANCADA / "resultados" / args.continuar
        if not pasta_saida.is_dir() or versao_prompts not in args.continuar:
            sys.exit(f"PARADO: {args.continuar} não existe ou foi feita com outra versão dos prompts ({versao_prompts} é a atual).")
    else:
        pasta_saida = BANCADA / "resultados" / "__".join(
            (re.sub(r'[\\/:*?"<>|]', "_", args.modelo), versao_prompts, time.strftime("%Y%m%d-%H%M")))
    print(f"Servidor: {servidor} ({'externo, só casos fictícios' if externo else 'local'}) | prompts {versao_prompts}")

    for numero, caso in enumerate(casos, 1):
        if (pasta_saida / f"{caso['id']}.json").exists():
            continue  # já feito nesta rodada (só acontece com --continuar)
        print(f"[{numero}/{len(casos)}] {caso['id']} ...", end=" ", flush=True)
        resultado = rodar_caso(caso, catalogo, prompts, args.url, args.modelo, args.timeout,
                               chave, versao_prompts)
        pasta_saida.mkdir(parents=True, exist_ok=True)  # só cria a pasta quando há resultado para gravar
        (pasta_saida / f"{caso['id']}.json").write_text(
            json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
        tempo = resultado["segundos"]["resumo"] + resultado["segundos"]["avisos"]
        print(f"{len(resultado['avisos'])} aviso(s), {tempo:.0f} s")

    print(f"\nResultados em: {pasta_saida}")
    print("Para comparar com o gabarito: python bancada/avaliar.py")


if __name__ == "__main__":
    main()
