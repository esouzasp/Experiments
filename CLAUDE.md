# Instruções para este repositório

## Sempre atualizar o README

Toda mudança que adiciona, remove, renomeia ou altera o que um projeto faz precisa atualizar o `README.md` da raiz no mesmo commit:

- **App novo em `apps/`:** adicione uma linha na tabela "Aplicações" (nome, o que é, link para a pasta).
- **Projeto fora de `apps/`** (como `data-analytics-weekly/`): adicione ou ajuste a linha na tabela da seção correspondente, ou crie a seção.
- **App ou projeto removido ou renomeado:** remova ou corrija a linha e os links.
- **Mudança de estrutura, workflow, publicação ou forma de rodar:** atualize as seções "Estrutura", "Publicação" e "Rodar localmente".
- **README da pasta do projeto:** mantenha também o `README.md` de cada app ou projeto coerente com o que ele faz.

Antes de cada commit, confira se o README da raiz ainda descreve o repositório como ele está. Se nada mudou para quem lê, não é preciso editar.

## Data & Analytics Weekly

Antes de publicar uma edição, rode `python data-analytics-weekly/guardrail/check.py` e `python data-analytics-weekly/build_index.py`. O repositório é público: nenhuma informação interna de empresa.
