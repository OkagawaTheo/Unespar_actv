import ctypes
import math

import glfw
import numpy as np
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader

VERTEX_SHADER = """
#version 330 core
layout(location = 0) in vec3 aPos;
layout(location = 1) in vec3 aColor;

uniform mat4 uModel;
uniform mat4 uView;
uniform mat4 uProjection;

out vec3 vColor;

void main()
{
    gl_Position = uProjection * uView * uModel * vec4(aPos, 1.0);
    vColor = aColor;
}
"""

FRAGMENT_SHADER = """
#version 330 core
in vec3 vColor;
out vec4 FragColor;

void main()
{
    FragColor = vec4(vColor, 1.0);
}
"""

PIVO = np.array([1.0, 0.0, 0.0])
ALCANCE_MAPA = 8.0
ALTURA_CHAO = -1.5

CANTOS_CUBO = np.array([[x, y, z, 1.0]
                        for x in (-0.5, 0.5)
                        for y in (-0.5, 0.5)
                        for z in (-0.5, 0.5)])

CAMPOS_MOVEIS = ["x", "y", "z", "rx", "ry", "rz", "escala", "fov"]


def limitar(valor, minimo, maximo):
    return max(minimo, min(maximo, valor))


#info 3D

def translacao(x, y, z):
    m = np.eye(4)
    m[:3, 3] = [x, y, z]
    return m


def escala(s):
    return np.diag([s, s, s, 1.0])


def rot_x(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0, 0],
                     [0, c, -s, 0],
                     [0, s, c, 0],
                     [0, 0, 0, 1]])


def rot_y(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s, 0],
                     [0, 1, 0, 0],
                     [-s, 0, c, 0],
                     [0, 0, 0, 1]])


def rot_z(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0, 0],
                     [s, c, 0, 0],
                     [0, 0, 1, 0],
                     [0, 0, 0, 1]])


def perspectiva(fov_graus, aspecto, perto, longe):
    f = 1.0 / math.tan(math.radians(fov_graus) / 2)
    return np.array([
        [f / aspecto, 0, 0, 0],
        [0, f, 0, 0],
        [0, 0, (longe + perto) / (perto - longe), 2 * longe * perto / (perto - longe)],
        [0, 0, -1, 0],
    ])


def ortografica(esq, dir, baixo, topo, perto, longe):
    return np.array([
        [2 / (dir - esq), 0, 0, -(dir + esq) / (dir - esq)],
        [0, 2 / (topo - baixo), 0, -(topo + baixo) / (topo - baixo)],
        [0, 0, -2 / (longe - perto), -(longe + perto) / (longe - perto)],
        [0, 0, 0, 1],
    ])


#info 2d

def translacao2d(x, y):
    return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]])


def rotacao2d(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def escala2d(s):
    return np.diag([s, s, 1.0])


def matriz2d_para_4x4(m3):
    m4 = np.eye(4)
    m4[:2, :2] = m3[:2, :2]
    m4[:2, 3] = m3[:2, 2]
    return m4


#grid 

def criar_malha(vertices, modo=GL_TRIANGLES):
    dados = np.array(vertices, dtype=np.float32)
    vao = glGenVertexArrays(1)
    vbo = glGenBuffers(1)
    glBindVertexArray(vao)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, dados.nbytes, dados, GL_STATIC_DRAW)
    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 24, ctypes.c_void_p(0))
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 24, ctypes.c_void_p(12))
    glEnableVertexAttribArray(1)
    return vao, len(vertices), modo


def vertices_cubo():
    cantos = [(-.5, -.5, -.5), (.5, -.5, -.5), (.5, .5, -.5), (-.5, .5, -.5),
              (-.5, -.5, .5), (.5, -.5, .5), (.5, .5, .5), (-.5, .5, .5)]
    faces = [(4, 5, 6, 7), (1, 0, 3, 2), (0, 4, 7, 3),
             (5, 1, 2, 6), (3, 7, 6, 2), (0, 1, 5, 4)]
    vertices = []
    for a, b, c, d in faces:
        for i in (a, b, c, a, c, d):
            x, y, z = cantos[i]
            vertices.append((x, y, z, x + .5, y + .5, z + .5))
    return vertices


