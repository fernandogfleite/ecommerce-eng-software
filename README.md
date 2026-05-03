# Mini e-commerce (FastAPI)

4 microservicos:

- Orchestrator (porta 8000)
- Catalog (porta 8001)
- Cart (porta 8002)
- Shipping (porta 8003)

## Como rodar (exemplo)

Em terminais separados:

```bash
cd orchestrator
pip install -r requirements.txt
uvicorn main:app --port 8000 --reload
```

```bash
cd catalog
pip install -r requirements.txt
uvicorn main:app --port 8001 --reload
```

```bash
cd cart
pip install -r requirements.txt
uvicorn main:app --port 8002 --reload
```

```bash
cd shipping
pip install -r requirements.txt
uvicorn main:app --port 8003 --reload
```

## Docker Compose

Subir todos os servicos:

```bash
docker compose up --build
```

Parar os servicos:

```bash
docker compose down
```

## Fluxo basico

1. Criar carrinho: POST /cart
2. Adicionar item: POST /cart/{cart_id}/items
3. Ver vitrine: GET /storefront
4. Checkout: POST /checkout (no orquestrador)
