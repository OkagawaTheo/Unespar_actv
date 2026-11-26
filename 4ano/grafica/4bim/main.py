import ctypes

import glfw
import numpy as np
from PIL import Image
from OpenGL.GL import *
from OpenGL.GL.shaders import compileProgram, compileShader


VERTEX_SHADER = """
#version 330 core
layout(location = 0) in vec2 position;
layout(location = 1) in vec2 texcoord;
out vec2 uv;
void main()
{
    gl_Position = vec4(position, 0.0, 1.0);
    uv = texcoord;
}
"""

FRAGMENT_SHADER = """
#version 330 core
in vec2 uv;
out vec4 color;
uniform sampler2D image;
void main()
{
    color = texture(image, uv);
}
"""

QUAD = np.array([
    -1.0, -1.0,  0.0, 0.0,
     1.0, -1.0,  1.0, 0.0,
     1.0,  1.0,  1.0, 1.0,
    -1.0, -1.0,  0.0, 0.0,
     1.0,  1.0,  1.0, 1.0,
    -1.0,  1.0,  0.0, 1.0,
], dtype=np.float32)


# -------------------------- entrada img --------------------------

def load_image(filename):
    with Image.open(filename) as file:
        # se imagem tem transparencia compoe sobre fundo branco antes de usar
        rgba = file.convert("RGBA")
        image = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        image = Image.alpha_composite(image, rgba).convert("RGB")
        image = image.resize((375, 500), Image.Resampling.BILINEAR)
        return np.array(image, dtype=np.uint8)


def to_gray(image):
    if image.ndim == 2:
        return image
    image = image.astype(np.float32)
    return np.clip(
        0.299 * image[:, :, 0]
        + 0.587 * image[:, :, 1]
        + 0.114 * image[:, :, 2],
        0,
        255,
    ).round().astype(np.uint8)


def histogram(gray):
    return np.bincount(gray.ravel(), minlength=256)


def histogram_image(values, width=395, height=500):
    """Desenha o histograma: frequencia (eixo y) por intensidade 0-255 (eixo x)."""
    canvas = np.full((height, width, 3), 18, dtype=np.uint8)
    margin = 12
    plot_w = width - 2 * margin
    plot_h = height - 2 * margin
    base_y = height - margin

    values = np.asarray(values, dtype=np.float64)
    maximum = max(values.max(), 1)

    for tick in range(0, 257, 32):
        x = margin + int(min(tick, 255) * (plot_w - 1) / 255)
        canvas[margin:base_y, x] = (60, 60, 60)
    canvas[base_y:base_y + 2, margin:margin + plot_w] = (120, 120, 120)

    for intensity in range(256):
        bar = int(round(values[intensity] * (plot_h - 1) / maximum))
        if values[intensity] > 0:
            bar = max(bar, 1)
        else:
            continue
        x0 = margin + int(intensity * plot_w / 256)
        x1 = max(margin + int((intensity + 1) * plot_w / 256), x0 + 1)
        canvas[base_y - bar:base_y, x0:x1] = (90, 180, 220)
    return canvas


def to_rgb(image):
    image = np.asarray(image)
    if image.ndim == 2:
        return np.repeat(image[:, :, np.newaxis], 3, axis=2)
    return image


# -------------------------- zoom e histograma --------------------------

def zoom_nearest(image, factor=2):
    height, width = image.shape[:2]
    rows = np.repeat(np.arange(height), factor)
    columns = np.repeat(np.arange(width), factor)
    return image[np.ix_(rows, columns)]


