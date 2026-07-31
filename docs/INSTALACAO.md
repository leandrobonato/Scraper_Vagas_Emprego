# Guia de Instalação

## Pré-requisitos

- Python 3.10 ou superior
- Google Chrome instalado (o ChromeDriver é baixado automaticamente pelo `webdriver-manager`)
- Windows, Linux ou macOS

## Passo a passo

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd Scraper_Vagas_Emprego
```

### 2. Criar e ativar um ambiente virtual

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

Para uso normal:
```bash
pip install -r requirements.txt
```

Para desenvolvimento (inclui `pytest`):
```bash
pip install -r requirements-dev.txt
```

### 4. (Opcional) Instalar o pacote em modo editável

Permite importar `scraper_vagas` de qualquer lugar dentro do ambiente virtual:
```bash
pip install -e .
```

### 5. Testar a instalação

```bash
python main.py --help
```

Se a lista de parâmetros for exibida, a instalação está correta.

### 6. Rodar os testes automatizados

```bash
pytest -v
```

## Solução de problemas

| Problema | Causa provável | Solução |
|---|---|---|
| `WebDriverException: unknown error: cannot find Chrome binary` | Google Chrome não instalado ou não encontrado no PATH | Instalar o Google Chrome |
| Nenhuma vaga retornada | Estrutura HTML do site mudou, ou bloqueio anti-bot | Rodar com `--sem-headless` para inspecionar visualmente; verificar `logs/` |
| `TimeoutException` recorrente | Conexão lenta ou bloqueio temporário do site | Aumentar `timeout` em `SeleniumConfig` (`scraper_vagas/config.py`) |
| Caracteres acentuados incorretos no console (Windows) | Codepage do terminal | Sem impacto funcional; a planilha Excel é salva corretamente em UTF-8/xlsx |
