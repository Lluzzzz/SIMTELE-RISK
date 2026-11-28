# Validación numérica — Semana 1

Configuración reproducible: q = 1, 0,1 y 10⁻⁶; tolerancia de residuo relativo 10⁻¹⁰; 1.000 iteraciones máximas; u⁽⁰⁾ = 0.

| Método | Normal | Estrés | Mal condicionado |
|---|---:|---:|---:|
| Jacobi | 47 | 359 | 1000 (no cumple) |
| Gauss-Seidel | 24 | 180 | 1000 (no cumple) |
| LU | 1 (directo) | 1 (directo) | 1 (directo) |
| Gradiente conjugado | 3 | 3 | 5 |
| Referencia directa | 1 (directo) | 1 (directo) | 1 (directo) |

Las pruebas de Python (14) y las aserciones de JavaScript para los tres escenarios fueron satisfactorias. El contraste de ambos motores con `verificar_motores.py` verifica 2.642 registros (incluidos estados iniciales), igualdad de estados y pasos, y aproximaciones por componente con tolerancia absoluta de 10⁻⁹ y relativa de 10⁻⁸. La máxima diferencia absoluta observada fue 6,112733 × 10⁻¹¹. El criterio de parada no equivale al error respecto de la solución exacta.

El libro Excel contiene 21 hojas, con matrices, escenarios, referencias y cálculos por método. Las historias completas se encuentran en `experimentos.json`.

El modelo de datos es inicial: persistencia funcional y algoritmos de las demás familias se incorporan en la semana 2.
