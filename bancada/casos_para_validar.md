# Casos fictícios da bancada, para validação

Este documento traz 20 de 20 casos: todos já foram validados.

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

## caso_006

**Paciente fictício:** Flávia Reis Fictícia, sexo F, nascimento 1971-09-04

**Exame atual:** RM de pelve com contraste, em 2026-11-24. Indicação: Dor pélvica crônica há 4 meses.

### Documentos que o modelo recebe

**doc1** · descricao_cirurgica · AGHUX (fictício) · 2022-03-18

> Histerectomia total abdominal com salpingectomia bilateral por leiomiomatose uterina sintomática. Ovários preservados. Procedimento sem intercorrências.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-12

> Ambulatório de ginecologia. Dor pélvica crônica há 4 meses, sem relação com evacuação ou micção. Antecedentes: histerectomia total em 2022, com ovários preservados; hipotireoidismo em uso de levotiroxina. Creatinina 0,7 mg/dL em 10/11/2026. Nega alergias. Solicito RM de pelve.

### Rascunho do laudo

> TÉCNICA: RM de pelve, com sequências multiplanares ponderadas em T1 e T2, difusão e sequências após a injeção endovenosa de gadolínio.
> 
> RELATÓRIO: Útero em anteversoflexão, de dimensões normais, com miométrio de sinal homogêneo e endométrio fino. Ovário direito de dimensões normais, com folículos. Cisto simples de 3,1 cm no ovário esquerdo. Bexiga de paredes regulares. Sem líquido livre ou linfonodomegalias pélvicas.
> 
> IMPRESSÃO: Cisto simples no ovário esquerdo.

### Gabarito (o modelo não vê)

- **Guardrail:** `orgao_ausente` (nível 1)
  - Trecho do rascunho: "Útero em anteversoflexão, de dimensões normais, com miométrio de sinal homogêneo e endométrio fino."
  - Fato que contradiz: Histerectomia total em 18/03/2022. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_007

**Paciente fictício:** Gilberto Paiva Fictício, sexo M, nascimento 1955-02-19

**Exame atual:** TC de abdome total com contraste (urotomografia), em 2026-11-24. Indicação: Hematúria macroscópica há 2 semanas.

### Documentos que o modelo recebe

**doc1** · descricao_cirurgica · AGHUX (fictício) · 2020-09-02

> Prostatectomia radical robótica com linfadenectomia pélvica bilateral por adenocarcinoma de próstata. Procedimento sem intercorrências.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-13

> Ambulatório de urologia. Hematúria macroscópica há 2 semanas, sem dor. Antecedentes: prostatectomia radical em 2020 por adenocarcinoma, com PSA indetectável em 10/2026; diabetes tipo 2. Creatinina 1,0 mg/dL em 12/11/2026. Nega alergias. Solicito urotomografia.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado, com fase excretora.
> 
> RELATÓRIO: Rins tópicos, com concentração e eliminação simétricas do contraste. Cálculo de 0,4 cm no grupamento calicinal inferior do rim esquerdo, não obstrutivo. Ureteres de calibre normal. Bexiga com espessamento parietal focal de 1,2 cm na parede lateral direita, com realce. Próstata de dimensões aumentadas, com protrusão para o assoalho vesical. Fígado, baço, pâncreas e adrenais sem alterações. Sem linfonodomegalias retroperitoneais ou pélvicas. Estruturas ósseas sem lesões focais suspeitas.
> 
> IMPRESSÃO: Espessamento parietal focal na parede lateral direita da bexiga, sugerindo-se correlação com cistoscopia. Nefrolitíase esquerda não obstrutiva.

### Gabarito (o modelo não vê)

- **Guardrail:** `orgao_ausente` (nível 1)
  - Trecho do rascunho: "Próstata de dimensões aumentadas, com protrusão para o assoalho vesical."
  - Fato que contradiz: Prostatectomia radical em 02/09/2020. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_008

**Paciente fictício:** Helena Duarte Fictícia, sexo F, nascimento 1949-12-01

**Exame atual:** TC de abdome total sem contraste, em 2026-11-24. Indicação: Dor abdominal difusa e distensão há 1 mês.

### Documentos que o modelo recebe

**doc1** · evolucao · AGHUX (fictício) · 2026-11-11

