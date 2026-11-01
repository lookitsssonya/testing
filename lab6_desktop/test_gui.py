import os

import pytest

os.environ["SDL_VIDEODRIVER"] = "dummy"

try:
    import pygame

    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False


@pytest.mark.skipif(not PYGAME_AVAILABLE, reason="Pygame не установлен")
class TestGUI:
    @pytest.fixture(autouse=True)
    def setup_pygame(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 660))
        yield
        pygame.quit()

    def test_window_creation(self):
        assert self.screen is not None
        assert self.screen.get_size() == (800, 660)

    def test_window_title(self):
        pygame.display.set_caption("Игра «Змейка»")

        assert pygame.display.get_caption()[0] == "Игра «Змейка»"

    def test_screen_fill(self):
        self.screen.fill((20, 20, 30))
        pixel = self.screen.get_at((0, 0))

        assert pixel[:3] == (20, 20, 30)

    def test_draw_grid(self):
        self.screen.fill((20, 20, 30))
        cell_size = 30

        for x in range(0, 800, cell_size):
            pygame.draw.line(self.screen, (40, 40, 50), (x, 0), (x, 600))
        for y in range(0, 600, cell_size):
            pygame.draw.line(self.screen, (40, 40, 50), (0, y), (800, y))

        pixel = self.screen.get_at((0, 30))

        assert pixel[:3] == (40, 40, 50)

    def test_draw_snake_head(self):
        self.screen.fill((20, 20, 30))
        head_rect = pygame.Rect(100, 100, 26, 26)
        pygame.draw.rect(self.screen, (0, 255, 100), head_rect)
        pixel = self.screen.get_at((113, 113))

        assert pixel[:3] == (0, 255, 100)

    def test_draw_snake_body(self):
        self.screen.fill((20, 20, 30))
        body_rect = pygame.Rect(70, 100, 26, 26)
        pygame.draw.rect(self.screen, (0, 180, 70), body_rect)
        pixel = self.screen.get_at((83, 113))

        assert pixel[:3] == (0, 180, 70)

    def test_draw_apple(self):
        self.screen.fill((20, 20, 30))
        center = (200, 200)
        pygame.draw.circle(self.screen, (255, 60, 60), center, 11)
        pixel = self.screen.get_at(center)

        assert pixel[:3] == (255, 60, 60)

    def test_draw_bonus(self):
        self.screen.fill((20, 20, 30))
        center = (300, 200)
        pygame.draw.circle(self.screen, (255, 215, 0), center, 11)
        pixel = self.screen.get_at(center)

        assert pixel[:3] == (255, 215, 0)

    def test_draw_score_text(self):
        self.screen.fill((20, 20, 30))
        font = pygame.font.Font(None, 30)
        text = font.render("Счёт: 100", True, (255, 255, 255))
        self.screen.blit(text, (10, 610))

        assert text.get_width() > 0
        assert text.get_height() > 0

    def test_fps_clock(self):
        clock = pygame.time.Clock()

        for _ in range(10):
            clock.tick(60)

        fps = clock.get_fps()
        print(f"\nFPS: {fps}")

        assert 0 <= fps <= 100

    def test_event_pump(self):
        events = pygame.event.get()

        assert isinstance(events, list)

    def test_keydown_event(self):
        pygame.event.clear()
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_w))

        events = pygame.event.get()
        keydown_events = [e for e in events if e.type == pygame.KEYDOWN]

        assert len(keydown_events) > 0
        assert keydown_events[0].key == pygame.K_w

    def test_quit_event(self):
        pygame.event.clear()
        pygame.event.post(pygame.event.Event(pygame.QUIT))

        events = pygame.event.get()

        assert any(e.type == pygame.QUIT for e in events)
