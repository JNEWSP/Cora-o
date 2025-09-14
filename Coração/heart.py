import math
import turtle
import random

def setup_screen(bg_color="black"):
    """Configura a tela do Turtle."""
    window = turtle.Screen()
    window.bgcolor(bg_color)
    return window

def setup_turtle(speed=0):
    """Configura o Turtle."""
    pen = turtle.Turtle()
    pen.speed(speed)  # Fastest drawing speed
    return pen

def heart(t):
    """Define a forma do coração."""
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    return x, y

def draw_heart(pen, layers=10, step_size=2, scale=1):
    """Desenha o padrão de coração com o número de camadas especificado."""
    pen.penup()
    for i in range(layers):  # Camadas do coração
        pen.goto(0, 0)  # Redefine a posição
        pen.pendown()
        
        # Calcula a cor RGB para cada camada
        r = int((i / layers) * 255)  # Vermelho
        g = 0  # Verde
        b = int((1 - i / layers) * 255)  # Azul
        pen.color(r / 255, g / 255, b / 255)  # Define a cor do lápis com valores normalizados

        for t in range(0, 100, step_size):  # Passo para reduzir pontos
            x, y = heart(t / 10)
            pen.goto(x * (i + 1) * scale, y * (i + 1) * scale)
        pen.penup()

def write_author(pen, author="João"):
    """Escreve o nome do autor na tela."""
    pen.goto(0, -200)  # Move o lápis para baixo do coração
    pen.color("yellow")  # Define a cor do texto como amarelo
    pen.write(f"Autor: {author}", align="center", font=("Arial", 16, "normal"))  # Escreve o nome do autor
    pen.goto(0, -220)  # Move para a próxima linha
    pen.write(":)", align="center", font=("Arial", 16, "normal"))  # Mensagem personalizada

def draw_star(pen, x, y, size):
    """Desenha uma estrela em uma posição específica com cor aleatória."""
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    
    # Gera uma cor aleatória para a estrela
    r = random.random()
    g = random.random()
    b = random.random()
    pen.color(r, g, b)
    
    pen.begin_fill()
    for _ in range(5):
        pen.forward(size)
        pen.right(144)  # Ângulo para formar a estrela
    pen.end_fill()

def draw_background_stars(pen, count):
    """Desenha estrelas de fundo em posições aleatórias."""
    for _ in range(count):
        x = random.randint(-400, 400)
        y = random.randint(-400, 400)
        draw_star(pen, x, y, random.randint(5, 15))  # Tamanho aleatório para estrelas de fundo

def main():
    """Função principal para executar o programa."""
    window = setup_screen()
    pen = setup_turtle()

    draw_background_stars(pen, 50)  # Desenha 50 estrelas de fundo
    pen.clear()  # Limpa a tela antes de desenhar o coração
    draw_background_stars(pen, 50)  # Desenha estrelas de fundo novamente
    draw_heart(pen, layers=10, step_size=2, scale=1)  # Desenha o coração
    write_author(pen)  # Escreve o autor e a mensagem

    # Aguarda alguns segundos antes de fechar
    turtle.done()  # Mantém a janela aberta até que seja fechada manualmente

if __name__ == "__main__":
    main()