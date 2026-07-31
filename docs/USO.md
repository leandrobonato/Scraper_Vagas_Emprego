# Guia de Uso

## Comando básico

```bash
python main.py --skill "Python"
```

Busca a skill "Python" no LinkedIn e no Indeed (3 páginas por fonte, por padrão) e salva/atualiza `data/vagas_emprego.xlsx`.

## Referência completa de parâmetros

| Parâmetro | Tipo | Padrão | Descrição |
|---|---|---|---|
| `--skill` | texto (obrigatório) | — | Skill ou cargo pesquisado. Aceita frases: `"Analista de Dados"` |
| `--cidade` | texto | nenhum | Filtra por cidade no momento da busca (query enviada ao site) |
| `--salario-minimo` | número | nenhum | Salário mínimo desejado; vagas sem salário informado **não** são descartadas |
| `--nivel` | `estagio`\|`junior`\|`pleno`\|`senior`\|`especialista`\|`gerente` | nenhum | Inferido a partir do título/descrição da vaga |
| `--remoto` | flag | desligado | Filtra apenas vagas remotas (quando suportado pelo site) |
| `--fontes` | `linkedin`, `indeed` (um ou mais) | ambas | Restringe a busca a fontes específicas |
| `--paginas` | número inteiro | `3` | Máximo de páginas de resultado por fonte |
| `--saida` | caminho de arquivo | `data/vagas_emprego.xlsx` | Onde salvar a planilha |
| `--substituir` | flag | desligado | Substitui a planilha em vez de mesclar com o conteúdo já existente |
| `--sem-headless` | flag | desligado | Mostra a janela do navegador durante a execução (depuração) |

## Exemplos de uso

### Buscar vagas júnior remotas
```bash
python main.py --skill "Desenvolvedor Backend" --nivel junior --remoto
```

### Restringir a uma cidade e salário mínimo
```bash
python main.py --skill "Engenheiro de Dados" --cidade "Belo Horizonte" --salario-minimo 6000
```

### Buscar apenas no LinkedIn, em 5 páginas
```bash
python main.py --skill "Product Manager" --fontes linkedin --paginas 5
```

### Gerar uma planilha separada por skill
```bash
python main.py --skill "React" --saida data/vagas_react.xlsx
python main.py --skill "Vue" --saida data/vagas_vue.xlsx
```

### Substituir completamente a planilha (em vez de mesclar)
```bash
python main.py --skill "Python" --substituir
```

## Planilha de saída

A planilha gerada (`Vagas`) contém as colunas:

| Coluna | Descrição |
|---|---|
| Título | Título da vaga |
| Empresa | Nome da empresa |
| Cidade | Localização informada pelo site |
| Nível | Nível inferido (ou "Não informado") |
| Salário | Faixa salarial informada pelo site (ou "Não informado") |
| Fonte | `LinkedIn` ou `Indeed` |
| Data de Publicação | Quando disponível na fonte |
| Link | URL direta para a vaga |
| Descrição | Trecho da descrição (quando disponível) |
| Coletado em | Data/hora em que o registro foi coletado por esta ferramenta |

A cada execução, novas vagas são **mescladas** com as existentes (deduplicadas pelo link), preservando o histórico de coletas anteriores — a menos que `--substituir` seja usado.

## Boas práticas

- Evite `--paginas` muito alto em uma única execução; prefira rodar o comando periodicamente (ex: diariamente) para respeitar os sites e reduzir risco de bloqueio.
- Use `--sem-headless` apenas para depuração local; em uso contínuo, mantenha o modo headless (padrão).
- Os seletores CSS usados nos scrapers podem precisar de ajustes caso o LinkedIn ou o Indeed alterem o layout de suas páginas — veja `scraper_vagas/scrapers/linkedin_scraper.py` e `scraper_vagas/scrapers/indeed_scraper.py`.
