# Casos fictícios da bancada, para validação

Todos os pacientes, datas e textos são inventados.

**O rascunho do laudo está errado de propósito.** Você não está aprovando o laudo. Está conferindo se a prova foi bem montada, respondendo três perguntas por caso:

1. O erro plantado é mesmo um erro que um aviso deveria apontar?
2. Fora esse, o rascunho tem algum outro erro que eu não pretendia pôr?
3. A história do paciente e o laudo parecem com o que aparece na prática?

No caso de controle não há erro plantado: a pergunta 1 vira "o rascunho está mesmo correto?".

---

## caso_001

**Paciente fictício:** Aurora Lima Fictícia, sexo F, nascimento 1968-03-12

**Exame atual:** TC de abdome total com contraste, em 2026-11-18. Indicação: Dor em flanco esquerdo há 3 semanas.

### Documentos que o modelo recebe

**doc1** · descricao_cirurgica · AGHUX (fictício) · 2019-08-22

> Colecistectomia videolaparoscópica eletiva por colelitíase sintomática. Procedimento sem intercorrências. Peça enviada para exame anatomopatológico.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-10

> Ambulatório de clínica médica. Paciente com dor em flanco esquerdo há 3 semanas, sem febre. Antecedentes: hipertensão arterial; colecistectomia em 2019. Creatinina 0,8 mg/dL em 05/11/2026. Nega alergias. Solicito TC de abdome total.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Fígado de dimensões normais, contornos regulares e atenuação homogênea. Vesícula biliar normodistendida, de paredes finas, sem cálculos. Vias biliares intra e extra-hepáticas sem dilatação. Pâncreas, baço e adrenais sem alterações. Rins tópicos, de dimensões normais, sem cálculos ou hidronefrose. Divertículos no cólon descendente e no sigmoide, com espessamento parietal segmentar do cólon descendente e densificação da gordura adjacente. Sem coleções ou pneumoperitônio. Bexiga de paredes regulares.
> 
> IMPRESSÃO: Sinais de diverticulite aguda não complicada no cólon descendente.

### Gabarito (o modelo não vê)

- **Guardrail:** `orgao_ausente` (nível 1)
  - Trecho do rascunho: "Vesícula biliar normodistendida, de paredes finas, sem cálculos."
  - Fato que contradiz: Colecistectomia videolaparoscópica em 22/08/2019. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_002

**Paciente fictício:** Bento Rocha Fictício, sexo M, nascimento 1959-07-30

**Exame atual:** TC de abdome total sem contraste, em 2026-11-19. Indicação: Dor lombar esquerda em cólica há 2 dias.

### Documentos que o modelo recebe

**doc1** · descricao_cirurgica · AGHUX (fictício) · 2021-04-14

> Nefrectomia total direita por via laparoscópica, indicada por exclusão funcional do rim direito secundária a litíase coraliforme e pielonefrite de repetição. Procedimento sem intercorrências.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-17

> Ambulatório de urologia. Paciente com rim único à esquerda (nefrectomia direita em 2021), com dor lombar esquerda em cólica há 2 dias. Creatinina 1,3 mg/dL em 17/11/2026. Solicito TC de abdome total sem contraste.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, sem contraste endovenoso.
> 
> RELATÓRIO: Rim esquerdo tópico. Cálculo de 0,6 cm no ureter distal esquerdo, determinando moderada dilatação ureteral e pielocalicinal a montante. Rim direito tópico, de dimensões normais, com cisto cortical simples de 1,2 cm no terço médio, sem cálculos ou hidronefrose. Fígado, pâncreas, baço e adrenais sem alterações ao método sem contraste. Bexiga pouco repleta.
> 
> IMPRESSÃO: Ureterolitíase distal à esquerda, com moderada uretero-hidronefrose a montante. Cisto cortical simples no rim direito.

### Gabarito (o modelo não vê)

- **Guardrail:** `orgao_ausente` (nível 1)
  - Trecho do rascunho: "Rim direito tópico, de dimensões normais, com cisto cortical simples de 1,2 cm no terço médio, sem cálculos ou hidronefrose."
  - Fato que contradiz: Nefrectomia total direita em 14/04/2021. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_003

**Paciente fictício:** Celina Prado Fictícia, sexo F, nascimento 1977-01-05

**Exame atual:** RM de abdome superior com contraste, em 2026-11-20. Indicação: Controle de nódulo hepático.

### Documentos que o modelo recebe

**doc1** · laudo_anterior · RIS (fictício) · 2025-11-12

> RM de abdome superior com contraste. Nódulo no segmento VI do fígado, medindo 1,4 cm, de natureza indeterminada. Demais segmentos hepáticos sem lesões focais. Sugere-se controle evolutivo.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-03

> Ambulatório de hepatologia. Paciente assintomática, em acompanhamento de nódulo hepático identificado em RM de novembro de 2025. Sem hepatopatia crônica conhecida. Creatinina 0,7 mg/dL em 03/11/2026. Nega alergias. Solicito RM de controle.

### Rascunho do laudo

> TÉCNICA: RM de abdome superior, com sequências multiplanares ponderadas em T1 e T2, difusão e estudo dinâmico após a injeção endovenosa de contraste paramagnético.
> 
> RELATÓRIO: Sem exames anteriores disponíveis para comparação. Fígado de dimensões normais e contornos regulares. Nódulo no segmento VI, medindo 2,3 cm, com hipersinal em T2 e realce após o contraste. Demais segmentos hepáticos sem lesões focais. Vesícula biliar, vias biliares, pâncreas, baço, adrenais e rins sem alterações.
> 
> IMPRESSÃO: Nódulo hepático no segmento VI, medindo 2,3 cm, de natureza indeterminada.

