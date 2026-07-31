# 🔎 Scraper de Vagas de Emprego

Automação em Python que pesquisa vagas de emprego no **LinkedIn** e no **Indeed** a partir de uma *skill* informada pelo usuário, aplica filtros de **cidade**, **salário** e **nível de senioridade**, e consolida tudo em uma **planilha Excel** formatada e sempre atualizada — sem duplicar vagas já coletadas.

Projeto desenvolvido como estudo de automação web e engenharia de dados aplicada a um problema real: acompanhar o mercado de trabalho para uma stack técnica específica sem precisar navegar manualmente por dezenas de páginas de resultados.

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="Selenium" src="https://img.shields.io/badge/Selenium-4.x-43B02A?logo=selenium&logoColor=white">
  <img alt="Pandas" src="https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white">
  <img alt="OpenPyXL" src="https://img.shields.io/badge/OpenPyXL-3.x-217346?logo=microsoftexcel&logoColor=white">
  <img alt="Tests" src="https://img.shields.io/badge/tests-23%20passing-brightgreen">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
</p>

---

## ✨ Funcionalidades

- **Busca multi-fonte** — coleta vagas simultaneamente no LinkedIn e no Indeed a partir de uma única skill/cargo pesquisado.
- **Filtros configuráveis** — por cidade, salário mínimo, nível (estágio, júnior, pleno, sênior, especialista, gerente) e modalidade remota.
- **Planilha sempre atualizada** — cada execução funde os novos resultados com a planilha existente, removendo duplicatas pelo link da vaga.
- **Excel formatado** — cabeçalho estilizado, colunas dimensionadas, tabela nativa do Excel com filtros automáticos e congelamento de painel.
- **Anti-bloqueio básico** — user-agent customizado, espera humanizada entre requisições e supressão de flags de automação do Selenium.
- **Logs estruturados** — cada execução gera log em arquivo e console, facilitando auditoria e depuração.
- **Cobertura de testes** — regras de negócio (filtros, parsing de salário, exportação) cobertas por testes automatizados com `pytest`.

## 🖥️ Como funciona

```
                     ┌─────────────────┐
   --skill "Python"  │   main.py (CLI)  │
   --cidade          │  parseia filtros │
   --nivel           └────────┬─────────┘
   --salario-minimo           │
                       ┌───────┴────────┐
                       ▼                ▼
              ┌─────────────┐   ┌─────────────┐
              │  LinkedIn   │   │   Indeed    │
              │  Scraper    │   │   Scraper   │
              │ (Selenium)  │   │ (Selenium)  │
              └──────┬──────┘   └──────┬──────┘
                     │                 │
                     └────────┬────────┘
                              ▼
                     ┌──────────────────┐
                     │ Filtros de nível  │
                     │  e salário        │
                     └────────┬──────────┘
                              ▼
                 ┌─────────────────────────┐
                 │  Excel Export (Pandas +  │
                 │  OpenPyXL) — merge e      │
                 │  remoção de duplicatas    │
                 └────────────┬──────────────┘
                              ▼
                  data/vagas_emprego.xlsx
```

## 🚀 Instalação

```bash
git clone <url-do-repositorio>
cd Scraper_Vagas_Emprego

python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/Mac

pip install -r requirements.txt
```

> O projeto usa `webdriver-manager`, que baixa automaticamente a versão correta do ChromeDriver — não é necessário instalar o driver manualmente, apenas ter o Google Chrome instalado.

## ▶️ Uso

```bash
python main.py --skill "Python" --cidade "São Paulo" --nivel pleno --salario-minimo 5000
```

### Parâmetros disponíveis

| Parâmetro           | Obrigatório | Descrição                                                                 |
|----------------------|:-----------:|-----------------------------------------------------------------------------|
| `--skill`            | ✅          | Skill ou cargo pesquisado (ex: `"Python"`, `"Analista de Dados"`)           |
| `--cidade`           |             | Filtra vagas por cidade (ex: `"São Paulo"`, `"Remoto"`)                     |
| `--salario-minimo`   |             | Salário mínimo desejado (vagas sem salário informado não são excluídas)     |
| `--nivel`            |             | `estagio`, `junior`, `pleno`, `senior`, `especialista` ou `gerente`         |
| `--remoto`           |             | Filtra apenas vagas remotas                                                 |
| `--fontes`           |             | Fontes de busca: `linkedin`, `indeed` ou ambas (padrão: ambas)              |
| `--paginas`          |             | Número máximo de páginas por fonte (padrão: `3`)                            |
| `--saida`            |             | Caminho do Excel de saída (padrão: `data/vagas_emprego.xlsx`)               |
| `--substituir`       |             | Substitui a planilha em vez de mesclar com o conteúdo existente             |
| `--sem-headless`     |             | Executa com o navegador visível (útil para depuração)                       |

### Exemplos

```bash
# Vagas remotas de Analista de Dados, nível júnior
python main.py --skill "Analista de Dados" --remoto --nivel junior

# Buscar somente no Indeed, com salário mínimo de R$ 8.000
python main.py --skill "Engenheiro de Dados" --fontes indeed --salario-minimo 8000

# Depurar visualmente a navegação
python main.py --skill "DevOps" --sem-headless
```

O resultado é salvo em **`data/vagas_emprego.xlsx`**, com colunas: Título, Empresa, Cidade, Nível, Salário, Fonte, Data de Publicação, Link, Descrição e Data de Coleta.

## 🧱 Stack técnica

| Camada                  | Tecnologia                        |
|---------------------------|--------------------------------------|
| Automação de navegador    | `Selenium` + `webdriver-manager`     |
| Manipulação de dados      | `Pandas`                             |
| Geração de planilha       | `OpenPyXL`                           |
| CLI                       | `argparse`                           |
| Testes                    | `pytest`                             |

## 🗂️ Estrutura do projeto

```
Scraper_Vagas_Emprego/
├── main.py                        # Ponto de entrada (CLI)
├── scraper_vagas/
│   ├── config.py                  # Configurações e filtros de busca
│   ├── models.py                  # Modelo de dados da Vaga
│   ├── scrapers/
│   │   ├── base_scraper.py        # Interface comum dos scrapers
│   │   ├── linkedin_scraper.py    # Scraper do LinkedIn
│   │   └── indeed_scraper.py      # Scraper do Indeed
│   └── utils/
│       ├── browser.py             # Configuração do WebDriver
│       ├── excel_export.py        # Exportação/merge para Excel
│       ├── filtros.py             # Parsing de salário e nível
│       └── logger.py              # Logging estruturado
├── tests/                         # Testes automatizados (pytest)
├── docs/                          # Documentação técnica detalhada
├── data/                          # Planilhas geradas (git-ignored)
└── logs/                          # Logs de execução (git-ignored)
```

## 🧪 Testes

```bash
pip install -r requirements-dev.txt
pytest -v
```

23 testes cobrindo parsing de salário, identificação de nível, modelo de dados e exportação/merge da planilha Excel.

## ⚠️ Aviso legal

Este projeto foi desenvolvido para fins educacionais e de portfólio, demonstrando técnicas de web scraping, automação e engenharia de dados. O uso deve respeitar os Termos de Serviço do LinkedIn e do Indeed, bem como a legislação de proteção de dados aplicável (LGPD/GDPR). Sites de terceiros alteram sua estrutura HTML com frequência — os seletores usados podem exigir manutenção periódica.

## 📄 Licença

Distribuído sob a licença MIT. Veja mais detalhes em [`docs/`](docs/).
