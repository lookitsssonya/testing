import pygame

from snake_game import Game, GameState

CELL_SIZE = 30
COLORS = {
    "background": (20, 20, 30),
    "grid": (40, 40, 50),
    "snake_head": (0, 255, 100),
    "snake_body": (0, 180, 70),
    "apple": (255, 60, 60),
    "bonus": (255, 215, 0),
    "text": (255, 255, 255),
    "game_over": (255, 50, 50),
    "pause": (255, 200, 0),
}


class GameView:
    def __init__(self, width: int, height: int):
        pygame.init()
        self.width = width
        self.height = height
        self.screen_width = width * CELL_SIZE
        self.screen_height = height * CELL_SIZE + 60
        self.screen = pygame.display.set_mode(
            (self.screen_width, self.screen_height)
        )
        pygame.display.set_caption("Игра «Змейка»")

        self.font = pygame.font.Font(None, 30)
        self.big_font = pygame.font.Font(None, 60)

    def render(self, game: Game) -> None:
        self.screen.fill(COLORS["background"])
        self._draw_grid()
        self._draw_snake(game.snake)
        self._draw_food(game.food)
        self._draw_panel(game)

        if game.get_state() == GameState.GAME_OVER:
            self._draw_game_over(game)
        elif game.get_state() == GameState.PAUSED:
            self._draw_pause()

        pygame.display.flip()

    def _draw_grid(self) -> None:
        for x in range(self.width + 1):
            pygame.draw.line(
                self.screen,
                COLORS["grid"],
                (x * CELL_SIZE, 0),
                (x * CELL_SIZE, self.height * CELL_SIZE),
            )
        for y in range(self.height + 1):
            pygame.draw.line(
                self.screen,
                COLORS["grid"],
                (0, y * CELL_SIZE),
                (self.width * CELL_SIZE, y * CELL_SIZE),
            )

    def _draw_snake(self, snake) -> None:
        for i, pos in enumerate(snake.get_body()):
            rect = pygame.Rect(
                pos.x * CELL_SIZE + 2,
                pos.y * CELL_SIZE + 2,
                CELL_SIZE - 4,
                CELL_SIZE - 4,
            )
            color = COLORS["snake_head"] if i == 0 else COLORS["snake_body"]
            pygame.draw.rect(self.screen, color, rect, border_radius=5)

            if i == 0:
                eye_size = 4
                eye_offset = 8
                pygame.draw.circle(
                    self.screen,
                    (255, 255, 255),
                    (rect.x + eye_offset, rect.y + eye_offset),
                    eye_size,
                )
                pygame.draw.circle(
                    self.screen,
                    (255, 255, 255),
                    (rect.x + CELL_SIZE - eye_offset, rect.y + eye_offset),
                    eye_size,
                )

    def _draw_food(self, food) -> None:
        food_pos = food.get_position()
        if food_pos:
            rect = pygame.Rect(
                food_pos.x * CELL_SIZE + 4,
                food_pos.y * CELL_SIZE + 4,
                CELL_SIZE - 8,
                CELL_SIZE - 8,
            )
            color = (
                COLORS["bonus"]
                if food.type.name == "BONUS"
                else COLORS["apple"]
            )
            pygame.draw.circle(
                self.screen, color, rect.center, CELL_SIZE // 2 - 4
            )

    def _draw_panel(self, game: Game) -> None:
        panel_y = self.height * CELL_SIZE
        pygame.draw.rect(
            self.screen, (30, 30, 40), (0, panel_y, self.screen_width, 60)
        )

        score_text = self.font.render(
            f"Счёт: {game.get_score()}", True, COLORS["text"]
        )
        self.screen.blit(score_text, (10, panel_y + 10))

        length_text = self.font.render(
            f"Длина: {len(game.snake.get_body())}", True, COLORS["text"]
        )
        self.screen.blit(length_text, (10, panel_y + 35))

        state_text = self.font.render(
            f"{game.get_state().name}", True, COLORS["text"]
        )
        self.screen.blit(state_text, (self.screen_width - 150, panel_y + 20))

    def _draw_game_over(self, game: Game) -> None:
        overlay = pygame.Surface(
            (self.screen_width, self.height * CELL_SIZE)
        )
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        text = self.big_font.render("GAME OVER", True, COLORS["game_over"])
        self.screen.blit(
            text,
            text.get_rect(
                center=(
                    self.screen_width // 2,
                    self.height * CELL_SIZE // 2 - 30,
                )
            ),
        )

        score = self.font.render(
            f"Итоговый счёт: {game.get_score()}", True, COLORS["text"]
        )
        self.screen.blit(
            score,
            score.get_rect(
                center=(
                    self.screen_width // 2,
                    self.height * CELL_SIZE // 2 + 30,
                )
            ),
        )

        hint = self.font.render(
            "R - рестарт, ESC - выход", True, COLORS["text"]
        )
        self.screen.blit(
            hint,
            hint.get_rect(
                center=(
                    self.screen_width // 2,
                    self.height * CELL_SIZE // 2 + 70,
                )
            ),
        )

    def _draw_pause(self) -> None:
        text = self.big_font.render("ПАУЗА", True, COLORS["pause"])
        self.screen.blit(
            text,
            text.get_rect(
                center=(
                    self.screen_width // 2,
                    self.height * CELL_SIZE // 2,
                )
            ),
        )

        hint = self.font.render("P - продолжить", True, COLORS["text"])
        self.screen.blit(
            hint,
            hint.get_rect(
                center=(
                    self.screen_width // 2,
                    self.height * CELL_SIZE // 2 + 50,
                )
            ),
        )