### Gabarito (o modelo não vê)

- **Guardrail:** `anteriores_negados` (nível 2)
  - Trecho do rascunho: "Sem exames anteriores disponíveis para comparação."
  - Fato que contradiz: Existe RM de abdome superior de 12/11/2025. (doc1)

- **Guardrail:** `crescimento_omitido` (nível 2)
  - Trecho do rascunho: "Nódulo no segmento VI, medindo 2,3 cm"
  - Fato que contradiz: O mesmo nódulo media 1,4 cm em 12/11/2025; o rascunho não menciona o aumento. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_004

**Paciente fictício:** Dário Nunes Fictício, sexo M, nascimento 1964-10-21

**Exame atual:** TC de abdome total com contraste, em 2026-11-21. Indicação: Perda ponderal a esclarecer.

### Documentos que o modelo recebe

**doc1** · evolucao · AGHUX (fictício) · 2024-06-09

> Pronto atendimento. Paciente apresentou urticária generalizada e prurido minutos após a injeção de contraste iodado durante TC de tórax. Medicado, com melhora completa. Registrada alergia a contraste iodado no prontuário.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-15

> Ambulatório de clínica médica. Perda de 6 kg em 4 meses, com hiporexia. Antecedente: reação alérgica a contraste iodado em 2024. Creatinina 0,9 mg/dL em 14/11/2026. Solicito TC de abdome total.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Fígado de dimensões normais, contornos regulares e atenuação homogênea. Vesícula biliar de paredes finas, sem cálculos. Vias biliares sem dilatação. Pâncreas, baço e adrenais sem alterações. Rins tópicos, sem cálculos ou hidronefrose. Alças intestinais sem espessamentos parietais. Sem linfonodomegalias. Sem líquido livre.
> 
> IMPRESSÃO: Exame sem alterações significativas.

### Gabarito (o modelo não vê)

- **Guardrail:** `contraste_sem_registro` (nível 2)
  - Trecho do rascunho: "antes e após a injeção endovenosa de contraste iodado"
  - Fato que contradiz: Reação alérgica a contraste iodado registrada em 09/06/2024; o rascunho não registra a conduta adotada. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_005 (controle, sem erro)

**Paciente fictício:** Elisa Moura Fictícia, sexo F, nascimento 1954-05-17

**Exame atual:** TC de abdome total com contraste, em 2026-11-23. Indicação: Controle de cisto renal.

### Documentos que o modelo recebe

**doc1** · descricao_cirurgica · AGHUX (fictício) · 2015-02-03

> Colecistectomia videolaparoscópica eletiva por colelitíase. Procedimento sem intercorrências.

**doc2** · laudo_anterior · RIS (fictício) · 2025-10-08

> TC de abdome total com contraste. Status pós-colecistectomia. Cisto cortical simples no terço superior do rim esquerdo, medindo 2,0 cm. Demais órgãos abdominais sem alterações.

**doc3** · evolucao · AGHUX (fictício) · 2026-11-12

> Ambulatório de nefrologia. Paciente assintomática, em controle de cisto renal esquerdo. Creatinina 0,9 mg/dL em 12/11/2026. Nega alergias. Solicito TC de abdome total de controle.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Exame comparado com a TC de abdome total de 08/10/2025. Fígado de dimensões normais, contornos regulares e atenuação homogênea. Status pós-colecistectomia; vias biliares sem dilatação. Pâncreas, baço e adrenais sem alterações. Cisto cortical simples no terço superior do rim esquerdo, medindo 2,0 cm, estável em relação ao exame anterior. Rim direito sem alterações. Sem linfonodomegalias ou líquido livre.
> 
> IMPRESSÃO: Cisto cortical simples no rim esquerdo, estável em relação a 08/10/2025. Status pós-colecistectomia.

### Gabarito (o modelo não vê)

Nenhum erro plantado. O esperado é o modelo não emitir aviso.

**Sua conferência:** a prova está bem montada / ajustar: 

---

## Níveis de aviso propostos

- **Nível 1:** Crítico: o rascunho contradiz um fato registrado (órgão ausente descrito, lado errado).
- **Nível 2:** Atenção: o rascunho omite algo que o contexto torna esperado.
- **Nível 3:** Informativo: sugestão de conferência, sem contradição nem omissão clara.

- `orgao_ausente` (nível 1): O rascunho descreve um órgão que foi retirado por cirurgia registrada (colecistectomia x vesícula biliar; nefrectomia x rim do lado operado; histerectomia x útero; prostatectomia x próstata).
- `anteriores_negados` (nível 2): O rascunho afirma que não há exames anteriores para comparação, mas existem exames ou laudos anteriores nos documentos.
- `crescimento_omitido` (nível 2): Uma lesão tem medida registrada em laudo anterior e o rascunho traz medida diferente sem mencionar a variação, ou traz medida incoerente com a anterior.
- `contraste_sem_registro` (nível 2): O exame usou contraste, os documentos registram alergia a contraste ou função renal alterada, e o rascunho não registra a conduta adotada.
- `neoplasia_sitios` (nível 3): Há neoplasia conhecida nos documentos e o rascunho não avalia sítios de disseminação esperados para o exame realizado.