def vertices_grade():
    cinza = (0.28, 0.28, 0.33)
    vermelho = (0.85, 0.2, 0.2)
    azul = (0.25, 0.45, 0.95)
    vertices = []

    for i in range(-10, 11):
        cor_z = azul if i == 0 else cinza
        cor_x = vermelho if i == 0 else cinza
        vertices += [(i, ALTURA_CHAO, -10, *cor_z), (i, ALTURA_CHAO, 10, *cor_z)]
        vertices += [(-10, ALTURA_CHAO, i, *cor_x), (10, ALTURA_CHAO, i, *cor_x)]

    for i in range(-10, 11):
        vertices += [(i, ALTURA_CHAO, -10, *cinza), (i, ALTURA_CHAO + 10, -10, *cinza)]
    for j in range(11):
        y = ALTURA_CHAO + j
        vertices += [(-10, y, -10, *cinza), (10, y, -10, *cinza)]

    return vertices


def vertices_quadrado(cor):
    pontos = [(-.5, -.5), (.5, -.5), (.5, .5), (-.5, -.5), (.5, .5), (-.5, .5)]
    return [(x, y, 0, *cor) for x, y in pontos]


def vertices_seta(cor):
    pontos = [(0, 1.1), (-.35, .5), (.35, .5)]
    return [(x, y, 0, *cor) for x, y in pontos]


#Estados

class Estado:
    def __init__(self):
        self.projecao = "perspectiva"
        self.resetar()

    def resetar(self):
        self.x = 0.0
        self.y = 0.0
        self.z = -2.0
        self.rx = 0.0
        self.ry = math.radians(30)
        self.rz = 0.0
        self.escala = 1.0
        self.fov = 60.0
        self.centro_projecao = np.array([0.0, 0.0, 3.0])
        self.ordem = 0
        self.pivo_externo = False
        self.orbita = False
        self.angulo_orbita = 0.0
        self.sentido_orbita = 1


def salvar(e):
    valores = {campo: getattr(e, campo) for campo in CAMPOS_MOVEIS}
    valores["centro_projecao"] = e.centro_projecao.copy()
    return valores


def restaurar(e, valores):
    for campo, valor in valores.items():
        setattr(e, campo, valor)


def calcular_model(e):
    T = translacao(e.x, e.y, e.z)
    S = escala(e.escala)
    R = rot_z(e.rz) @ rot_y(e.ry) @ rot_x(e.rx)

    if e.pivo_externo:
        R = translacao(*PIVO) @ R @ translacao(*-PIVO)

    if e.ordem == 0:
        model = T @ R @ S
    else:
        model = R @ T @ S

    if e.orbita: #if pra fazer a orbita relativa ao observador
        
        px = e.x + PIVO[0]
        py = e.y + PIVO[1]
        pz = e.z + PIVO[2]
        
        orbita = translacao(px, py, pz) @ rot_y(e.angulo_orbita) @ translacao(-px, -py, -pz)
        model = orbita @ model

    return model

def calcular_view(e):
    c = e.centro_projecao
    return translacao(-c[0], -c[1], -c[2])


def calcular_projecao(e, aspecto):
    if e.projecao == "paralela":
        altura = 3.0
        return ortografica(-altura * aspecto, altura * aspecto, -altura, altura, 0.1, 50)
    return perspectiva(e.fov, aspecto, 0.1, 50)


def cubo_dentro_da_tela(e, aspecto):
    mvp = calcular_projecao(e, aspecto) @ calcular_view(e) @ calcular_model(e)
    clip = CANTOS_CUBO @ mvp.T
    x, y, z, w = clip[:, 0], clip[:, 1], clip[:, 2], clip[:, 3]
    dentro = (np.abs(x) <= w) & (np.abs(y) <= w) & (np.abs(z) <= w)
    return bool(np.all(dentro))


def avancar_orbita(e, dt, aspecto):
    if not e.orbita:
        return
    estava_dentro = cubo_dentro_da_tela(e, aspecto)
    angulo_anterior = e.angulo_orbita
    e.angulo_orbita += e.sentido_orbita * math.radians(60) * dt
    if estava_dentro and not cubo_dentro_da_tela(e, aspecto):
        e.angulo_orbita = angulo_anterior
        e.sentido_orbita = -e.sentido_orbita


# ---------------------------------------------------------------- entrada

