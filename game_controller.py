import pygame

from game_view import GameView
from snake_game import Direction, Game, GameState


class GameController:
    def __init__(self, model: Game, view: GameView, fps: int = 10):
        self.model = model
        self.view = view
        self.fps = fps
        self.running = True
        self.clock = pygame.time.Clock()

    def run(self) -> None:
        while self.running:
            self._handle_events()
            self._update_model()
            self.view.render(self.model)
            self.clock.tick(self.fps)

        pygame.quit()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)

    def _handle_keydown(self, key: int) -> None:
        if key == pygame.K_ESCAPE:
            self.running = False
        elif key in (pygame.K_w, pygame.K_UP):
            self.model.handle_input(Direction.UP)
        elif key in (pygame.K_s, pygame.K_DOWN):
            self.model.handle_input(Direction.DOWN)
        elif key in (pygame.K_a, pygame.K_LEFT):
            self.model.handle_input(Direction.LEFT)
        elif key in (pygame.K_d, pygame.K_RIGHT):
            self.model.handle_input(Direction.RIGHT)
        elif key == pygame.K_p:
            self.model.pause()
        elif key == pygame.K_r:
            self.model.restart()

    def _update_model(self) -> None:
        if self.model.get_state() == GameState.RUNNING:
            self.model.update()