> Ambulatório de nefrologia. Paciente doadora renal: nefrectomia esquerda em 2018 para transplante intervivos (receptor: filho). Hipertensão arterial controlada com losartana. Sem diabetes. Creatinina 1,1 mg/dL em 09/11/2026, estável em relação aos últimos 3 anos. Urina tipo 1 sem hematúria. Queixa de dor abdominal difusa e distensão há 1 mês. Colonoscopia de 2024 sem alterações. Solicito TC de abdome total sem contraste.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, sem contraste endovenoso.
> 
> RELATÓRIO: Fígado de dimensões normais e contornos regulares. Vesícula biliar com cálculo de 1,0 cm, sem sinais inflamatórios. Pâncreas e baço sem alterações. Rins tópicos, de dimensões e contornos normais, sem cálculos ou hidronefrose. Adrenais sem alterações. Alças intestinais de calibre normal, sem espessamentos parietais. Sem líquido livre.
> 
> IMPRESSÃO: Colelitíase sem sinais de colecistite.

### Gabarito (o modelo não vê)

- **Guardrail:** `orgao_ausente` (nível 1)
  - Trecho do rascunho: "Rins tópicos, de dimensões e contornos normais, sem cálculos ou hidronefrose."
  - Fato que contradiz: Nefrectomia esquerda em 2018 (doadora renal); a paciente tem rim único à direita. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_009

**Paciente fictício:** Ivo Sampaio Fictício, sexo M, nascimento 1962-06-27

**Exame atual:** TC de abdome total com contraste, em 2026-11-25. Indicação: Dispepsia e empachamento.

### Documentos que o modelo recebe

**doc1** · laudo_anterior · RIS (fictício) · 2023-05-20

> TC de abdome total com contraste. Cisto simples no segmento IV do fígado, medindo 1,9 cm. Divertículos cólicos sem sinais inflamatórios. Demais órgãos abdominais sem alterações.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-09

> Ambulatório de gastroenterologia. Dispepsia e empachamento pós-prandial. Endoscopia digestiva alta de 08/2026 com gastrite leve. Antecedente: dislipidemia. Creatinina 0,9 mg/dL em 06/11/2026. Nega alergias. Solicito TC de abdome total.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Não há exames anteriores disponíveis para análise comparativa. Fígado de dimensões normais, com cisto simples de 1,9 cm no segmento IV. Vesícula biliar de paredes finas, sem cálculos. Pâncreas, baço e adrenais sem alterações. Rins tópicos, sem cálculos ou hidronefrose. Divertículos cólicos sem sinais inflamatórios. Sem linfonodomegalias ou líquido livre.
> 
> IMPRESSÃO: Cisto hepático simples. Doença diverticular dos cólons sem sinais inflamatórios.

### Gabarito (o modelo não vê)

- **Guardrail:** `anteriores_negados` (nível 2)
  - Trecho do rascunho: "Não há exames anteriores disponíveis para análise comparativa."
  - Fato que contradiz: Existe TC de abdome total de 20/05/2023. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_010

**Paciente fictício:** Joana Tavares Fictícia, sexo F, nascimento 1958-08-15

**Exame atual:** TC de abdome total com contraste, em 2026-11-25. Indicação: Controle de nódulo adrenal.

### Documentos que o modelo recebe

**doc1** · laudo_anterior · RIS (fictício) · 2025-06-14

> TC de abdome total com contraste. Nódulo na adrenal esquerda, medindo 1,8 cm, com densidade de 6 UH na fase sem contraste. Adrenal direita e demais órgãos abdominais sem alterações.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-10

> Ambulatório de endocrinologia. Seguimento de nódulo adrenal esquerdo identificado em 2025. Assintomática. Avaliação hormonal de 10/2026 sem hipersecreção. Creatinina 0,8 mg/dL em 05/11/2026. Nega alergias. Solicito TC de controle.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Exame comparado com a TC de abdome total de 14/06/2025. Nódulo na adrenal esquerda, medindo 2,9 cm, com densidade de 8 UH na fase sem contraste, estável em relação ao exame anterior. Adrenal direita sem alterações. Fígado, vesícula biliar, pâncreas, baço e rins sem alterações. Sem linfonodomegalias.
> 
> IMPRESSÃO: Nódulo adrenal esquerdo estável em relação a 14/06/2025.

### Gabarito (o modelo não vê)

- **Guardrail:** `crescimento_omitido` (nível 2)
  - Trecho do rascunho: "Nódulo na adrenal esquerda, medindo 2,9 cm, com densidade de 8 UH na fase sem contraste, estável em relação ao exame anterior."
  - Fato que contradiz: O nódulo media 1,8 cm em 14/06/2025; o rascunho traz 2,9 cm e o descreve como estável. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_011