def ao_pressionar_tecla(janela, tecla, scancode, acao, mods):
    if acao != glfw.PRESS:
        return
    if tecla == glfw.KEY_1:
        estado.projecao = "paralela"
    elif tecla == glfw.KEY_2:
        estado.projecao = "perspectiva"
    elif tecla == glfw.KEY_P:
        estado.pivo_externo = not estado.pivo_externo
    elif tecla == glfw.KEY_O:
        estado.ordem = 1 - estado.ordem
    elif tecla == glfw.KEY_B:
        estado.orbita = not estado.orbita
    elif tecla == glfw.KEY_C:
        estado.resetar()


def processar_teclas(janela, e, dt):
    def pressionada(*teclas):
        return any(glfw.get_key(janela, t) == glfw.PRESS for t in teclas)

    mover = 2.0 * dt
    girar = math.radians(90) * dt

    if pressionada(glfw.KEY_LEFT):
        e.x -= mover
    if pressionada(glfw.KEY_RIGHT):
        e.x += mover
    if pressionada(glfw.KEY_UP):
        e.y += mover
    if pressionada(glfw.KEY_DOWN):
        e.y -= mover
    if pressionada(glfw.KEY_R):
        e.z += mover
    if pressionada(glfw.KEY_F):
        e.z -= mover

    if pressionada(glfw.KEY_W):
        e.rx -= girar
    if pressionada(glfw.KEY_S):
        e.rx += girar
    if pressionada(glfw.KEY_A):
        e.ry -= girar
    if pressionada(glfw.KEY_D):
        e.ry += girar
    if pressionada(glfw.KEY_Z):
        e.rz -= girar
    if pressionada(glfw.KEY_X):
        e.rz += girar

    if pressionada(glfw.KEY_T):
        e.escala += dt
    if pressionada(glfw.KEY_G):
        e.escala -= dt

    if pressionada(glfw.KEY_E, glfw.KEY_EQUAL, glfw.KEY_KP_ADD):
        e.fov += 40 * dt
    if pressionada(glfw.KEY_Q, glfw.KEY_MINUS, glfw.KEY_KP_SUBTRACT):
        e.fov -= 40 * dt

    if pressionada(glfw.KEY_L):
        e.centro_projecao[0] += mover
    if pressionada(glfw.KEY_J):
        e.centro_projecao[0] -= mover
    if pressionada(glfw.KEY_I):
        e.centro_projecao[1] += mover
    if pressionada(glfw.KEY_K):
        e.centro_projecao[1] -= mover

    e.z = limitar(e.z, -8.0, 2.0)
    e.escala = limitar(e.escala, 0.2, 3.0)
    e.fov = limitar(e.fov, 20.0, 120.0)


#desenho

def enviar_matriz(programa, nome, matriz):
    local = glGetUniformLocation(programa, nome)
    glUniformMatrix4fv(local, 1, GL_TRUE, matriz.astype(np.float32))


def desenhar(programa, malha, model, view, projecao):
    vao, quantidade, modo = malha
    enviar_matriz(programa, "uModel", model)
    enviar_matriz(programa, "uView", view)
    enviar_matriz(programa, "uProjection", projecao)
    glBindVertexArray(vao)
    glDrawArrays(modo, 0, quantidade)


def desenhar_minimapa(programa, malhas, e, model, largura, altura):
    lado = min(largura, altura) // 4
    margem = 10
    glEnable(GL_SCISSOR_TEST)
    glViewport(margem, margem, lado, lado)
    glScissor(margem, margem, lado, lado)
    glClearColor(0.2, 0.2, 0.25, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)
    glDisable(GL_SCISSOR_TEST)
    glDisable(GL_DEPTH_TEST)

    identidade = np.eye(4)

    pos_x = model[0, 3] - PIVO[0]
    pos_z = model[2, 3] - PIVO[2]
    frente = model @ np.array([0.0, 0.0, -1.0, 0.0])
    angulo = math.atan2(-frente[0], -frente[2])

    mapa_x = limitar(pos_x / ALCANCE_MAPA, -0.9, 0.9)
    mapa_y = limitar(-pos_z / ALCANCE_MAPA, -0.9, 0.9)

    m_pivo = matriz2d_para_4x4(escala2d(0.06))
    desenhar(programa, malhas["pivo"], m_pivo, identidade, identidade)

    m_objeto = (translacao2d(mapa_x, mapa_y)
                @ rotacao2d(angulo)
                @ escala2d(0.125 * e.escala))
    m_objeto = matriz2d_para_4x4(m_objeto)
    desenhar(programa, malhas["quadrado"], m_objeto, identidade, identidade)
    desenhar(programa, malhas["seta"], m_objeto, identidade, identidade)


