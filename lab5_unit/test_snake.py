from snake_game import Direction, Position


class TestSnakeInitialization:
    def test_initial_length(self, snake):
        assert len(snake.get_body()) == 3

    def test_head_position(self, snake):
        assert snake.get_head() == Position(10, 10)

    def test_body_positions(self, snake):
        body = snake.get_body()

        assert body[0] == Position(10, 10)
        assert body[1] == Position(9, 10)
        assert body[2] == Position(8, 10)

    def test_initial_direction(self, snake):
        assert snake.direction == Direction.RIGHT


class TestSnakeMovement:
    def test_move_right(self, snake):
        snake.move()

        assert snake.get_head() == Position(11, 10)
        assert len(snake.get_body()) == 3

    def test_move_up(self, snake):
        snake.set_direction(Direction.UP)
        snake.move()

        assert snake.get_head() == Position(10, 9)

    def test_move_down(self, snake):
        snake.set_direction(Direction.UP)
        snake.move()
        snake.set_direction(Direction.LEFT)
        snake.move()
        snake.set_direction(Direction.DOWN)

        head_before = snake.get_head()
        snake.move()
        head_after = snake.get_head()

        assert head_after.y == head_before.y + 1

    def test_move_left(self, snake):
        snake.set_direction(Direction.UP)
        snake.move()
        snake.set_direction(Direction.LEFT)
        snake.move()

        assert snake.get_head() == Position(9, 9)

    def test_body_follows_head(self, snake):
        old_head = snake.get_head()
        snake.move()
        new_body = snake.get_body()

        assert new_body[1] == old_head

    def test_length_unchanged_after_move(self, snake):
        for _ in range(10):
            snake.move()

        assert len(snake.get_body()) == 3


class TestSnakeGrowth:
    def test_grow(self, snake):
        old_len = len(snake.get_body())
        snake.grow()

        assert len(snake.get_body()) == old_len + 1

    def test_grow_multiple(self, snake):
        for _ in range(5):
            snake.grow()

        assert len(snake.get_body()) == 8

    def test_grow_after_move(self, snake):
        snake.move()
        snake.grow()

        assert len(snake.get_body()) == 4


class TestSnakeCollision:
    def test_no_self_collision(self, snake):
        assert snake.check_self_collision() is False

    def test_self_collision_true(self, snake):
        snake.body = [
            Position(5, 5),
            Position(5, 6),
            Position(6, 6),
            Position(6, 5),
            Position(5, 5),
        ]

        assert snake.check_self_collision() is True

    def test_head_in_body(self, snake):
        snake.body = [
            Position(5, 5),
            Position(5, 5),
        ]

        assert snake.check_self_collision() is True


class TestSnakeDirection:
    def test_set_valid_direction(self, snake):
        snake.set_direction(Direction.UP)

        assert snake.pending_direction == Direction.UP

    def test_set_opposite_direction(self, snake):
        snake.set_direction(Direction.LEFT)

        assert snake.pending_direction == Direction.RIGHT

    def test_set_same_direction(self, snake):
        snake.set_direction(Direction.RIGHT)

        assert snake.pending_direction == Direction.RIGHT

    def test_direction_applied_on_move(self, snake):
        snake.set_direction(Direction.UP)
        snake.move()

        assert snake.direction == Direction.UP
