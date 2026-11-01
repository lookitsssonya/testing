import pytest

from snake_game import Direction, FoodType, Game, GameState, Position


class TestFullIntegration:
    @pytest.fixture
    def game(self):
        return Game(20, 20)

    def test_full_game_cycle(self, game):
        assert game.get_state() == GameState.RUNNING

        game.update()
        assert game.get_state() == GameState.RUNNING

        game.pause()
        assert game.get_state() == GameState.PAUSED

        game.pause()
        assert game.get_state() == GameState.RUNNING

        game.game_over()
        assert game.get_state() == GameState.GAME_OVER

        game.restart()
        assert game.get_state() == GameState.RUNNING
        assert game.get_score() == 0

    def test_score_accumulation_chain(self, game):
        initial_score = game.get_score()
        initial_length = len(game.snake.get_body())

        for _ in range(3):
            head = game.snake.get_head()
            game.food.position = Position(head.x + 1, head.y)
            game.food.type = FoodType.APPLE
            game.update()

        assert game.get_score() == initial_score + 30
        assert len(game.snake.get_body()) == initial_length + 3

    def test_collision_after_growth(self, game):
        for _ in range(5):
            head = game.snake.get_head()
            game.food.position = Position(head.x + 1, head.y)
            game.update()

        game.snake.body = [
            Position(19, 10),
            Position(18, 10),
            Position(17, 10),
            Position(16, 10),
        ]
        game.snake.direction = Direction.RIGHT
        game.snake.pending_direction = Direction.RIGHT
        game.update()

        assert game.get_state() == GameState.GAME_OVER

    def test_pause_does_not_break_state(self, game):
        game.update()
        score_before = game.get_score()
        length_before = len(game.snake.get_body())

        game.pause()
        game.update()
        game.update()

        assert game.get_score() == score_before
        assert len(game.snake.get_body()) == length_before

    def test_restart_resets_everything(self, game):
        game.score = 100
        game.pause()
        game.restart()

        assert game.get_score() == 0
        assert game.get_state() == GameState.RUNNING
