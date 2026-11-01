from snake_game import Direction, FoodType, GameState, Position


class TestGameInitialization:
    def test_initial_state(self, empty_game):
        assert empty_game.get_state() == GameState.RUNNING

    def test_initial_score(self, empty_game):
        assert empty_game.get_score() == 0

    def test_initial_snake_length(self, empty_game):
        assert len(empty_game.snake.get_body()) == 3

    def test_food_spawned(self, empty_game):
        assert empty_game.food.get_position() is not None

    def test_field_size(self, empty_game):
        assert empty_game.field.get_size() == (20, 20)

    def test_custom_size(self, small_game):
        assert small_game.field.get_size() == (5, 5)


class TestGameUpdate:
    def test_update_moves_snake(self, empty_game):
        head_before = empty_game.snake.get_head()
        empty_game.update()
        head_after = empty_game.snake.get_head()

        assert head_after.x == head_before.x + 1

    def test_update_when_paused(self, empty_game):
        empty_game.pause()
        head_before = empty_game.snake.get_head()
        empty_game.update()

        assert empty_game.snake.get_head() == head_before

    def test_update_when_game_over(self, empty_game):
        empty_game.game_over()
        head_before = empty_game.snake.get_head()
        empty_game.update()

        assert empty_game.snake.get_head() == head_before


class TestGameEating:
    def test_eat_apple_score(self, empty_game):
        head = empty_game.snake.get_head()
        empty_game.food.position = Position(head.x + 1, head.y)
        empty_game.food.type = FoodType.APPLE
        empty_game.update()

        assert empty_game.get_score() == 10

    def test_eat_bonus_score(self, empty_game):
        head = empty_game.snake.get_head()
        empty_game.food.position = Position(head.x + 1, head.y)
        empty_game.food.type = FoodType.BONUS
        empty_game.update()

        assert empty_game.get_score() == 25

    def test_eat_grows_snake(self, empty_game):
        head = empty_game.snake.get_head()
        empty_game.food.position = Position(head.x + 1, head.y)
        old_len = len(empty_game.snake.get_body())
        empty_game.update()

        assert len(empty_game.snake.get_body()) == old_len + 1

    def test_new_food_spawned(self, empty_game):
        head = empty_game.snake.get_head()
        empty_game.food.position = Position(head.x + 1, head.y)
        empty_game.update()

        assert empty_game.food.get_position() is not None

    def test_score_accumulation(self, empty_game):
        for _ in range(3):
            head = empty_game.snake.get_head()
            empty_game.food.position = Position(head.x + 1, head.y)
            empty_game.food.type = FoodType.APPLE
            empty_game.update()

        assert empty_game.get_score() == 30


class TestGameCollision:
    def test_wall_collision_right(self, empty_game):
        empty_game.snake.body = [
            Position(19, 10),
            Position(18, 10),
            Position(17, 10),
        ]
        empty_game.snake.direction = Direction.RIGHT
        empty_game.snake.pending_direction = Direction.RIGHT
        empty_game.update()

        assert empty_game.get_state() == GameState.GAME_OVER

    def test_wall_collision_left(self, empty_game):
        empty_game.snake.body = [
            Position(0, 10),
            Position(1, 10),
            Position(2, 10),
        ]
        empty_game.snake.direction = Direction.LEFT
        empty_game.snake.pending_direction = Direction.LEFT
        empty_game.update()

        assert empty_game.get_state() == GameState.GAME_OVER

    def test_wall_collision_top(self, empty_game):
        empty_game.snake.body = [
            Position(10, 0),
            Position(10, 1),
            Position(10, 2),
        ]
        empty_game.snake.direction = Direction.UP
        empty_game.snake.pending_direction = Direction.UP
        empty_game.update()

        assert empty_game.get_state() == GameState.GAME_OVER

    def test_wall_collision_bottom(self, empty_game):
        empty_game.snake.body = [
            Position(10, 19),
            Position(10, 18),
            Position(10, 17),
        ]
        empty_game.snake.direction = Direction.DOWN
        empty_game.snake.pending_direction = Direction.DOWN
        empty_game.update()

        assert empty_game.get_state() == GameState.GAME_OVER

    def test_self_collision(self, empty_game):
        empty_game.snake.body = [
            Position(5, 5),
            Position(5, 6),
            Position(6, 6),
            Position(6, 5),
            Position(5, 5),
        ]

        assert empty_game.snake.check_self_collision() is True


class TestGameControls:
    def test_pause(self, empty_game):
        empty_game.pause()

        assert empty_game.get_state() == GameState.PAUSED

    def test_resume(self, empty_game):
        empty_game.pause()
        empty_game.pause()

        assert empty_game.get_state() == GameState.RUNNING

    def test_restart(self, empty_game):
        empty_game.score = 100
        empty_game.restart()

        assert empty_game.get_score() == 0
        assert empty_game.get_state() == GameState.RUNNING

    def test_handle_input(self, empty_game):
        empty_game.handle_input(Direction.UP)

        assert empty_game.snake.pending_direction == Direction.UP

    def test_handle_input_when_paused(self, empty_game):
        empty_game.pause()
        old_dir = empty_game.snake.pending_direction
        empty_game.handle_input(Direction.UP)

        assert empty_game.snake.pending_direction == old_dir

    def test_game_over(self, empty_game):
        empty_game.game_over()

        assert empty_game.get_state() == GameState.GAME_OVER

    def test_check_collision_inside(self, empty_game):
        assert empty_game.check_collision() is False

    def test_check_collision_wall(self, empty_game):
        empty_game.snake.body = [
            Position(20, 10),
            Position(19, 10),
            Position(18, 10),
        ]

        assert empty_game.check_collision() is True