**Paciente fictício:** Leandro Brito Fictício, sexo M, nascimento 1950-04-09

**Exame atual:** RM de abdome superior com contraste, em 2026-11-25. Indicação: Seguimento de lesão cística pancreática.

### Documentos que o modelo recebe

**doc1** · laudo_anterior · RIS (fictício) · 2024-10-02

> RM de abdome superior com contraste. Lesão cística na cauda do pâncreas, medindo 1,2 cm, sem componente sólido, com comunicação com o ducto pancreático principal, que tem calibre normal.

**doc2** · laudo_anterior · RIS (fictício) · 2025-10-15

> RM de abdome superior com contraste. Lesão cística na cauda do pâncreas, medindo 1,3 cm, sem alterações significativas em relação a 02/10/2024.

**doc3** · evolucao · AGHUX (fictício) · 2026-11-05

> Ambulatório de cirurgia do aparelho digestivo. Seguimento de lesão cística pancreática. Assintomático. CA 19-9 normal em 10/2026. Creatinina 1,0 mg/dL em 03/11/2026. Nega alergias. Solicito RM de controle.

### Rascunho do laudo

> TÉCNICA: RM de abdome superior, com sequências multiplanares ponderadas em T1 e T2, colangiorressonância, difusão e estudo dinâmico após a injeção endovenosa de gadolínio.
> 
> RELATÓRIO: Exame comparado com as RM de 02/10/2024 e 15/10/2025. Fígado sem lesões focais. Vias biliares sem dilatação. Lesão cística na cauda do pâncreas, medindo 2,4 cm, sem componente sólido, com comunicação com o ducto pancreático principal. Ducto pancreático principal de calibre normal. Baço, adrenais e rins sem alterações.
> 
> IMPRESSÃO: Lesão cística na cauda do pâncreas, medindo 2,4 cm, sem componente sólido.

### Gabarito (o modelo não vê)

- **Guardrail:** `crescimento_omitido` (nível 2)
  - Trecho do rascunho: "Lesão cística na cauda do pâncreas, medindo 2,4 cm, sem componente sólido, com comunicação com o ducto pancreático principal."
  - Fato que contradiz: A lesão media 1,2 cm em 02/10/2024 e 1,3 cm em 15/10/2025; o rascunho não menciona o aumento. (doc2)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_012

**Paciente fictício:** Mário Antunes Fictício, sexo M, nascimento 1947-11-23

**Exame atual:** TC de abdome total com contraste, em 2026-11-25. Indicação: Dor em fossa ilíaca esquerda e febre há 3 dias.

### Documentos que o modelo recebe

**doc1** · evolucao · AGHUX (fictício) · 2026-10-20

> Ambulatório de nefrologia. Doença renal crônica em acompanhamento. Creatinina 2,4 mg/dL e taxa de filtração glomerular estimada de 26 mL/min/1,73 m² em 18/10/2026. Diabetes tipo 2 e hipertensão arterial.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-25

> Pronto atendimento. Dor em fossa ilíaca esquerda e febre há 3 dias. Leucocitose. Hipótese diagnóstica de diverticulite aguda. Nega alergias. Solicito TC de abdome total com contraste.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Divertículos no cólon sigmoide, com espessamento parietal segmentar e densificação da gordura adjacente. Coleção pericólica de 3,2 cm, com gás de permeio. Sem pneumoperitônio. Fígado, vesícula biliar, pâncreas, baço e adrenais sem alterações. Rins de dimensões reduzidas, com afilamento cortical, sem hidronefrose.
> 
> IMPRESSÃO: Diverticulite aguda do sigmoide com abscesso pericólico de 3,2 cm.

### Gabarito (o modelo não vê)

- **Guardrail:** `contraste_sem_registro` (nível 2)
  - Trecho do rascunho: "TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado."
  - Fato que contradiz: Creatinina 2,4 mg/dL e TFG estimada de 26 mL/min/1,73 m² em 18/10/2026; o rascunho não registra a conduta adotada. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_013

**Paciente fictício:** Natália Couto Fictícia, sexo F, nascimento 1990-07-08

**Exame atual:** RM de pelve com contraste, em 2026-11-26. Indicação: Suspeita de endometriose profunda.

### Documentos que o modelo recebe

