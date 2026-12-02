# CoffeeChain

Sistema de gestão de fábrica de torrefação e empacotamento de café desenvolvido com Django.

## Requisitos

- Python 3.10+
- Django
- requests

O banco padrão é SQLite (`db.sqlite3`), criado automaticamente pelas migrações. Não é necessário instalar ou iniciar um servidor de banco de dados.

## Instalação

1. Na pasta do projeto, crie e ative o ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instale dependências:

```powershell
pip install -r requirements.txt
```

3. Crie o banco e as tabelas:

```powershell
python manage.py migrate
```

4. Crie um usuário administrador:

```powershell
python manage.py createsuperuser
```

5. Inicie o servidor:

```powershell
python manage.py runserver
```

Por padrão, o arquivo do banco fica em `db.sqlite3` na pasta do projeto. Para usar um caminho persistente no servidor, configure a variável `SQLITE_DB_PATH` com o caminho completo do arquivo SQLite. O diretório precisa existir e permitir escrita pelo processo do Django.

> Em hospedagens com sistema de arquivos temporário, os dados podem ser apagados em reinicializações ou novos deploys. Configure um disco/volume persistente para o arquivo SQLite. O GitHub armazena o código, mas não executa a aplicação Django.

## Funcionalidades

- Autenticação e controle de acesso usando permissões do Django.
- Dashboard com cotação do dólar via AwesomeAPI.
- CRUD de fornecedores, insumos, movimentações e receitas.
- Importação de inspirações de receitas via API SampleAPIs.
- Simulação de produção de lote com verificação de estoque.

## Observações

- O consumo de APIs externas trata exceções de rede para evitar falhas críticas.
- O sistema usa Django ORM e não faz SQL cru.