def zoom_bilinear(image, factor=2):
    height, width = image.shape[:2]
    output_height = height * factor
    output_width = width * factor

    y = np.clip((np.arange(output_height) + 0.5) / factor - 0.5, 0, height - 1)
    x = np.clip((np.arange(output_width) + 0.5) / factor - 0.5, 0, width - 1)

    y1 = np.floor(y).astype(int)
    x1 = np.floor(x).astype(int)
    y2 = np.minimum(y1 + 1, height - 1)
    x2 = np.minimum(x1 + 1, width - 1)

    wy = (y - y1)[:, np.newaxis, np.newaxis]
    wx = (x - x1)[np.newaxis, :, np.newaxis]
    pixels = image.astype(np.float32)
    if pixels.ndim == 2:  
        pixels = pixels[..., np.newaxis]

    top = (
        (1 - wx) * pixels[y1[:, np.newaxis], x1[np.newaxis, :]]
        + wx * pixels[y1[:, np.newaxis], x2[np.newaxis, :]]
    )
    bottom = (
        (1 - wx) * pixels[y2[:, np.newaxis], x1[np.newaxis, :]]
        + wx * pixels[y2[:, np.newaxis], x2[np.newaxis, :]]
    )
    result = np.clip(np.rint((1 - wy) * top + wy * bottom), 0, 255).astype(np.uint8)
    return result[..., 0] if image.ndim == 2 else result


def equalize_histogram(gray, return_lut=False):
    """Equalizacao: mapeia cada intensidade pela CDF normalizada."""
    values = histogram(gray)
    cdf = np.cumsum(values).astype(np.float64)
    cdf_min = cdf[np.nonzero(cdf)[0][0]]
    total = gray.size
    if total == cdf_min:
        identity = np.arange(256, dtype=np.uint8)
        return (gray.copy(), identity) if return_lut else gray.copy()
    lut = np.round((cdf - cdf_min) * 255.0 / (total - cdf_min))
    lut = np.clip(lut, 0, 255).astype(np.uint8)
    return (lut[gray], lut) if return_lut else lut[gray]


# -------------------------- convolucao e binarizacao --------------------------

def convolution(image, kernel):
    source = to_rgb(image).astype(np.float32)
    kernel = np.asarray(kernel, dtype=np.float32)[::-1, ::-1]

    pad_y = kernel.shape[0] // 2
    pad_x = kernel.shape[1] // 2
    padded = np.pad(source, ((pad_y, pad_y), (pad_x, pad_x), (0, 0)), mode="edge")
    result = np.zeros_like(source)

    for row in range(kernel.shape[0]):
        for column in range(kernel.shape[1]):
            region = padded[
                row:row + source.shape[0],
                column:column + source.shape[1],
                :,
            ]
            result += kernel[row, column] * region

    return np.clip(np.rint(result), 0, 255).astype(np.uint8)


def threshold(image, value=128):
    gray = to_gray(image)
    return (gray < value).astype(np.uint8)


# -------------------------- esqueletizacao --------------------------

def skeleton(binary):
    result = binary.copy().astype(np.uint8)
    result[result > 0] = 1

    for _ in range(100):
        changed = False

        for first_pass in (True, False):
            padded = np.pad(result, 1, mode="constant")
            p2 = padded[:-2, 1:-1]
            p3 = padded[:-2, 2:]
            p4 = padded[1:-1, 2:]
            p5 = padded[2:, 2:]
            p6 = padded[2:, 1:-1]
            p7 = padded[2:, :-2]
            p8 = padded[1:-1, :-2]
            p9 = padded[:-2, :-2]
            center = padded[1:-1, 1:-1]

            neighbors = np.array([p2, p3, p4, p5, p6, p7, p8, p9])
            count = neighbors.sum(axis=0)

            transitions = np.array([
                (p2 == 0) & (p3 == 1),
                (p3 == 0) & (p4 == 1),
                (p4 == 0) & (p5 == 1),
                (p5 == 0) & (p6 == 1),
                (p6 == 0) & (p7 == 1),
                (p7 == 0) & (p8 == 1),
                (p8 == 0) & (p9 == 1),
                (p9 == 0) & (p2 == 1),
            ]).sum(axis=0)

            candidate = (
                (center == 1)
                & (count >= 2)
                & (count <= 6)
                & (transitions == 1)
            )

            if first_pass:
                candidate &= (p2 * p4 * p6 == 0)
                candidate &= (p4 * p6 * p8 == 0)
            else:
                candidate &= (p2 * p4 * p8 == 0)
                candidate &= (p2 * p6 * p8 == 0)

            if candidate.any():
                result[candidate] = 0
                changed = True

        if not changed:
            break

    return result


# -------------------------- deformacao --------------------------

