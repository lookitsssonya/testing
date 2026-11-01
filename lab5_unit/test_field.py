from snake_game import Position


class TestField:
    def test_field_size(self, field):
        assert field.get_size() == (20, 20)

    def test_is_inside_center(self, field):
        assert field.is_inside(Position(10, 10)) is True

    def test_is_inside_corner_tl(self, field):
        assert field.is_inside(Position(0, 0)) is True

    def test_is_inside_corner_br(self, field):
        assert field.is_inside(Position(19, 19)) is True

    def test_is_outside_left(self, field):
        assert field.is_inside(Position(-1, 10)) is False

    def test_is_outside_right(self, field):
        assert field.is_inside(Position(20, 10)) is False

    def test_is_outside_top(self, field):
        assert field.is_inside(Position(10, -1)) is False

    def test_is_outside_bottom(self, field):
        assert field.is_inside(Position(10, 20)) is False
