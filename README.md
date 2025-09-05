# 🐍 Snake Game - Enhanced Edition

Um jogo da cobrinha moderno e completo desenvolvido em Python usando Pygame, com interface moderna, múltiplos níveis de dificuldade e sistema de recordes.

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame-2.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🎮 Características

### ✨ Funcionalidades Principais
- **Interface Moderna**: Design clean com paleta de cores contemporânea
- **Menu Interativo**: Sistema completo de navegação com botões responsivos
- **3 Níveis de Dificuldade**: Fácil, Normal e Difícil
- **Sistema de Recordes**: Salva automaticamente os melhores scores
- **Comida Especial**: Itens dourados que aparecem temporariamente e valem mais pontos
- **Paredes**: Obstáculos adicionais no modo difícil
- **Sistema de Pausa**: Pause e retome o jogo a qualquer momento
- **Efeitos Visuais**: Animações suaves e efeitos de brilho

### 🎯 Modos de Jogo
- **Fácil**: Velocidade reduzida, sem paredes, maior chance de comida especial
- **Normal**: Velocidade moderada, sem paredes
- **Difícil**: Velocidade alta, paredes aleatórias, menor chance de comida especial

### 🎨 Visual
- Grade sutil para melhor orientação
- Cobra com cabeça destacada e efeitos de brilho
- Comida especial com efeito pulsante
- Interface de usuário informativa com pontuação, tamanho da cobra e timer
- Transições suaves entre estados

## 🚀 Como Executar

### Pré-requisitos
- Python 3.7 ou superior
- Pygame 2.0 ou superior

### Instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/snake-game-enhanced.git
   cd snake-game-enhanced
   ```

2. **Instale as dependências:**
   ```bash
   pip install pygame
   ```

3. **Execute o jogo:**
   ```bash
   python snake.py
   ```

## 🎮 Controles

### Durante o Jogo
- **Setas Direcionais**: Controlar a cobra
- **Espaço**: Pausar/Despausar o jogo
- **ESC**: Voltar ao menu (quando pausado)

### Navegação
- **Mouse**: Interagir com botões nos menus
- **ESC**: Voltar ao menu anterior

## 🏆 Sistema de Pontuação

- **Comida Normal**: 10 pontos
- **Comida Especial**: 50 pontos (aparece temporariamente)
- **Objetivo**: Cresça a cobra coletando comida e evite colisões

## 📁 Estrutura do Projeto

```
snake-game-enhanced/
├── snake.py              # Arquivo principal do jogo
├── snake_scores.json     # Arquivo de recordes (gerado automaticamente)
├── README.md             # Este arquivo
└── requirements.txt      # Dependências (opcional)
```

## ⚙️ Configurações Técnicas

### Especificações da Tela
- **Resolução**: 800x600 pixels
- **Grid**: 20x20 pixels por célula
- **FPS**: 60 frames por segundo

### Configurações de Dificuldade
| Dificuldade | Velocidade | Paredes | Chance Comida Especial |
|-------------|------------|---------|------------------------|
| Fácil       | 4 FPS      | Não     | 30%                    |
| Normal      | 6 FPS      | Não     | 20%                    |
| Difícil     | 8 FPS      | Sim     | 10%                    |

## 🛠️ Recursos Técnicos

### Classes Principais
- **`SnakeGame`**: Classe principal que gerencia todos os estados do jogo
- **`Button`**: Classe para criação de botões interativos
- **`Sound`**: Sistema de som (implementação básica)

### Estados do Jogo
- `MENU`: Menu principal
- `PLAYING`: Jogando
- `PAUSED`: Pausado
- `GAME_OVER`: Fim de jogo
- `SETTINGS`: Configurações
- `HIGH_SCORES`: Recordes

## 🎨 Paleta de Cores

```python
COLORS = {
    'bg': (20, 30, 40),          # Fundo azul escuro
    'snake': (46, 204, 113),     # Verde vibrante
    'snake_head': (39, 174, 96), # Verde escuro (cabeça)
    'food': (231, 76, 60),       # Vermelho vibrante
    'special_food': (241, 196, 15), # Dourado
    'text': (236, 240, 241),     # Branco suave
    'ui': (52, 73, 94),          # Azul acinzentado
    'button': (41, 128, 185),    # Azul botões
    'button_hover': (52, 152, 219), # Azul hover
}
```

## 🚧 Futuras Melhorias

- [ ] Sistema de som completo com efeitos sonoros
- [ ] Multiplicador online
- [ ] Diferentes tipos de power-ups
- [ ] Temas visuais alternativos
- [ ] Sistema de conquistas
- [ ] Modo survival com obstáculos dinâmicos

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se livre para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abrir um Pull Request

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

Desenvolvido com ❤️ usando Python e Pygame.

---

### 📞 Suporte

Se você encontrar algum bug ou tiver sugestões, por favor abra uma [issue](https://github.com/seu-usuario/snake-game-enhanced/issues).

**Divirta-se jogando! 🎮🐍**
