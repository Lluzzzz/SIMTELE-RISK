# SIMTELE-RISK — Semana 1
Proyecto de Métodos Numéricos, Carrera de Informática, UMSA. Cuatro casos de estudio según consigna oficial: detención de emergencia, deterioro mecánico y mantenimiento, oscilaciones por viento y reconstrucción de sensores. Parámetros sintéticos, sin relación con fallas verificadas ni sistemas de control reales.

## Aplicación web y publicación
Abrir `index.html` directamente en el navegador, o publicar el contenido de esta carpeta en la raíz de un repositorio GitHub llamado `SIMTELE-RISK`. En Settings → Pages, seleccionar Deploy from a branch → main → /(root) → Save. La dirección será `https://<usuario>.github.io/SIMTELE-RISK/`.

La interfaz utiliza `motor-web.js` para ejecutar los cuatro algoritmos lineales en el navegador sin servidor, con referencia independiente por el algoritmo tridiagonal de Thomas. El motor Python conserva la referencia NumPy y permite comprobar los resultados de forma independiente. Las diferencias de redondeo entre plataformas son esperables; la tolerancia y el criterio de parada son los mismos. Los recursos de la interfaz utilizan rutas relativas compatibles con GitHub Pages.

## Ejecutar en Windows (PowerShell)
1. Descomprimir y abrir la carpeta del repositorio en VS Code.
2. `py -m pip install -r requirements.txt`
3. `py app.py`
4. Abrir http://127.0.0.1:8000 y elegir Deterioro mecánico. Cambiar escenario, q, tolerancia y máximo de iteraciones. Ejecutar y revisar matrices, tablas, gráficos y JSON descargable.
5. `py -m unittest -v` para las pruebas. `py motor.py > experimentos.json` (usar terminal cmd o PowerShell 7 para UTF-8) reproduce los casos predefinidos.

## Modelo de calibración
u = cuatro indicadores normalizados de deterioro inicial (D0=0.1u); x*=(0.8,0.75,0.7,0.65). L es el laplaciano de la cadena de cuatro componentes. A=L+qI, b=Ax*. Es un experimento de mínimos cuadrados con mediciones sintéticas de diferencias y anclajes absolutos, no un modelo validado de equipos. q>0. Normal 1; estrés 0.1; mal condicionado 1e-6. Se añade Δb=1e-5 por componente en prueba separada. Tolerancia de residuo relativo 1e-10; máximo 1000 iteraciones. La referencia exacta manufacturada y numpy.linalg.solve permiten verificar LU y los iterativos.

## Archivos
- motor.py: cuatro métodos implementados explícitamente, referencia directa y teoría de errores.
- index.html / motor-web.js: prototipo autónomo con cuatro módulos; Deterioro funcional en semana 1.
- app.py: servidor Python opcional con API de referencia para validación local.
- test_motor_web.js: pruebas reproducibles del motor del navegador (`node test_motor_web.js`).
- test_motor.py: pruebas unitarias; experimentos.json: historias completas.
- schema.sql / der.png: modelo relacional inicial PostgreSQL; conexión y persistencia en semana 2.
- graficos: perfiles y residuos por escenario (archivos PNG).
- [Hojas de cálculo](SIMTELE_RISK_Calculos_Semana1.xlsx): matrices, referencias, errores e iteraciones de los tres escenarios.
- [DER inicial](der.png) y [script relacional](schema.sql).
- El informe PDF identificado se entrega por el canal académico, separado del repositorio público.

## Alcance académico
Semana 1: modelos de los cuatro casos, teoría de errores, calibración lineal, tres escenarios reproducibles, DER y modelo relacional. La persistencia en base de datos y las familias de métodos de raíces, interpolación, integración y EDO corresponden a la segunda fase.

## Interpretación de resultados
El panel calcula el cumplimiento de la tolerancia relativa, compara el número de iteraciones de Jacobi, Gauss-Seidel y gradiente conjugado, relaciona error y residuo con el número de condición y evalúa el efecto de la perturbación sobre D0 = 0,1u. El JSON exportado incluye los parámetros del experimento, la referencia, las iteraciones y las métricas.

## Reproducibilidad
`py -m unittest -v` ejecuta las 14 pruebas del motor. `py motor.py` reproduce los tres escenarios de referencia. El dominio admitido para q es [1e-8, 1e4]. El criterio de parada es el residuo relativo. El incumplimiento del criterio al agotarse el máximo de iteraciones se registra explícitamente.

## Contraste de motores
Con Python, NumPy y Node.js instalados, ejecutar `python verificar_motores.py`. Se comparan las historias de los cinco resultados por escenario, sus estados, el condicionamiento y la solución perturbada.
