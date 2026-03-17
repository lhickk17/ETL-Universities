# ETL Universities

Pipeline ETL desenvolvido em Python que extrai dados de universidades de diferentes países a partir da [Universities API](http://universities.hipolabs.com), e os persiste em um banco de dados SQLite local.

## Integrantes do Grupo

- Luiz Henrique Cavalcanti de Freitas

## Estrutura do Projeto

```
ETL-Universities/
├── src/
│   ├── __init__.py     # Expõe as classes Extract e Load
│   ├── extract.py      # Classe responsável pela extração dos dados da API
│   └── load.py         # Classe responsável pela carga no banco de dados
├── main.py             # Ponto de entrada do projeto
├── requirements.txt    # Dependências do projeto
└── README.md
```

## Tecnologias Utilizadas

- Python 3.12+
- [requests](https://pypi.org/project/requests/) — consumo da API REST
- sqlite3 (biblioteca padrão) — persistência dos dados
- [black](https://pypi.org/project/black/) — formatação e padronização do código

## Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/ETL-Universities.git
cd ETL-Universities
```

### 2. Crie e ative o ambiente virtual

```bash
# Linux / macOS
python -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute o projeto

```bash
python main.py
```

O arquivo `universities.db` será criado no diretório raiz com uma tabela para cada país processado.

## Como Adicionar Novos Países

No arquivo `main.py`, adicione o nome do país (em inglês) à lista `countries`:

```python
countries = ["Brazil", "France", "Germany", "Japan"]
```

## Formatação do Código

O projeto utiliza o **Black** para garantir padronização. Para formatar todos os arquivos:

```bash
black .
```

## Observação

Não suba a pasta do ambiente virtual (`.venv`) para o repositório. O arquivo `.gitignore` já está configurado para ignorá-la.
