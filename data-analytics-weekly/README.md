# Data & Analytics Weekly

Newsletter semanal sobre engenharia de dados, Databricks, IA e agentes, produtos de dados, data science, open source e eventos. Cada edição é uma página HTML única: abre offline, funciona no celular e não depende de nenhum recurso externo.

## Estrutura

```
data-analytics-weekly/
├── index.html          # lista de edições (gerada por build_index.py)
├── build_index.py      # gera o index.html a partir das pastas AAAA-MM-DD
├── build_fontes.py     # gera fontes/index.html a partir de fontes/fontes.csv
├── fontes/
│   ├── fontes.csv      # catálogo de fontes (nome, tipo, porte, tema, idioma, url)
│   ├── make_catalog.py # lista-fonte que gera o fontes.csv
│   └── index.html      # página do catálogo, com busca e filtros
├── AAAA-MM-DD/
│   └── index.html      # uma edição
└── guardrail/
    ├── check.py        # bloqueia publicação com informação interna
    └── terms.sha256    # termos bloqueados, guardados só como hash
```

## Publicar uma nova edição

1. Crie a pasta `AAAA-MM-DD/` com o `index.html` da edição.
2. Rode o guardrail: `python data-analytics-weekly/guardrail/check.py`
3. Gere o índice: `python data-analytics-weekly/build_index.py`
   (se mudou o catálogo: `python data-analytics-weekly/fontes/make_catalog.py data-analytics-weekly/fontes/fontes.csv` e `python data-analytics-weekly/build_fontes.py`)
4. Faça o commit e o push. O workflow `data-analytics-weekly-guardrail` roda o mesmo check e falha se encontrar algo.

## Catálogo de fontes

`fontes/` reúne as fontes varridas toda semana: portais grandes e médios, imprensa especializada em dados e IA, varejo, sites brasileiros, newsletters, agregadores, blogs oficiais, podcasts, canais de YouTube e tags de vídeo. O ranking "Mais citadas da semana" conta veículos distintos dentro desse catálogo; blogs oficiais e press releases não contam como repercussão.

## Guardrail: nada de informação interna

Este repositório é público. Antes de publicar, toda edição passa por duas verificações:

- **Termos privados:** nomes de empresa, sistemas, esquemas e tabelas internas. A lista fica em `terms.sha256` só como hash SHA-256, então quem lê o repositório não descobre o que está bloqueado. Para incluir um termo: `python guardrail/check.py --add "termo"`.
- **Padrões genéricos:** links privados (Claude, SharePoint, Teams), e-mails, IPs e hosts internos, marcações de sigilo, nomes no formato de esquema de data warehouse (`db_`, `dw_`, `tb_`...) e tokens ou chaves de API.

Regras de conteúdo para quem escreve:

- Exemplos de código usam nomes genéricos (`vendas.fato_venda`), nunca tabelas reais.
- Nenhum número, meta, regra de cálculo ou projeto da empresa.
- Nenhum link para documentos internos.

Para checar também antes de cada commit local:

```
printf '#!/bin/sh\npython data-analytics-weekly/guardrail/check.py\n' > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
