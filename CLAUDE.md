# Conectores e guardrails de laudo — UDI/HUCFF

Contexto completo: HANDOFF_IA_local_guardrails.md (ler antes de propor código).
Foco: conectores somente-leitura (anteriores no Orthanc/PACS Philips, laudos
no RIS, contexto clínico no AGHUX), resumo com modelo local e guardrails.

## Regras que não mudam
1. Nenhum dado real de paciente nesta fase. Só caso fictício ou paciente de
   teste. Todo caso fictício traz a marca "FICTÍCIO" no próprio arquivo.
2. Nenhuma credencial no código, no chat ou no repositório. Só variável de
   ambiente ou cofre; o .env.example lista nomes, nunca valores.
3. Antes de instalar qualquer coisa: perguntar em qual máquina vai rodar e
   explicar cada comando antes de executar. O Anderson não tem muita prática
   com terminal.

## Dados e nuvem
- Dado de paciente nunca vai para a nuvem. O Claude só escreve código.
- Se aparecer dado real (HAR, print, laudo, log), parar e avisar; não ler,
  não resumir, não copiar.
- HAR só de paciente de teste e com tokens e cookies removidos antes.
- Conectores são somente-leitura. Nenhum código escreve em PACS, RIS ou AGHUX.
- Cruzamento de paciente entre sistemas: na dúvida, não juntar.

## Fases
Fase atual: 1 (bancada, dados fictícios). Não iniciar a Fase 2 sem a
governança da Fase 0 (SEI, DPO, conta de serviço) e o ok explícito do Anderson.

## Conteúdo médico
O Anderson valida os casos fictícios, os erros plantados e a lista de
guardrails. Aviso tem três níveis, nunca é silenciado sozinho e nunca
substitui a leitura do exame.

## Técnica
Python 3.13 em .venv próprio. Modelo local por API compatível com OpenAI
(Ollama). Textos e saídas em português do Brasil.
Os scripts da bancada usam só a biblioteca padrão; o .venv nasce quando
surgir a primeira dependência.

## Decisões e ambiente (respostas do Anderson em 24/11/2026)
- Escopo: Orthanc/PACS Philips, laudos anteriores e AGHUX. Tasy e MV ficam
  fora (são de um colega do grupo; o nome da pasta é herança).
- Laudos anteriores: o Philips tem a página de laudo (report), mas não é um
  RIS propriamente dito. Os laudos têm backup incremental no "superdell".
  A rota do conector de laudos ainda não foi definida.
- Mac Pro 2019: é da UDI e fica no HUCFF; não está disponível fora de lá.
- Bancada da Fase 1 (decidido em 28/11/2026): primeira passada pelo
  OpenRouter, só com casos fictícios e preferência por custo zero (variantes
  ":free"; conta sem créditos). A chave fica na variável de ambiente do
  Windows LLM_API_KEY, no escopo do usuário; nunca pedir nem exibir o valor.
  Nada foi instalado no PC de casa. A máquina para modelo local e a medida de
  velocidade continuam em aberto.
- Estado da bancada em 28/11/2026: 20 casos, todos com gabarito
  validado pelo Anderson nessa data (documento de leitura em
  bancada/casos_para_validar.md, regenerado por gerar_revisao.py). Os três
  níveis de aviso do catálogo também foram validados por ele em 28/11/2026.
  O identificador de versão dos prompts passou a considerar só o que o
  modelo recebe; a versão antes chamada ddef4cd207 é a mesma que a3dedd1e08
  (as pastas foram renomeadas, os arquivos antigos guardam o nome velho). Três
  rodadas do modelo gratuito de 30B: todos os erros plantados detectados nos
  casos rodados (14 de 20 na última; os casos 15 a 20 pararam no limite
  diário de pedidos gratuitos). Com o mesmo prompt, duas rodadas deram
  falsos alertas diferentes, logo o modelo varia entre rodadas e cada
  configuração precisa de repetição. Falha a corrigir: no caso de controle 5
  o resumo omitiu a colecistectomia e a etapa de avisos, que só vê os fatos
  extraídos, acusou o laudo correto; a mesma omissão em caso com erro viraria
  erro não detectado. Próximo teste: resumo em lista fixa de itens (cirurgias,
  neoplasias, lesões medidas, anteriores, alergias, função renal), cada um
  preenchido ou marcado "nada consta". Rodada interrompida se retoma com
  --continuar. As filas
  gratuitas do Gemma 4 recusaram por excesso de uso; o Qwen 3.8 de 27B não
  tem variante gratuita.
- Bancada: casos de TC e RM de abdome e pelve. O Claude redige, o Anderson
  valida o conteúdo médico antes de valer como gabarito.
- GitHub automático: autorizado, repositório privado. O handoff e os
  documentos de referência ficam só neste computador.
- Referência externa (25/11/2026): base "radref" de um colega do grupo
  (github.com/winroque/radref, resumos em inglês de classificações e valores
  de referência, CC BY 4.0, conferência assistida por IA). Não entra na
  Fase 1. Candidata a uma segunda família de guardrails (laudo × literatura),
  só com cópia local de versão fixa e conferência na fonte; decisão do
  Anderson, ainda não tomada.
- Garimpo do grupo Radiologic (28/11/2026): a conversa exportada e o resumo
  por tema estão em referencias/grupo/ (só neste computador). Ler
  garimpo_2026-11-28.md antes de planejar a Fase 0 ou a Fase 2. Dele saíram:
  rota por nó DICOM para os anteriores (PMID 33937854), Resolução CFM nº
  2.454/2026 como peça da Fase 0, e os modelos candidatos da bancada
  (Gemma 4 de 26B e Qwen 3.8 de 27B, nomes a conferir no catálogo).
  A exportação completa é a do celular (extraido_celular/_chat.txt, desde
  05/05/2026); a do WhatsApp Web vem cortada. As fotos do zip não foram
  abertas porque podem conter imagem de exame.
- Requisitos tirados da leitura dos anexos (seção G do garimpo; Sorin et al.,
  Eur Radiol 2026, PMID 42014494), a aplicar a partir da Fase 2: gravar em
  cada resumo e aviso o modelo, a versão do prompt e os documentos usados;
  manter os casos da bancada como conjunto de teste periódico da produção;
  detectar truncamento do contexto; tratar texto de prontuário como dado,
  nunca como instrução ao modelo.
- O gancho do GitHub trata ".env.exemplo" como arquivo de segredo; por isso
  o modelo de configuração se chama ".env.example".
