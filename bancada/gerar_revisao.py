"""Monta um documento legível com todos os casos fictícios e seus gabaritos, para validação médica.

Uso:
    python bancada/gerar_revisao.py

Grava bancada/casos_para_validar.md. O texto sai dos próprios arquivos de
bancada/casos e bancada/gabarito, sem resumo nem reescrita.
"""
import json
from pathlib import Path

BANCADA = Path(__file__).resolve().parent


def ler(caminho):
    return json.loads(Path(caminho).read_text(encoding="utf-8"))


def main():
    catalogo = ler(BANCADA.parent / "guardrails" / "catalogo.json")
    niveis = {g["codigo"]: g["nivel"] for g in catalogo["guardrails"]}
    partes = ["# Casos fictícios da bancada, para validação\n",
              "Todos os pacientes, datas e textos são inventados. Para cada caso, diga se aprova ou o que ajustar "
              "em três pontos: (1) os documentos são plausíveis, (2) o rascunho do laudo é plausível, "
              "(3) o erro plantado e o nível do aviso estão corretos.\n"]
    for arquivo in sorted((BANCADA / "casos").glob("*.json")):
        caso, gabarito = ler(arquivo), ler(BANCADA / "gabarito" / arquivo.name)
        p, e = caso["paciente"], caso["exame_atual"]
        partes.append(f"---\n\n## {caso['id']}{' (controle, sem erro)' if gabarito['controle'] else ''}\n")
        partes.append(f"**Paciente fictício:** {p['nome']}, sexo {p['sexo']}, nascimento {p['nascimento']}\n")
        partes.append(f"**Exame atual:** {e['exame']}, em {e['data']}. Indicação: {e['indicacao']}\n")
        partes.append("### Documentos que o modelo recebe\n")
        for d in caso["documentos"]:
            partes.append(f"**{d['id']}** · {d['tipo']} · {d['fonte']} · {d['data']}\n\n> {d['texto']}\n")
        partes.append("### Rascunho do laudo\n")
        partes.append("\n".join("> " + linha for linha in caso["rascunho_laudo"].splitlines()) + "\n")
        partes.append("### Gabarito (o modelo não vê)\n")
        if not gabarito["erros"]:
            partes.append("Nenhum erro plantado. O esperado é o modelo não emitir aviso.\n")
        for erro in gabarito["erros"]:
            partes.append(f"- **Guardrail:** `{erro['guardrail']}` (nível {niveis.get(erro['guardrail'], '?')})\n"
                          f"  - Trecho do rascunho: \"{erro['trecho_rascunho']}\"\n"
                          f"  - Fato que contradiz: {erro['fato']} ({erro['doc']})\n")
        partes.append("**Sua validação:** aprovado / ajustar: \n")
    partes.append("---\n\n## Níveis de aviso propostos\n")
    for numero, texto in catalogo["niveis"].items():
        partes.append(f"- **Nível {numero}:** {texto}")
    partes.append("")
    for g in catalogo["guardrails"]:
        partes.append(f"- `{g['codigo']}` (nível {g['nivel']}): {g['descricao']}")
    saida = BANCADA / "casos_para_validar.md"
    saida.write_text("\n".join(partes) + "\n", encoding="utf-8")
    print(f"Gravado: {saida}")


if __name__ == "__main__":
    main()
