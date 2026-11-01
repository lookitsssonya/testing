from snake_game import Direction


class TestDirection:
    def test_up_value(self):
        assert Direction.UP.value == (0, -1)

    def test_down_value(self):
        assert Direction.DOWN.value == (0, 1)

    def test_left_value(self):
        assert Direction.LEFT.value == (-1, 0)

    def test_right_value(self):
        assert Direction.RIGHT.value == (1, 0)

    def test_all_directions(self):
        assert len(Direction) == 4
