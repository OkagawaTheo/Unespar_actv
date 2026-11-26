# Manipulador 3D

Este programa permite movimentar e transformar um cubo em 3D.

## Bibliotecas

- glfw==2.10.2
- numpy==2.5.4
- PyOpenGL==3.1.10

## Como executar

Instale as bibliotecas com o comando:

```bash
pip install glfw==2.10.2 numpy==2.5.4 PyOpenGL==3.1.10
```

Depois, execute:

```bash
python main.py
```

## Controles

| Tecla | Função |
|---|---|
| Setas | Mover o cubo nos eixos X e Y |
| R / F | Aproximar / afastar no eixo Z |
| W / S | Girar no eixo X |
| A / D | Girar no eixo Y |
| Z / X | Girar no eixo Z |
| T / G | Aumentar / diminuir a escala |
| E ou + | Aumentar o FOV |
| Q ou - | Diminuir o FOV |
| 1 / 2 | Usar projeção paralela / perspectiva |
| J / L | Mover o observador no eixo X |
| I / K | Mover o observador no eixo Y |
| O | Alternar a ordem das transformações |
| P | Alternar o pivô entre a origem e um ponto externo |
| B | Ligar / desligar a órbita |
| C | Voltar à posição inicial |

O programa exibe o cubo sobre uma grade e um minimapa. Ele permite observar como as transformações e os tipos de projeção alteram a visualização do objeto.