def shear(image, amount=0.35, fill=255):
    """Cisalhamento horizontal x' = x + amount * (y - cy), mapeamento inverso
    com interpolacao bilinear. A largura de saida e ampliada para nao cortar o
    objeto e as areas sem origem recebem a cor de fundo."""
    image = np.asarray(image)
    height, width = image.shape[:2]
    extra = int(np.ceil(abs(amount) * (height - 1)))
    output_width = width + extra

    output_y, output_x = np.mgrid[0:height, 0:output_width].astype(np.float32)
    center_y = (height - 1) / 2
    offset = extra / 2

    # mapeamento inverso: para cada pixel de saida, de onde ele vem na origem
    source_x = output_x - offset - amount * (output_y - center_y)
    source_y = output_y

    valid = (source_x >= 0) & (source_x <= width - 1)

    x1 = np.clip(np.floor(source_x).astype(int), 0, width - 1)
    y1 = np.clip(np.floor(source_y).astype(int), 0, height - 1)
    x2 = np.minimum(x1 + 1, width - 1)
    y2 = np.minimum(y1 + 1, height - 1)
    wx = np.clip(source_x - x1, 0, 1)
    wy = source_y - y1

    pixels = image.astype(np.float32)
    if pixels.ndim == 2:
        pixels = pixels[..., np.newaxis]
    wx = wx[..., np.newaxis]
    wy = wy[..., np.newaxis]

    top = (1 - wx) * pixels[y1, x1] + wx * pixels[y1, x2]
    bottom = (1 - wx) * pixels[y2, x1] + wx * pixels[y2, x2]
    result = (1 - wy) * top + wy * bottom
    result[~valid] = fill
    result = np.clip(np.rint(result), 0, 255).astype(np.uint8)
    return result[..., 0] if image.ndim == 2 else result


# -------------------------- visualizacao --------------------------

PANEL_W, PANEL_H, GAP = 395, 500, 10
BACKGROUND = 18


def resize_for_display(image, width, height, nearest=False):
    """Redimensiona mantendo a proporcao (letterbox). Apenas para exibicao."""
    image = to_rgb(image)
    source_height, source_width = image.shape[:2]
    scale = min(width / source_width, height / source_height)
    new_w = max(int(round(source_width * scale)), 1)
    new_h = max(int(round(source_height * scale)), 1)

    y = np.clip((np.arange(new_h) + 0.5) / scale - 0.5, 0, source_height - 1)
    x = np.clip((np.arange(new_w) + 0.5) / scale - 0.5, 0, source_width - 1)

    if nearest:
        rows = np.clip(np.floor((np.arange(new_h) + 0.5) / scale).astype(int), 0, source_height - 1)
        cols = np.clip(np.floor((np.arange(new_w) + 0.5) / scale).astype(int), 0, source_width - 1)
        resized = image[np.ix_(rows, cols)]
    else:
        y1 = np.floor(y).astype(int)
        x1 = np.floor(x).astype(int)
        y2 = np.minimum(y1 + 1, source_height - 1)
        x2 = np.minimum(x1 + 1, source_width - 1)
        wy = (y - y1)[:, np.newaxis, np.newaxis]
        wx = (x - x1)[np.newaxis, :, np.newaxis]
        pixels = image.astype(np.float32)
        top = (1 - wx) * pixels[y1[:, None], x1[None, :]] + wx * pixels[y1[:, None], x2[None, :]]
        bottom = (1 - wx) * pixels[y2[:, None], x1[None, :]] + wx * pixels[y2[:, None], x2[None, :]]
        resized = np.clip((1 - wy) * top + wy * bottom, 0, 255).astype(np.uint8)

    canvas = np.full((height, width, 3), BACKGROUND, dtype=np.uint8)
    top_edge = (height - new_h) // 2
    left_edge = (width - new_w) // 2
    canvas[top_edge:top_edge + new_h, left_edge:left_edge + new_w] = resized
    return canvas


def side_by_side(left_panel, right_panel):
    canvas = np.full((PANEL_H, 2 * PANEL_W + GAP, 3), BACKGROUND, dtype=np.uint8)
    canvas[:, :PANEL_W] = left_panel
    canvas[:, PANEL_W + GAP:] = right_panel
    return canvas


