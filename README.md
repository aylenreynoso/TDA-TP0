# TP0 – Números amigos (Python)

Este proyecto implementa el cálculo de números amigos.

- Código principal: [tp0.py](tp0.py) (función [`amigos`](tp0.py) y pre-cálculo de divisores).

## Requisitos

- Python 3.10+ (no requiere compilación).

## Ejecutar

- Algoritmo principal (imprime pares de números amigos y perfectos para MAX=1_000_000):

```bash
python3 tp0.py
```

## Notas

- No hay paso de compilación: es Python puro.
- El pre-cálculo de divisores en [tp0.py](tp0.py) es O(MAX log MAX) y luego verifica amistad/perfección
