# Bookstore Test

## Como rodar os testes

### Instalar dependências
```bash
poetry install
```

### Rodar todos os testes
```bash
```

### Rodar com detalhes
```bash
poetry run pytest -v
```

### Rodar um arquivo específico
```bash
poetry run pytest tests/test_category.py -v
poetry run pytest tests/test__product.py -v
poetry run pytest tests/test_order.py -v
```