def comparison(left, right):
    return side_by_side(
        resize_for_display(left, PANEL_W, PANEL_H),
        resize_for_display(right, PANEL_W, PANEL_H),
    )


def grid_2x2(top_left, top_right, bottom_left, bottom_right):
    """Quatro paineis: imagens em cima, histogramas embaixo."""
    half_h = (PANEL_H - GAP) // 2
    canvas = np.full((PANEL_H, 2 * PANEL_W + GAP, 3), BACKGROUND, dtype=np.uint8)
    cells = [
        (0, 0, resize_for_display(top_left, PANEL_W, half_h)),
        (0, PANEL_W + GAP, resize_for_display(top_right, PANEL_W, half_h)),
        (half_h + GAP, 0, bottom_left),
        (half_h + GAP, PANEL_W + GAP, bottom_right),
    ]
    for y, x, cell in cells:
        canvas[y:y + cell.shape[0], x:x + cell.shape[1]] = cell
    return canvas


def zoom_region(image, region_h=90, region_w=71, center=(0.55, 0.55)):
    """Regiao de interesse (em coordenadas da imagem original) para o zoom."""
    height, width = image.shape[:2]
    top = int(np.clip(center[0] * height - region_h / 2, 0, height - region_h))
    left = int(np.clip(center[1] * width - region_w / 2, 0, width - region_w))
    return top, left, region_h, region_w


def zoom_comparison(original, zoomed, factor=2):
    """Esquerda: original com a regiao marcada. Direita: recorte da imagem
    ampliada, exibido com vizinho mais proximo para NAO suavizar o resultado
    (assim os blocos do nearest e a suavidade do bilinear ficam visiveis)."""
    top, left, region_h, region_w = zoom_region(original)

    marked = to_rgb(original).copy()
    color = (220, 40, 40)
    marked[top:top + region_h, left:left + 2] = color
    marked[top:top + region_h, left + region_w - 2:left + region_w] = color
    marked[top:top + 2, left:left + region_w] = color
    marked[top + region_h - 2:top + region_h, left:left + region_w] = color

    crop = zoomed[top * factor:(top + region_h) * factor,
                  left * factor:(left + region_w) * factor]
    return side_by_side(
        resize_for_display(marked, PANEL_W, PANEL_H),
        resize_for_display(crop, PANEL_W, PANEL_H, nearest=True),
    )


def create_texture(image):
    texture = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
    update_texture(texture, image)
    return texture


def update_texture(texture, image):
    image = to_rgb(image)
    image = np.ascontiguousarray(image[::-1, :, :])
    glBindTexture(GL_TEXTURE_2D, texture)
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
    glTexImage2D(
        GL_TEXTURE_2D,
        0,
        GL_RGB,
        image.shape[1],
        image.shape[0],
        0,
        GL_RGB,
        GL_UNSIGNED_BYTE,
        image,
    )


CONTROLS = """
Setas direita/esquerda Navegar pelas demonstracoes
1-9, 0          Demonstracoes individuais (Parte 2)
J K L N M I     Etapas da aplicacao integrada (Parte 3)
ESC Sair
"""


SMOOTH_KERNEL = np.ones((3, 3), dtype=np.float32) / 9
SHARPEN_KERNEL = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)


