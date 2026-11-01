from snake_game import FoodType, Position


class TestFoodInitialization:
    def test_initial_position_none(self, food):
        assert food.get_position() is None

    def test_field_size(self, food):
        assert food.field_width == 20
        assert food.field_height == 20


class TestFoodSpawn:
    def test_spawn_empty_field(self, food):
        food.spawn([])

        assert food.get_position() is not None

    def test_spawn_avoids_occupied(self, food):
        occupied = [Position(x, y) for x in range(10) for y in range(20)]
        food.spawn(occupied)

        assert food.get_position().x >= 10

    def test_spawn_full_field(self, food):
        occupied = [Position(x, y) for x in range(20) for y in range(20)]
        food.spawn(occupied)

        assert food.get_position() is None

    def test_spawn_position_in_bounds(self, food):
        for _ in range(100):
            food.spawn([])
            pos = food.get_position()
            assert 0 <= pos.x < 20
            assert 0 <= pos.y < 20

    def test_spawn_not_on_snake(self, food):
        snake_body = [
            Position(5, 5),
            Position(5, 6),
            Position(6, 6),
        ]

        for _ in range(50):
            food.spawn(snake_body)

            assert food.get_position() not in snake_body


class TestFoodType:
    def test_food_type_apple(self, food):
        food.type = FoodType.APPLE

        assert food.type == FoodType.APPLE

    def test_food_type_bonus(self, food):
        food.type = FoodType.BONUS

        assert food.type == FoodType.BONUS
