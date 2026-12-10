# Atividade prática — Criando e consumindo API

Projeto desenvolvido conforme o enunciado: API de produtos com Python, Flask e SQLite, incluindo cadastro, listagem, alteração e exclusão. Uma página HTML consome as rotas da API.

## 1. Requisitos
- Python 3.10 ou superior
- pip

## 2. Instalação
No terminal, dentro da pasta do projeto:

```bash
python -m venv venv
```

Ative o ambiente virtual:

Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```

Windows CMD:
```cmd
venv\Scripts\activate.bat
```

Instale as dependências:
```bash
pip install -r requirements.txt
```

## 3. Execução
```bash
python app.py
```

Acesse no navegador: http://127.0.0.1:5000

O banco `database/db-produtos.db` e a tabela `produtos` são criados automaticamente na primeira execução.

## 4. Rotas da API

| Método | Rota | Função |
|---|---|---|
| POST | `/produtos` | Cadastrar produto |
| GET | `/produtos` | Listar todos os produtos |
| GET | `/produtos/1` | Consultar produto pelo ID |
| PUT | `/produtos/1` | Alterar produto |
| DELETE | `/produtos/1` | Excluir produto |

### Exemplo de JSON para cadastro/alteração
```json
{
  "descricao": "Teclado USB",
  "precocompra": 45.90,
  "precovenda": 69.90
}
```

A data de criação é preenchida automaticamente pelo servidor. O identificador é autoincrementado.

## 5. Testes
A página inicial permite cadastrar, listar, editar e excluir produtos. Também é possível testar as rotas pelo Postman ou Insomnia, enviando JSON no corpo das requisições POST e PUT.

## 6. Estrutura
```text
atividade_api_produtos/
├── app.py
├── requirements.txt
├── README.md
├── database/             # criado automaticamente
└── templates/
    └── index.html
```