def individual_demos(base):
    """Parte 2: cada tecnica aplicada separadamente a mesma imagem-base.
    Cada modo: (titulo, imagem exibida, parametros impressos no terminal)."""
    gray = to_gray(base)
    equalized = equalize_histogram(gray)
    binary = threshold(base, 128)
    return {
        49: ("Imagem original", resize_for_display(base, 2 * PANEL_W + GAP, PANEL_H),
             f"Imagem-base {base.shape[1]}x{base.shape[0]} px, RGB"),
        50: ("Zoom 2x - vizinho mais proximo", zoom_comparison(base, zoom_nearest(base, 2)),
             "Fator 2x. Esquerda: original com a regiao marcada; direita: regiao ampliada"),
        51: ("Zoom 2x - interpolacao bilinear", zoom_comparison(base, zoom_bilinear(base, 2)),
             "Fator 2x. Esquerda: original com a regiao marcada; direita: regiao ampliada"),
        52: ("Histograma original",
             side_by_side(resize_for_display(gray, PANEL_W, PANEL_H), histogram_image(histogram(gray))),
             "Cinza = 0.299R + 0.587G + 0.114B; 256 niveis"),
        53: ("Histograma: original e equalizado",
             grid_2x2(gray, equalized,
                      histogram_image(histogram(gray), PANEL_W, 245),
                      histogram_image(histogram(equalized), PANEL_W, 245)),
             "Equalizacao: s = round((CDF(r) - CDF_min) * 255 / (N - CDF_min))"),
        54: ("Convolucao suave", comparison(base, convolution(base, SMOOTH_KERNEL)),
             f"Kernel media 3x3 (1/9):\n{SMOOTH_KERNEL * 9}"),
        55: ("Convolucao de nitidez", comparison(base, convolution(base, SHARPEN_KERNEL)),
             f"Kernel nitidez 3x3:\n{SHARPEN_KERNEL}"),
        56: ("Binarizacao", comparison(base, binary * 255),
             "Objeto = pixels com cinza < 128"),
        57: ("Binarizacao e esqueletizacao", comparison(binary * 255, skeleton(binary) * 255),
             "Afinamento iterativo sobre a mascara binaria (cinza < 128)"),
        48: ("Cisalhamento", comparison(base, shear(base, 0.35)),
             "Cisalhamento horizontal, matriz [[1, 0.35], [0, 1]], fundo preenchido com branco"),
    }


def object_bbox(gray, value=128, margin=12):
    """Caixa envolvente dos pixels escuros (objeto) com margem."""
    rows, cols = np.nonzero(gray < value)
    height, width = gray.shape
    top = max(rows.min() - margin, 0)
    bottom = min(rows.max() + margin + 1, height)
    left = max(cols.min() - margin, 0)
    right = min(cols.max() + margin + 1, width)
    return top, bottom, left, right


def integrated_pipeline(base):
    """Parte 3: a saida de cada etapa alimenta a seguinte."""
    blurred = convolution(base, SMOOTH_KERNEL)                 # [1] convolucao
    blurred_gray = to_gray(blurred)
    contrasted, lut = equalize_histogram(blurred_gray, return_lut=True)  # [2] histograma
    # limiar equivalente ao criterio cinza < 128 dps da equalizacao
    limit = int(lut[128]) + 1
    deformed = shear(contrasted, -0.20, fill=255)              # [3] deformacao
    top, bottom, left, right = object_bbox(deformed, limit)    # regiao de interesse
    region = deformed[top:bottom, left:right]
    zoomed = zoom_bilinear(region, 2)                          # [4] zoom
    binary = threshold(zoomed, limit)                          # [5] binarizacao
    final_skeleton = skeleton(binary)                          # [6] esqueleto

    marked = to_rgb(deformed).copy()
    marked[top:bottom, [left, left + 1, right - 2, right - 1]] = (220, 40, 40)
    marked[[top, top + 1, bottom - 2, bottom - 1], left:right] = (220, 40, 40)

    return {
        74: ("Integrado: suavizacao", comparison(base, blurred),
             "Kernel media 3x3 sobre a imagem original"),
        75: ("Integrado: histograma e contraste",
             grid_2x2(blurred_gray, contrasted,
                      histogram_image(histogram(blurred_gray), PANEL_W, 245),
                      histogram_image(histogram(contrasted), PANEL_W, 245)),
             "Equalizacao do histograma da imagem suavizada"),
        76: ("Integrado: deformacao", comparison(contrasted, deformed),
             "Cisalhamento horizontal, matriz [[1, -0.20], [0, 1]]"),
        78: ("Integrado: zoom", comparison(marked, zoomed),
             f"Regiao de interesse {right - left}x{bottom - top} px ampliada 2x (bilinear)"),
        77: ("Integrado: binarizacao", comparison(zoomed, binary * 255),
             f"Objeto = pixels com cinza < {limit} (equivale a < 128 antes da equalizacao)"),
        73: ("Integrado: esqueleto final", comparison(binary * 255, final_skeleton * 255),
             "Afinamento iterativo sobre a mascara binaria ampliada"),
    }


