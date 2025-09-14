# ❤️ Coração com Estrelas - Animação em Python

Um programa em Python que cria uma animação artística de um coração formado por múltiplas camadas coloridas, rodeado por estrelas em um fundo escuro.

## ✨ Características

- **Desenho Matemático**: O coração é gerado através de equações paramétricas
- **Efeito de Camadas**: Múltiplas camadas com gradiente de cores (vermelho para azul)
- **Céu Estrelado**: Fundo com estrelas coloridas aleatórias
- **Personalizável**: Mensagem personalizável com nome do autor
- **Animação Suave**: Desenho contínuo com Turtle Graphics

## 🛠️ Tecnologias Utilizadas

- **Python 3**: Linguagem de programação
- **Turtle Graphics**: Biblioteca gráfica para desenhos e animações
- **Math Module**: Para cálculos matemáticos das formas
- **Random Module**: Para geração aleatória de estrelas

## 📋 Pré-requisitos

- Python 3.x instalado
- Biblioteca Turtle (incluída na instalação padrão do Python)

## 🚀 Como Executar

1. Certifique-se de ter o Python instalado:
```bash
python --version
```

2. Salve o código em um arquivo `heart.py`

3. Execute o programa:
```bash
python heart.py
```

4. Aguarde a animação completar e observe a janela gráfica

## ⚙️ Personalização

### Modificar o Nome do Autor
Altere o parâmetro na função `write_author()`:
```python
write_author(pen, "Seu Nome")
```

### Ajustar as Camadas do Coração
Modifique o parâmetro `layers`:
```python
draw_heart(pen, layers=15, step_size=2, scale=1)
```

### Alterar o Número de Estrelas
Ajuste o parâmetro em `draw_background_stars()`:
```python
draw_background_stars(pen, 100)  # 100 estrelas
```

### Mudar Cores do Gradiente
Edite os valores RGB na função `draw_heart()`:
```python
r = int((i / layers) * 255)    # Vermelho
g = int((i / layers) * 100)    # Verde (exemplo)
b = int((1 - i / layers) * 255) # Azul
```

## 🎨 Estrutura do Código

- `setup_screen()`: Configura a janela de exibição
- `setup_turtle()`: Prepara a caneta para desenhar
- `heart()`: Função paramétrica que define a forma do coração
- `draw_heart()`: Desenha as camadas do coração
- `draw_star()`: Desenha estrelas individuais
- `draw_background_stars()`: Cria o céu estrelado
- `write_author()`: Adiciona texto personalizado

## 📝 Licença

Este projeto é de código aberto e pode ser utilizado para fins educacionais e pessoais.

## 💡 Ideias de Expansão

- Adicionar animação de piscar para as estrelas
- Criar múltiplos corações em posições diferentes
- Adicionar interatividade com cliques do mouse
- Implementar cores que mudam com o tempo
- Exportar a imagem resultante

---

⭐ Este projeto demonstra como combinar matemática, programação e arte para criar visualizações bonitas e significativas!