def atualizar_titulo(janela, e):
    ordem = "T x R x S" if e.ordem == 0 else "R x T x S"
    pivo = "Externo" if e.pivo_externo else "Origem"
    orbita = "ligada" if e.orbita else "desligada"
    titulo = (f"Proj: {e.projecao} | FOV: {e.fov:.0f} | Pivo: {pivo} | Ordem: {ordem} | "
              f"Orbita: {orbita} | Obs X: {e.centro_projecao[0]:.1f} Y: {e.centro_projecao[1]:.1f} | "
              f"Obj x={e.x:.1f} y={e.y:.1f} z={e.z:.1f} rotY={math.degrees(e.ry) % 360:.0f}")
    glfw.set_window_title(janela, titulo)


CONTROLES = """
Setas      -> translacao em X e Y
R / F      -> translacao em Z (aproximar / afastar)
W / S      -> rotacao em X (cima / baixo)
A / D      -> rotacao em Y (esquerda / direita)
Z / X      -> rotacao em Z
T / G      -> aumentar / diminuir escala
E ou +     -> aumentar FOV
Q ou -     -> diminuir FOV
1 / 2      -> projecao paralela / perspectiva
J / L      -> mover observador em X
I / K      -> mover observador em Y
O          -> alternar ordem (T x R x S  /  R x T x S)
P          -> alternar pivo (origem / externo)
B          -> ligar / desligar orbita
C          -> modo de comparacao (posicao conhecida)
"""


def main():
    global estado
    glfw.init()
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)
    glfw.window_hint(glfw.OPENGL_FORWARD_COMPAT, GL_TRUE)

    janela = glfw.create_window(900, 700, "Manipulador 3D", None, None)
    glfw.make_context_current(janela)
    glfw.swap_interval(1)
    glfw.set_key_callback(janela, ao_pressionar_tecla)

    programa = compileProgram(
        compileShader(VERTEX_SHADER, GL_VERTEX_SHADER),
        compileShader(FRAGMENT_SHADER, GL_FRAGMENT_SHADER),
    )
    glUseProgram(programa)

    cubo = criar_malha(vertices_cubo())
    grade = criar_malha(vertices_grade(), GL_LINES)
    malhas = {
        "quadrado": criar_malha(vertices_quadrado((0.2, 0.8, 0.9))),
        "seta": criar_malha(vertices_seta((1.0, 1.0, 1.0))),
        "pivo": criar_malha(vertices_quadrado((1.0, 0.9, 0.2))),
    }

    estado = Estado()
    print(CONTROLES)
    tempo_anterior = glfw.get_time()

    while not glfw.window_should_close(janela):
        agora = glfw.get_time()
        dt = agora - tempo_anterior
        tempo_anterior = agora

        glfw.poll_events()

        largura, altura = glfw.get_framebuffer_size(janela)
        if largura == 0 or altura == 0:
            continue
        aspecto = largura / altura

        estava_dentro = cubo_dentro_da_tela(estado, aspecto)
        anterior = salvar(estado)
        processar_teclas(janela, estado, dt)
        if estava_dentro and not cubo_dentro_da_tela(estado, aspecto):
            restaurar(estado, anterior)
        avancar_orbita(estado, dt, aspecto)

        model = calcular_model(estado)
        view = calcular_view(estado)
        projecao = calcular_projecao(estado, aspecto)

        glViewport(0, 0, largura, altura)
        glEnable(GL_DEPTH_TEST)
        glClearColor(0.08, 0.08, 0.1, 1.0)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        desenhar(programa, grade, np.eye(4), view, projecao)
        desenhar(programa, cubo, model, view, projecao)

        desenhar_minimapa(programa, malhas, estado, model, largura, altura)

        atualizar_titulo(janela, estado)
        glfw.swap_buffers(janela)

    glfw.terminate()


if __name__ == "__main__":
    main()