import pygame
import random
import json
import os

# Inicialização do Pygame
pygame.init()

# Cores - Paleta moderna
COLORS = {
    'bg': (20, 30, 40),  # Azul escuro moderno
    'snake': (46, 204, 113),  # Verde vibrante
    'snake_head': (39, 174, 96),  # Verde mais escuro para cabeça
    'food': (231, 76, 60),  # Vermelho vibrante
    'special_food': (241, 196, 15),  # Dourado para comida especial
    'text': (236, 240, 241),  # Branco suave
    'ui': (52, 73, 94),  # Azul acinzentado
    'button': (41, 128, 185),  # Azul
    'button_hover': (52, 152, 219),  # Azul mais claro
    'danger': (192, 57, 43),  # Vermelho escuro
    'wall': (127, 140, 141)  # Cinza para paredes
}

# Configurações da tela
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Estados do jogo
MENU = 0
PLAYING = 1
PAUSED = 2
GAME_OVER = 3
SETTINGS = 4
HIGH_SCORES = 5


class Sound:
    def __init__(self):
        self.sounds = {}
        try:
            # Criar sons simples usando tons
            self.sounds['eat'] = pygame.mixer.Sound
            self.sounds['game_over'] = pygame.mixer.Sound
            self.sounds['special'] = pygame.mixer.Sound
        except:
            self.sounds = {}

    def play(self, sound_name):
        if sound_name in self.sounds:
            try:
                self.sounds[sound_name].play()
            except:
                pass


class Button:
    def __init__(self, x, y, width, height, text, font):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.hovered = False

    def draw(self, screen):
        color = COLORS['button_hover'] if self.hovered else COLORS['button']
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, COLORS['text'], self.rect, 2, border_radius=10)

        text_surface = self.font.render(self.text, True, COLORS['text'])
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                return True
        return False


class SnakeGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game - Enhanced Edition")
        self.clock = pygame.time.Clock()

        # Fontes
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)

        # Som
        self.sound = Sound()

        # Estado do jogo
        self.state = MENU
        self.difficulty = 'Normal'  # Easy, Normal, Hard
        self.sound_enabled = True

        # Configurações de dificuldade (velocidades muito menores)
        self.difficulty_settings = {
            'Fácil': {'speed': 4, 'walls': False, 'special_food_chance': 0.3},
            'Normal': {'speed': 6, 'walls': False, 'special_food_chance': 0.2},
            'Difícil': {'speed': 8, 'walls': True, 'special_food_chance': 0.1}
        }

        # Inicializar jogo
        self.reset_game()
        self.load_high_scores()

        # Botões do menu
        self.create_menu_buttons()

    def create_menu_buttons(self):
        button_width = 200
        button_height = 50
        center_x = SCREEN_WIDTH // 2 - button_width // 2

        self.menu_buttons = [
            Button(center_x, 250, button_width, button_height, "Jogar", self.font_medium),
            Button(center_x, 320, button_width, button_height, "Configurações", self.font_medium),
            Button(center_x, 390, button_width, button_height, "Recordes", self.font_medium),
            Button(center_x, 460, button_width, button_height, "Sair", self.font_medium),
        ]

        self.settings_buttons = [
            Button(center_x, 250, button_width, button_height, f"Dificuldade: {self.difficulty}", self.font_medium),
            Button(center_x, 320, button_width, button_height, f"Som: {'On' if self.sound_enabled else 'Off'}",
                   self.font_medium),
            Button(center_x, 390, button_width, button_height, "Voltar", self.font_medium),
        ]

        self.game_over_buttons = [
            Button(center_x, 350, button_width, button_height, "Jogar Novamente", self.font_medium),
            Button(center_x, 420, button_width, button_height, "Menu Principal", self.font_medium),
        ]

    def reset_game(self):
        self.snake = [[GRID_WIDTH // 2, GRID_HEIGHT // 2]]
        self.direction = [0, 0]  # Cobra parada no início
        self.game_started = False  # Jogo só começa quando apertar uma tecla
        self.special_food = None
        self.special_food_timer = 0
        self.score = 0
        self.game_speed = self.difficulty_settings[self.difficulty]['speed']
        self.move_timer = 0  # Contador para controlar velocidade

        # Paredes (apenas em modo difícil)
        self.walls = []
        if self.difficulty_settings[self.difficulty]['walls']:
            self.generate_walls()

        # Gerar comida após inicializar paredes
        self.food = self.generate_food()

    def generate_food(self):
        attempts = 0
        while attempts < 100:  # Evitar loop infinito
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(2, GRID_HEIGHT - 1)  # y=2 para não sobrepor a UI
            if ([x, y] not in self.snake and
                    [x, y] not in self.walls and
                    [x, y] != getattr(self, 'special_food', None)):
                return [x, y]
            attempts += 1
        # Se não encontrar posição, coloca em local seguro
        return [GRID_WIDTH // 2 + 3, GRID_HEIGHT // 2]

    def generate_special_food(self):
        if random.random() < self.difficulty_settings[self.difficulty]['special_food_chance']:
            attempts = 0
            while attempts < 100:
                x = random.randint(0, GRID_WIDTH - 1)
                y = random.randint(2, GRID_HEIGHT - 1)
                if ([x, y] not in self.snake and
                        [x, y] != self.food and
                        [x, y] not in self.walls):
                    return [x, y]
                attempts += 1
        return None

    def generate_walls(self):
        # Gerar paredes aleatórias
        wall_count = random.randint(5, 10)
        for _ in range(wall_count):
            x = random.randint(2, GRID_WIDTH - 3)
            y = random.randint(2, GRID_HEIGHT - 3)
            if [x, y] not in self.snake and [x, y] != self.food:
                self.walls.append([x, y])

    def handle_input(self, event):
        if self.state == PLAYING:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and self.direction != [0, 1]:
                    self.direction = [0, -1]
                    self.game_started = True
                elif event.key == pygame.K_DOWN and self.direction != [0, -1]:
                    self.direction = [0, 1]
                    self.game_started = True
                elif event.key == pygame.K_LEFT and self.direction != [1, 0]:
                    self.direction = [-1, 0]
                    self.game_started = True
                elif event.key == pygame.K_RIGHT and self.direction != [-1, 0]:
                    self.direction = [1, 0]
                    self.game_started = True
                elif event.key == pygame.K_SPACE:
                    self.state = PAUSED

        elif self.state == PAUSED:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.state = PLAYING
                elif event.key == pygame.K_ESCAPE:
                    self.state = MENU

    def update_game(self):
        if self.state != PLAYING or not self.game_started:
            return

        # Controle de velocidade - só move a cobra a cada X frames
        self.move_timer += 1
        if self.move_timer < (60 // self.game_speed):  # 60 FPS dividido pela velocidade
            return

        self.move_timer = 0  # Reset do timer

        # Mover cobra apenas se o jogo começou
        head = [self.snake[0][0] + self.direction[0],
                self.snake[0][1] + self.direction[1]]

        # Verificar colisões com paredes da tela
        if (head[0] < 0 or head[0] >= GRID_WIDTH or
                head[1] < 0 or head[1] >= GRID_HEIGHT):
            self.game_over()
            return

        # Verificar colisão com o próprio corpo
        if head in self.snake:
            self.game_over()
            return

        # Verificar colisão com paredes
        if head in self.walls:
            self.game_over()
            return

        self.snake.insert(0, head)

        # Verificar se comeu comida normal
        if head == self.food:
            self.score += 10
            print(f"Comida consumida! Nova comida em: {self.food}")  # Debug
            self.food = self.generate_food()
            print(f"Nova comida gerada em: {self.food}")  # Debug
            if self.sound_enabled:
                self.sound.play('eat')

            # Chance de gerar comida especial
            if not self.special_food and random.random() < 0.3:
                self.special_food = self.generate_special_food()
                self.special_food_timer = 300  # 5 segundos a 60fps

        # Verificar se comeu comida especial
        elif self.special_food and head == self.special_food:
            self.score += 50
            self.special_food = None
            self.special_food_timer = 0
            if self.sound_enabled:
                self.sound.play('special')

        else:
            # Remove a cauda se não comeu nada
            self.snake.pop()

        # Atualizar timer da comida especial
        if self.special_food_timer > 0:
            self.special_food_timer -= 1
            if self.special_food_timer <= 0:
                self.special_food = None

    def game_over(self):
        self.state = GAME_OVER
        if self.sound_enabled:
            self.sound.play('game_over')
        self.save_score()

    def draw_grid(self):
        # Desenhar grade sutil
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, (30, 40, 50), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, (30, 40, 50), (0, y), (SCREEN_WIDTH, y))

    def draw_snake(self):
        for i, segment in enumerate(self.snake):
            x, y = segment[0] * GRID_SIZE, segment[1] * GRID_SIZE
            color = COLORS['snake_head'] if i == 0 else COLORS['snake']

            # Desenhar segmento com bordas arredondadas
            pygame.draw.rect(self.screen, color,
                             (x + 2, y + 2, GRID_SIZE - 4, GRID_SIZE - 4),
                             border_radius=5)

            # Adicionar brilho na cabeça
            if i == 0:
                pygame.draw.circle(self.screen, (255, 255, 255, 100),
                                   (x + GRID_SIZE // 2, y + GRID_SIZE // 2), 3)

    def draw_food(self):
        # Comida normal - sempre vermelha e visível
        if self.food:
            x, y = self.food[0] * GRID_SIZE, self.food[1] * GRID_SIZE
            # Desenhar um círculo mais visível
            pygame.draw.circle(self.screen, COLORS['food'],
                               (x + GRID_SIZE // 2, y + GRID_SIZE // 2), GRID_SIZE // 2 - 2)
            # Adicionar borda branca para destaque
            pygame.draw.circle(self.screen, COLORS['text'],
                               (x + GRID_SIZE // 2, y + GRID_SIZE // 2), GRID_SIZE // 2 - 2, 2)

        # Comida especial com efeito pulsante
        if self.special_food:
            x, y = self.special_food[0] * GRID_SIZE, self.special_food[1] * GRID_SIZE
            pulse = abs(pygame.time.get_ticks() % 1000 - 500) / 500.0
            radius = int((GRID_SIZE // 2 - 2) * (0.8 + 0.4 * pulse))
            pygame.draw.circle(self.screen, COLORS['special_food'],
                               (x + GRID_SIZE // 2, y + GRID_SIZE // 2), radius)
            pygame.draw.circle(self.screen, COLORS['text'],
                               (x + GRID_SIZE // 2, y + GRID_SIZE // 2), radius, 2)

    def draw_walls(self):
        for wall in self.walls:
            x, y = wall[0] * GRID_SIZE, wall[1] * GRID_SIZE
            pygame.draw.rect(self.screen, COLORS['wall'],
                             (x, y, GRID_SIZE, GRID_SIZE))

    def draw_ui(self):
        # Barra superior com informações
        pygame.draw.rect(self.screen, COLORS['ui'], (0, 0, SCREEN_WIDTH, 40))

        # Pontuação
        score_text = self.font_medium.render(f"Pontuação: {self.score}", True, COLORS['text'])
        self.screen.blit(score_text, (10, 8))

        # Comprimento da cobra
        length_text = self.font_medium.render(f"Tamanho: {len(self.snake)}", True, COLORS['text'])
        self.screen.blit(length_text, (250, 8))

        # Dificuldade
        diff_text = self.font_medium.render(f"Dificuldade: {self.difficulty}", True, COLORS['text'])
        self.screen.blit(diff_text, (450, 8))

        # Timer da comida especial
        if self.special_food_timer > 0:
            timer_text = self.font_small.render(f"Especial: {self.special_food_timer // 60 + 1}s",
                                                True, COLORS['special_food'])
            self.screen.blit(timer_text, (650, 12))

        # Debug - posição da comida (remover depois)
        if self.food:
            debug_text = self.font_small.render(f"Comida: ({self.food[0]}, {self.food[1]})",
                                                True, COLORS['text'])
            self.screen.blit(debug_text, (10, SCREEN_HEIGHT - 25))

    def draw_menu(self):
        self.screen.fill(COLORS['bg'])

        # Título
        title = self.font_large.render("SNAKE GAME", True, COLORS['text'])
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)

        subtitle = self.font_medium.render("Enhanced Edition", True, COLORS['snake'])
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 190))
        self.screen.blit(subtitle, subtitle_rect)

        # Botões
        for button in self.menu_buttons:
            button.draw(self.screen)

    def draw_settings(self):
        self.screen.fill(COLORS['bg'])

        # Título
        title = self.font_large.render("CONFIGURAÇÕES", True, COLORS['text'])
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(title, title_rect)

        # Atualizar texto dos botões
        self.settings_buttons[0].text = f"Dificuldade: {self.difficulty}"
        self.settings_buttons[1].text = f"Som: {'Ligado' if self.sound_enabled else 'Desligado'}"

        # Botões
        for button in self.settings_buttons:
            button.draw(self.screen)

    def draw_game_over(self):
        # Overlay semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        # Game Over
        game_over_text = self.font_large.render("GAME OVER", True, COLORS['danger'])
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, 200))
        self.screen.blit(game_over_text, game_over_rect)

        # Pontuação final
        final_score = self.font_medium.render(f"Pontuação Final: {self.score}", True, COLORS['text'])
        final_score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, 260))
        self.screen.blit(final_score, final_score_rect)

        # Record pessoal
        if self.high_scores:
            best = max(self.high_scores)
            if self.score >= best:
                new_record = self.font_medium.render("NOVO RECORDE!", True, COLORS['special_food'])
                new_record_rect = new_record.get_rect(center=(SCREEN_WIDTH // 2, 300))
                self.screen.blit(new_record, new_record_rect)

        # Botões
        for button in self.game_over_buttons:
            button.draw(self.screen)

    def draw_paused(self):
        # Overlay semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        # Texto de pausa
        paused_text = self.font_large.render("PAUSADO", True, COLORS['text'])
        paused_rect = paused_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(paused_text, paused_rect)

        instruction = self.font_medium.render("Pressione ESPAÇO para continuar", True, COLORS['text'])
        instruction_rect = instruction.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(instruction, instruction_rect)

        menu_instruction = self.font_small.render("Pressione ESC para voltar ao menu", True, COLORS['text'])
        menu_rect = menu_instruction.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
        self.screen.blit(menu_instruction, menu_rect)

    def draw_high_scores(self):
        self.screen.fill(COLORS['bg'])

        title = self.font_large.render("RECORDES", True, COLORS['text'])
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)

        if self.high_scores:
            sorted_scores = sorted(self.high_scores, reverse=True)[:10]
            for i, score in enumerate(sorted_scores):
                score_text = self.font_medium.render(f"{i + 1}. {score} pontos", True, COLORS['text'])
                y_pos = 180 + i * 35
                score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, y_pos))
                self.screen.blit(score_text, score_rect)
        else:
            no_scores = self.font_medium.render("Nenhum recorde ainda", True, COLORS['text'])
            no_scores_rect = no_scores.get_rect(center=(SCREEN_WIDTH // 2, 250))
            self.screen.blit(no_scores, no_scores_rect)

        # Instrução para voltar
        back_instruction = self.font_small.render("Pressione ESC para voltar", True, COLORS['text'])
        back_rect = back_instruction.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        self.screen.blit(back_instruction, back_rect)

    def handle_menu_events(self, event):
        for i, button in enumerate(self.menu_buttons):
            if button.handle_event(event):
                if i == 0:  # Jogar
                    self.reset_game()
                    self.state = PLAYING
                elif i == 1:  # Configurações
                    self.state = SETTINGS
                elif i == 2:  # Recordes
                    self.state = HIGH_SCORES
                elif i == 3:  # Sair
                    return False
        return True

    def handle_settings_events(self, event):
        for i, button in enumerate(self.settings_buttons):
            if button.handle_event(event):
                if i == 0:  # Dificuldade
                    difficulties = ['Fácil', 'Normal', 'Difícil']
                    current_index = difficulties.index(self.difficulty)
                    self.difficulty = difficulties[(current_index + 1) % len(difficulties)]
                elif i == 1:  # Som
                    self.sound_enabled = not self.sound_enabled
                elif i == 2:  # Voltar
                    self.state = MENU

    def handle_game_over_events(self, event):
        for i, button in enumerate(self.game_over_buttons):
            if button.handle_event(event):
                if i == 0:  # Jogar Novamente
                    self.reset_game()
                    self.state = PLAYING
                elif i == 1:  # Menu Principal
                    self.state = MENU

    def load_high_scores(self):
        try:
            if os.path.exists('snake_scores.json'):
                with open('snake_scores.json', 'r') as f:
                    self.high_scores = json.load(f)
            else:
                self.high_scores = []
        except:
            self.high_scores = []

    def save_score(self):
        try:
            self.high_scores.append(self.score)
            # Manter apenas os 50 melhores scores
            self.high_scores = sorted(self.high_scores, reverse=True)[:50]
            with open('snake_scores.json', 'w') as f:
                json.dump(self.high_scores, f)
        except:
            pass

    def run(self):
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                # Navegação geral
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.state == HIGH_SCORES or self.state == SETTINGS:
                            self.state = MENU
                        elif self.state == PLAYING:
                            self.state = PAUSED

                # Controles específicos por estado
                if self.state == MENU:
                    running = self.handle_menu_events(event)
                elif self.state == SETTINGS:
                    self.handle_settings_events(event)
                elif self.state == GAME_OVER:
                    self.handle_game_over_events(event)
                else:
                    self.handle_input(event)

            # Atualizar jogo
            self.update_game()

            # Desenhar
            if self.state == MENU:
                self.draw_menu()
            elif self.state == SETTINGS:
                self.draw_settings()
            elif self.state == HIGH_SCORES:
                self.draw_high_scores()
            elif self.state == PLAYING:
                self.screen.fill(COLORS['bg'])
                self.draw_grid()
                self.draw_walls()
                self.draw_food()
                self.draw_snake()
                self.draw_ui()

                # Mostrar instruções se o jogo não começou
                if not self.game_started:
                    instruction = self.font_medium.render("Use as SETAS para começar!", True, COLORS['text'])
                    instruction_rect = instruction.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                    overlay = pygame.Surface((instruction_rect.width + 40, instruction_rect.height + 20))
                    overlay.set_alpha(180)
                    overlay.fill(COLORS['ui'])
                    overlay_rect = overlay.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                    self.screen.blit(overlay, overlay_rect)
                    self.screen.blit(instruction, instruction_rect)
            elif self.state == PAUSED:
                self.screen.fill(COLORS['bg'])
                self.draw_grid()
                self.draw_walls()
                self.draw_food()
                self.draw_snake()
                self.draw_ui()
                self.draw_paused()
            elif self.state == GAME_OVER:
                self.screen.fill(COLORS['bg'])
                self.draw_grid()
                self.draw_walls()
                self.draw_food()
                self.draw_snake()
                self.draw_ui()
                self.draw_game_over()

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()


if __name__ == "__main__":
    game = SnakeGame()
    game.run()