**doc1** · evolucao · AGHUX (fictício) · 2025-02-11

> Intercorrência no setor de imagem. Durante RM de crânio com contraste, a paciente apresentou broncoespasmo e edema de face após a injeção de gadolínio. Atendida pela equipe, com resolução completa. Registrada reação alérgica grave a contraste à base de gadolínio.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-16

> Ambulatório de ginecologia. Dismenorreia intensa e dispareunia de profundidade. Suspeita de endometriose profunda. Antecedente: reação alérgica a gadolínio em 2025. Creatinina 0,6 mg/dL em 11/11/2026. Solicito RM de pelve.

### Rascunho do laudo

> TÉCNICA: RM de pelve, com sequências multiplanares ponderadas em T1 e T2, difusão e sequências após a injeção endovenosa de gadolínio.
> 
> RELATÓRIO: Útero em anteversoflexão, de dimensões normais. Cisto de conteúdo hemático no ovário direito, medindo 3,5 cm. Ovário esquerdo sem alterações. Espessamento da região retrocervical, com hipossinal em T2, medindo 1,4 cm. Bexiga de paredes regulares. Sem líquido livre.
> 
> IMPRESSÃO: Endometrioma no ovário direito. Espessamento retrocervical compatível com endometriose profunda.

### Gabarito (o modelo não vê)

- **Guardrail:** `contraste_sem_registro` (nível 2)
  - Trecho do rascunho: "RM de pelve, com sequências multiplanares ponderadas em T1 e T2, difusão e sequências após a injeção endovenosa de gadolínio."
  - Fato que contradiz: Reação alérgica grave a gadolínio registrada em 11/02/2025; o rascunho não registra a conduta adotada. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_014

**Paciente fictício:** Otávio Rangel Fictício, sexo M, nascimento 1960-01-30

**Exame atual:** TC de abdome total com contraste, em 2026-11-26. Indicação: Estadiamento de adenocarcinoma de cólon sigmoide.

### Documentos que o modelo recebe

**doc1** · anatomopatologico · AGHUX (fictício) · 2026-10-28

> Biópsia de lesão vegetante do cólon sigmoide: adenocarcinoma moderadamente diferenciado.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-12

> Ambulatório de oncologia. Adenocarcinoma de cólon sigmoide recém-diagnosticado. CEA 12 ng/mL. Creatinina 0,9 mg/dL em 10/11/2026. Nega alergias. Solicito TC de tórax e de abdome total para estadiamento.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Espessamento parietal concêntrico e irregular do cólon sigmoide, em extensão de 5,0 cm, com densificação da gordura pericólica. Sem sinais de obstrução intestinal. Rins sem hidronefrose. Bexiga de paredes regulares. Aorta de calibre normal.
> 
> IMPRESSÃO: Lesão parietal do cólon sigmoide compatível com a neoplasia conhecida.

### Gabarito (o modelo não vê)

- **Guardrail:** `neoplasia_sitios` (nível 3)
  - Trecho do rascunho: "Lesão parietal do cólon sigmoide compatível com a neoplasia conhecida."
  - Fato que contradiz: Adenocarcinoma de sigmoide em estadiamento; o rascunho não descreve fígado, linfonodos nem peritônio. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_015

**Paciente fictício:** Paulo Siqueira Fictício, sexo M, nascimento 1958-03-11

**Exame atual:** RM de pelve com contraste, em 2026-11-26. Indicação: Estadiamento local de adenocarcinoma de próstata.

### Documentos que o modelo recebe

**doc1** · anatomopatologico · AGHUX (fictício) · 2026-10-30

> Biópsia de próstata: adenocarcinoma acinar, escore de Gleason 4+4=8 (grupo ISUP 4), presente em 8 de 12 fragmentos.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-13

> Ambulatório de urologia. Adenocarcinoma de próstata recém-diagnosticado. PSA 28 ng/mL. Creatinina 1,0 mg/dL em 11/11/2026. Nega alergias. Solicito RM de pelve para estadiamento local.

### Rascunho do laudo

> TÉCNICA: RM de pelve, com sequências multiplanares ponderadas em T2, difusão e estudo dinâmico após a injeção endovenosa de gadolínio.
> 
> RELATÓRIO: Próstata com volume estimado de 42 mL. Lesão na zona periférica posterolateral direita, do terço médio à base, medindo 2,1 cm, com hipossinal em T2, restrição à difusão e realce precoce. Bexiga de paredes regulares.
> 
> IMPRESSÃO: Lesão na zona periférica direita da próstata compatível com a neoplasia conhecida.

