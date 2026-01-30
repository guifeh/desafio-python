# Desafio Backend em FastAPI — API REST Profissional 🚀

Uma API REST construída com foco em produção: autenticação JWT (OAuth2 Password Flow), banco SQLite com SQLModel, e arquitetura em camadas pensada para escalabilidade, clareza e facilidade de avaliação técnica.

**Status:** pronto para desenvolvimento local e apresentação em portfólio.

---

**Por que este projeto existe?**

Este projeto foi criado para servir como uma referência técnica clara e objetiva de como projetar uma API backend profissional usando FastAPI com autenticação JWT e uma separação de responsabilidades que facilita manutenção, revisão técnica e evolução para produção. Ele demonstra decisões arquiteturais (camadas, injeção de dependências e repositórios) que reduzem o acoplamento e aumentam a testabilidade — exatamente o tipo de código que recrutadores e avaliadores esperam ver em um portfólio.

---

# API Backend Profissional em FastAPI 🚀

Projeto backend estruturado para uso real e apresentação técnica: autenticação JWT (OAuth2 Password Flow), modelos com `SQLModel` e organização em camadas que facilita manutenção, testes e evolução para produção.

**Pronto para:** desenvolvimento local, revisão técnica e inclusão em portfólio profissional.

---

**Motivação**

Este repositório demonstra uma implementação concisa e tecnicamente sólida de uma API REST: decisões claras de separação de responsabilidades, autenticação segura com JWT, e padrões que evidenciam capacidade de projetar APIs escaláveis e manuteníveis. É um exemplo prático para avaliadores e recrutadores que buscam código legível, testável e pronto para evolução.

---

## Stack (resumo objetivo)

- FastAPI — rota, validação, documentação automática e alto desempenho.
- SQLModel — modelos que unem SQLAlchemy e Pydantic; reduz boilerplate entre DB e schemas.
- SQLite — banco para desenvolvimento rápido; fácil migração para RDBMS em produção.
- Pydantic — contratos de API (entrada/saída) explícitos e seguros.
- JWT (PyJWT) — autenticação stateless com assinatura e expiração.

---

## Arquitetura (responsabilidades)

- `api/routes` — controle HTTP; define endpoints e validações de entrada.
- `core` — configurações centrais: `database`, `security` e constantes.
- `dependencies` — dependências do FastAPI (`get_session`, `get_current_user`).
- `models` — entidades persistentes com `SQLModel`.
- `schemas` — DTOs/contratos Pydantic para requests/responses.
- `repositories` — encapsula consultas e regras de acesso a dados.

Separação limpa: rotas orquestram, repositórios acessam dados, `core` fornece infra — isso facilita testes unitários e substituição de componentes.

---

## Estrutura de pastas (visão rápida)

```
. 
├─ main.py
├─ api/
│  └─ routes/
│     ├─ products.py
│     └─ user.py
├─ core/
│  ├─ config.py
│  ├─ database.py
│  └─ security.py
├─ dependencies/
│  └─ auth.py
├─ models/
│  ├─ product.py
│  └─ user.py
├─ repositories/
│  └─ user_repository.py
├─ schemas/
│  ├─ product.py
  │  └─ user.py
├─ requirements.txt
└─ README.md
```

---

## Fluxo de autenticação JWT (resumido) 🔐

1. Cliente envia credenciais via OAuth2 Password Flow (form-encoded) para o endpoint de login.
2. API valida credenciais (repositório + verificação de hash).
3. Em sucesso, API emite JWT assinado com `SECRET_KEY` e `exp` (tempo de vida).
4. Cliente envia `Authorization: Bearer <token>` nas requisições subsequentes.
5. Dependência `get_current_user` valida token e recupera usuário para autorização.

---

## Executando localmente (Windows)

1. Clone e entre no repositório:

```powershell
git clone <repo-url>
cd desafio-python
```

2. Crie e ative o virtualenv:

```powershell
python -m venv .venv
& .venv\\Scripts\\Activate.ps1
```

3. Instale dependências:

```powershell
pip install -r requirements.txt
```

4. Configure variáveis de ambiente mínimas:

```powershell
$env:SECRET_KEY = "uma_chave_forte_para_testes"
$env:DATABASE_URL = "sqlite:///./database.db"
$env:ACCESS_TOKEN_EXPIRE_MINUTES = "30"
```

5. Inicie a aplicação:

```powershell
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

6. Teste a API via Swagger: http://127.0.0.1:8000/docs

---

## Exemplos rápidos (login e rota protegida)

- Obter token (exemplo):

```bash
curl -X POST "http://127.0.0.1:8000/user" \\
  -H "Content-Type: application/x-www-form-urlencoded" \\
  -d "username=alice@example.com&password=senha123"
```

Resposta (exemplo):

```json
{
  "access_token": "<JWT>",
  "token_type": "bearer"
}
```

- Acessar rota protegida:

```bash
curl -X GET "http://127.0.0.1:8000/products/" \\
  -H "Authorization: Bearer <JWT>"
```

Substitua `<JWT>` pelo token retornado no login.

---

## Boas práticas aplicadas (destaques)

- Design por camadas para reduzir acoplamento e aumentar testabilidade.
- Contratos claros com Pydantic (`schemas`) para entradas e respostas.
- Dependências do FastAPI (`Depends`) para sessão de DB e autenticação.
- Tratamento explícito de erros com `HTTPException` e respostas coerentes.
- Limites e paginação em listagens para evitar exposição de grandes volumes.

---

## Próximos passos recomendados (melhorias prioritárias) 🔧

- Introduzir migrações com Alembic e scripts de deploy.
- Implementar refresh tokens e estratégia de revogação para logout seguro.
- Adotar PostgreSQL (produção) e Docker para ambiente previsível.
- Cobertura de testes (unit + integração) e CI configurado.
- Observabilidade: logs estruturados e métricas.

---

## Como contribuir

- Abra uma issue descrevendo a proposta ou bug.
- Para contribuições, envie PRs pequenos e focados com testes quando possível.
- Mantenha padrões: código legível, funções com responsabilidade única e nomes explícitos.
