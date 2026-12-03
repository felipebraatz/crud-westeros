
# CRUD Westeros

API REST para cadastro e gerenciamento de personagens e casas do universo de Game of Thrones.

Desenvolvida com Python, FastAPI, SQLModel e SQLite.

## Instalação e execução

Clone o repositório:

```bash
git clone https://github.com/felipebraatz/crud-westeros.git
```

Entre na pasta do projeto:

```bash
cd crud-westeros
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie a aplicação:

```bash
uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

A documentação interativa pode ser acessada em `http://127.0.0.1:8000/docs`.

## Endpoints

### Personagens

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/personagens` | Cadastra um personagem |
| GET | `/personagens` | Lista os personagens |
| GET | `/personagens/{id}` | Busca um personagem pelo ID |
| PUT | `/personagens/{id}` | Atualiza um personagem |
| DELETE | `/personagens/{id}` | Exclui um personagem |

A listagem de personagens aceita os parâmetros `limit` e `offset` para paginação.

### Casas

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/casas` | Cadastra uma casa |
| GET | `/casas` | Lista as casas |
| GET | `/casas/{id}` | Busca uma casa pelo ID |

Os personagens podem ser associados a uma casa por meio do campo `casa_id`.

## Demonstração

As imagens abaixo mostram as rotas disponíveis e exemplos de requisições realizadas pela documentação interativa do FastAPI.

### Visão geral

![Visão geral das rotas](screenshots/geral.png)

### Personagens

**Cadastro**

![Cadastrar personagem](screenshots/cadastrar-personagens.png)

**Listagem**

![Listar personagens](screenshots/listar-personagens.png)

**Busca por ID**

![Buscar personagem por ID](screenshots/listar-personagem-id.png)

**Atualização**

![Atualizar personagem](screenshots/atualizar-personagem.png)

**Exclusão**

![Excluir personagem](screenshots/deletar-personagem.png)

### Casas

**Cadastro**

![Cadastrar casa](screenshots/cadastrar-casas.png)

**Listagem**

![Listar casas](screenshots/listar-casas.png)

**Busca por ID**

![Buscar casa por ID](screenshots/listar-casa-id.png)

## Testes

Os testes automatizados foram desenvolvidos com Pytest.

Para executá-los:

```bash
pytest
```