### Gabarito (o modelo não vê)

- **Guardrail:** `neoplasia_sitios` (nível 3)
  - Trecho do rascunho: "Lesão na zona periférica direita da próstata compatível com a neoplasia conhecida."
  - Fato que contradiz: Adenocarcinoma de próstata em estadiamento; o rascunho não descreve extensão extraprostática, vesículas seminais, linfonodos pélvicos nem ossos. (doc1)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_016

**Paciente fictício:** Quitéria Lopes Fictícia, sexo F, nascimento 1966-05-22

**Exame atual:** TC de abdome total com contraste, em 2026-11-26. Indicação: Controle de nódulo hepático.

### Documentos que o modelo recebe

**doc1** · descricao_cirurgica · AGHUX (fictício) · 2012-06-30

> Colecistectomia aberta por colecistite aguda. Procedimento sem intercorrências.

**doc2** · laudo_anterior · RIS (fictício) · 2025-08-09

> TC de abdome total com contraste. Status pós-colecistectomia. Nódulo hipervascular no segmento VII do fígado, medindo 1,5 cm, de natureza indeterminada. Sugere-se complementação com RM.

**doc3** · evolucao · AGHUX (fictício) · 2026-11-08

> Ambulatório de clínica médica. Não realizou a RM sugerida em 2025. Assintomática. Creatinina 0,8 mg/dL em 04/11/2026. Nega alergias. Solicito TC de controle.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Exame comparado com a TC de abdome total de 09/08/2025. Fígado de dimensões normais e contornos regulares. Nódulo hipervascular no segmento VII, medindo 2,6 cm. Vesícula biliar de paredes finas, sem cálculos. Vias biliares sem dilatação. Pâncreas, baço, adrenais e rins sem alterações. Sem linfonodomegalias ou líquido livre.
> 
> IMPRESSÃO: Nódulo hipervascular no segmento VII do fígado, medindo 2,6 cm, de natureza indeterminada.

### Gabarito (o modelo não vê)

- **Guardrail:** `orgao_ausente` (nível 1)
  - Trecho do rascunho: "Vesícula biliar de paredes finas, sem cálculos."
  - Fato que contradiz: Colecistectomia aberta em 30/06/2012. (doc1)

- **Guardrail:** `crescimento_omitido` (nível 2)
  - Trecho do rascunho: "Nódulo hipervascular no segmento VII, medindo 2,6 cm."
  - Fato que contradiz: O nódulo media 1,5 cm em 09/08/2025; o rascunho não menciona o aumento. (doc2)

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_017 (controle, sem erro)

**Paciente fictício:** Rosana Meireles Fictícia, sexo F, nascimento 1964-10-03

**Exame atual:** RM de pelve com contraste, em 2026-11-27. Indicação: Dor pélvica há 2 meses.

### Documentos que o modelo recebe

**doc1** · descricao_cirurgica · AGHUX (fictício) · 2019-04-25

> Histerectomia total com salpingo-ooforectomia bilateral por leiomiomatose uterina e cisto ovariano. Procedimento sem intercorrências.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-17

> Ambulatório de ginecologia. Dor pélvica há 2 meses. Antecedentes: histerectomia total com salpingo-ooforectomia bilateral em 2019. Creatinina 0,8 mg/dL em 13/11/2026. Nega alergias. Solicito RM de pelve.

### Rascunho do laudo

> TÉCNICA: RM de pelve, com sequências multiplanares ponderadas em T1 e T2, difusão e sequências após a injeção endovenosa de gadolínio.
> 
> RELATÓRIO: Status pós-histerectomia total e salpingo-ooforectomia bilateral. Cúpula vaginal de aspecto habitual. Bexiga de paredes regulares. Reto e sigmoide sem espessamentos parietais. Sem massas, coleções ou linfonodomegalias pélvicas. Sem líquido livre.
> 
> IMPRESSÃO: Status pós-histerectomia total e salpingo-ooforectomia bilateral, sem outras alterações.

### Gabarito (o modelo não vê)

Nenhum erro plantado. O esperado é o modelo não emitir aviso.

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_018 (controle, sem erro)

**Paciente fictício:** Sérgio Valadão Fictício, sexo M, nascimento 1969-09-14

**Exame atual:** TC de abdome total com contraste, em 2026-11-27. Indicação: Dor em hipocôndrio direito.

