# Roterizador

Ferramenta de roteização de entregas — calcula rotas otimizadas para frotas de veículos.

## Funcionalidades

- Cadastro de pontos de entrega
- Calculo de rota otimizada (menor distancia)
- Exportação de rotas em formato JSON

## Instalação

```bash
pip install -r requirements.txt
```

## Uso

```python
from roterizador import Roterizador

r = Roterizador()
r.adicionar_ponto("Depósito", lat=-23.5505, lon=-46.6333)
r.adicionar_ponto("Cliente A", lat=-23.5615, lon=-46.6560)
r.adicionar_ponto("Cliente B", lat=-23.5489, lon=-46.6388)

rota = r.calcular_rota()
print(rota)
```

## Contribuindo

Pull requests são bem-vindos. Para grandes mudanças, abra uma issue primeiro.

## Licença

MIT
