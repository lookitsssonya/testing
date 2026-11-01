from snake_game import Position


class TestPosition:
    def test_create(self):
        pos = Position(5, 10)

        assert pos.x == 5
        assert pos.y == 10

    def test_equality_same(self):
        assert Position(5, 10) == Position(5, 10)

    def test_equality_different_x(self):
        assert Position(5, 10) != Position(6, 10)

    def test_equality_different_y(self):
        assert Position(5, 10) != Position(5, 11)

    def test_hash(self):
        positions = {Position(1, 2), Position(1, 2), Position(3, 4)}

        assert len(positions) == 2

    def test_in_list(self):
        positions = [Position(1, 2), Position(3, 4)]

        assert Position(1, 2) in positions
        assert Position(5, 6) not in positions