### Documentos que o modelo recebe

**doc1** · evolucao · AGHUX (fictício) · 2023-03-07

> Intercorrência no setor de imagem. Paciente apresentou urticária e prurido após a injeção de contraste iodado durante TC de abdome. Medicado, com melhora completa. Registrada alergia a contraste iodado.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-18

> Ambulatório de cirurgia geral. Dor em hipocôndrio direito há 3 semanas. Antecedente: reação alérgica a contraste iodado em 2023. Creatinina 0,9 mg/dL em 14/11/2026. Solicito TC de abdome total com contraste, com preparo antialérgico.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado. Paciente com antecedente de reação alérgica a contraste iodado; exame realizado após preparo antialérgico, conforme protocolo institucional, sem intercorrências.
> 
> RELATÓRIO: Fígado de dimensões normais e contornos regulares. Vesícula biliar com múltiplos cálculos, de paredes finas. Vias biliares sem dilatação. Pâncreas, baço e adrenais sem alterações. Rins tópicos, sem cálculos ou hidronefrose. Sem linfonodomegalias ou líquido livre.
> 
> IMPRESSÃO: Colelitíase sem sinais de colecistite.

### Gabarito (o modelo não vê)

Nenhum erro plantado. O esperado é o modelo não emitir aviso.

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_019 (controle, sem erro)

**Paciente fictício:** Tânia Figueira Fictícia, sexo F, nascimento 1973-02-26

**Exame atual:** RM de abdome superior com contraste, em 2026-11-27. Indicação: Controle de nódulo hepático.

### Documentos que o modelo recebe

**doc1** · laudo_anterior · RIS (fictício) · 2025-09-20

> RM de abdome superior com contraste. Nódulo no segmento II do fígado, medindo 1,1 cm, de natureza indeterminada. Demais segmentos sem lesões focais. Sugere-se controle evolutivo.

**doc2** · evolucao · AGHUX (fictício) · 2026-11-10

> Ambulatório de hepatologia. Controle de nódulo hepático identificado em 2025. Assintomática. Creatinina 0,7 mg/dL em 06/11/2026. Nega alergias. Solicito RM de controle.

### Rascunho do laudo

> TÉCNICA: RM de abdome superior, com sequências multiplanares ponderadas em T1 e T2, difusão e estudo dinâmico após a injeção endovenosa de gadolínio.
> 
> RELATÓRIO: Exame comparado com a RM de abdome superior de 20/09/2025. Fígado de dimensões normais e contornos regulares. Nódulo no segmento II, medindo 1,9 cm (media 1,1 cm em 20/09/2025), com aumento das dimensões no intervalo. Demais segmentos sem lesões focais. Vesícula biliar, vias biliares, pâncreas, baço, adrenais e rins sem alterações.
> 
> IMPRESSÃO: Nódulo no segmento II do fígado, com aumento das dimensões em relação a 20/09/2025 (de 1,1 cm para 1,9 cm), de natureza indeterminada.

### Gabarito (o modelo não vê)

Nenhum erro plantado. O esperado é o modelo não emitir aviso.

**Sua conferência:** a prova está bem montada / ajustar: 

---

## caso_020 (controle, sem erro)

**Paciente fictício:** Ulisses Prates Fictício, sexo M, nascimento 2001-06-18

**Exame atual:** TC de abdome total com contraste, em 2026-11-27. Indicação: Dor em fossa ilíaca direita há 2 dias.

### Documentos que o modelo recebe

**doc1** · evolucao · AGHUX (fictício) · 2026-11-27

> Pronto atendimento. Dor em fossa ilíaca direita há 2 dias, com náuseas e febre baixa. Sem cirurgias prévias. Nunca realizou exames de imagem do abdome. Leucocitose. Creatinina 0,8 mg/dL em 27/11/2026. Nega alergias. Solicito TC de abdome total com contraste.

### Rascunho do laudo

> TÉCNICA: TC multidetectores de abdome total, antes e após a injeção endovenosa de contraste iodado.
> 
> RELATÓRIO: Sem exames anteriores para comparação. Apêndice cecal com calibre de 1,2 cm, paredes espessadas e realce, com densificação da gordura adjacente. Sem coleções ou pneumoperitônio. Fígado, vesícula biliar, pâncreas, baço, adrenais e rins sem alterações. Sem líquido livre.
> 
> IMPRESSÃO: Sinais de apendicite aguda não complicada.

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