def build_all(base):
    modes = individual_demos(base)
    modes.update(integrated_pipeline(base))
    return modes


def main():
   #processa tudo antes de abrir, calcular a cada iteração tava lagando mt
    base = load_image("outsider-mark-GRAFICA.png")
    print("Processando imagens...")
    cache = build_all(base)
    print("Pronto.")

    if not glfw.init():
        raise RuntimeError("Nao foi possivel iniciar o GLFW")

    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(glfw.OPENGL_PROFILE, glfw.OPENGL_CORE_PROFILE)

    window = glfw.create_window(800, 500, "Trabalho 4 BIM - Processamento de Imagens", None, None)
    if not window:
        glfw.terminate()
        raise RuntimeError("Nao foi possivel criar a janela")

    glfw.make_context_current(window)

    program = compileProgram(
        compileShader(VERTEX_SHADER, GL_VERTEX_SHADER),
        compileShader(FRAGMENT_SHADER, GL_FRAGMENT_SHADER),
    )
    glUseProgram(program)

    vao = glGenVertexArrays(1)
    glBindVertexArray(vao)
    vbo = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, QUAD.nbytes, QUAD, GL_STATIC_DRAW)
    glVertexAttribPointer(0, 2, GL_FLOAT, GL_FALSE, 16, ctypes.c_void_p(0))
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, 16, ctypes.c_void_p(8))
    glEnableVertexAttribArray(1)

    print(CONTROLS)

    texture = create_texture(base)
    shown_key = None
    current_key = 49
    demo_order = [49, 50, 51, 52, 53, 54, 55, 56, 57, 48,
                  74, 75, 76, 78, 77, 73]
    right_pressed = False
    left_pressed = False

    while not glfw.window_should_close(window):
        glfw.poll_events()

        shortcut_map = {
            glfw.KEY_1: 49,
            glfw.KEY_2: 50,
            glfw.KEY_3: 51,
            glfw.KEY_4: 52,
            glfw.KEY_5: 53,
            glfw.KEY_6: 54,
            glfw.KEY_7: 55,
            glfw.KEY_8: 56,
            glfw.KEY_9: 57,
            glfw.KEY_0: 48,
            glfw.KEY_J: 74,
            glfw.KEY_K: 75,
            glfw.KEY_L: 76,
            glfw.KEY_N: 78,
            glfw.KEY_M: 77,
            glfw.KEY_I: 73,
        }

        for key, mode in shortcut_map.items():
            if glfw.get_key(window, key) == glfw.PRESS:
                current_key = mode

        right_now = glfw.get_key(window, glfw.KEY_RIGHT) == glfw.PRESS
        left_now = glfw.get_key(window, glfw.KEY_LEFT) == glfw.PRESS

        if right_now and not right_pressed:
            index = demo_order.index(current_key)
            current_key = demo_order[(index + 1) % len(demo_order)]
        if left_now and not left_pressed:
            index = demo_order.index(current_key)
            current_key = demo_order[(index - 1) % len(demo_order)]

        right_pressed = right_now
        left_pressed = left_now

        if glfw.get_key(window, glfw.KEY_ESCAPE) == glfw.PRESS:
            glfw.set_window_should_close(window, True)

        if current_key != shown_key:
            title, display, info = cache[current_key]
            page = demo_order.index(current_key) + 1
            glfw.set_window_title(window, f"{page}/{len(demo_order)} - {title}")
            print(f"\n[{page}/{len(demo_order)}] {title}\n{info}")
            update_texture(texture, display)
            shown_key = current_key

        width, height = glfw.get_framebuffer_size(window)
        glViewport(0, 0, width, height)
        glClearColor(0.05, 0.05, 0.08, 1.0)
        glClear(GL_COLOR_BUFFER_BIT)
        glBindTexture(GL_TEXTURE_2D, texture)
        glDrawArrays(GL_TRIANGLES, 0, 6)
        glfw.swap_buffers(window)

    glDeleteTextures(1, [texture])
    glfw.terminate()


if __name__ == "__main__":
    main()