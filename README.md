# Indicadores do Banco Central

Pipeline ELT: API SGS -> Python -> DuckDB -> dbt.

## Como executar

```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# Linux/macOS:          source .venv/bin/activate
pip install -r requirements.txt
python extract.py
dbt build
```

Execute os comandos na raiz do projeto.
