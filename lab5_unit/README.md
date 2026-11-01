# Лабораторная работа №5. Unit-тестирование

## Задача

Для разработанного приложения продемонстрировать применение Unit-тестирования.

---

**Unit-тестирование (модульное тестирование)** — процесс проверки отдельных модулей (классов, функций) исходного кода на корректность. Каждый тест изолирован и проверяет одну единицу функциональности.

## Тестовые файлы

| Файл                | Класс     | Количество тестов |
|---------------------|-----------|-------------------|
| `test_direction.py` | Direction | 5                 |
| `test_field.py`     | Field     | 8                 |
| `test_food.py`      | Food      | 10                |
| `test_game.py`      | Game      | 24                |
| `test_position.py`  | Position  | 6                 |
| `test_snake.py`     | Snake     | 22                |
| **Итого**           |           | **75**            |

---

## Описание тестов

### `test_direction.py` - класс `Direction`

| Тест                  | Что проверяет                     | Результат |
|-----------------------|-----------------------------------|-----------|
| `test_up_value`       | `Direction.UP.value == (0, -1)`   | PASSED    |
| `test_down_value`     | `Direction.DOWN.value == (0, 1)`  | PASSED    |
| `test_left_value`     | `Direction.LEFT.value == (-1, 0)` | PASSED    |
| `test_right_value`    | `Direction.RIGHT.value == (1, 0)` | PASSED    |
| `test_all_directions` | В `Direction` ровно 4 элемента    | PASSED    |

### `test_field.py` - класс `Field`

| Тест                       | Что проверяет                      | Результат |
|----------------------------|------------------------------------|-----------|
| `test_field_size`          | `get_size()` возвращает `(20, 20)` | PASSED    |
| `test_is_inside_center`    | Точка (10, 10) внутри поля         | PASSED    |
| `test_is_inside_corner_tl` | Левый верхний угол (0, 0) внутри   | PASSED    |
| `test_is_inside_corner_br` | Правый нижний угол (19, 19) внутри | PASSED    |
| `test_is_outside_left`     | Точка (-1, 10) снаружи             | PASSED    |
| `test_is_outside_right`    | Точка (20, 10) снаружи             | PASSED    |
| `test_is_outside_top`      | Точка (10, -1) снаружи             | PASSED    |
| `test_is_outside_bottom`   | Точка (10, 20) снаружи             | PASSED    |

### `test_food.py`- класс `Food`

| Тест                            | Что проверяет                             | Результат |
|---------------------------------|-------------------------------------------|-----------|
| `test_initial_position_none`    | Начальная позиция = `None`                | PASSED    |
| `test_field_size`               | Размер поля сохранён (20×20)              | PASSED    |
| `test_spawn_empty_field`        | Спавн на пустом поле: позиция не `None`   | PASSED    |
| `test_spawn_avoids_occupied`    | Спавн избегает занятых клеток (x>=10)     | PASSED    |
| `test_spawn_full_field`         | Спавн на заполненном поле: позиция `None` | PASSED    |
| `test_spawn_position_in_bounds` | 100 спавнов: позиция всегда в границах    | PASSED    |
| `test_spawn_not_on_snake`       | 50 спавнов: еда не на теле змейки         | PASSED    |
| `test_food_type_apple`          | Установка типа `APPLE` работает           | PASSED    |
| `test_food_type_bonus`          | Установка типа `BONUS` работает           | PASSED    |

### `test_game.py` - класс `Game`

| Тест                            | Что проверяет                               | Результат |
|---------------------------------|---------------------------------------------|-----------|
| `test_initial_state`            | Начальное состояние = `RUNNING`             | PASSED    |
| `test_initial_score`            | Начальный счёт = 0                          | PASSED    |
| `test_initial_snake_length`     | Начальная длина змейки = 3                  | PASSED    |
| `test_food_spawned`             | Еда заспавнена (позиция не `None`)          | PASSED    |
| `test_field_size`               | Размер поля = (20, 20)                      | PASSED    |
| `test_custom_size`              | Кастомный размер (5, 5) работает            | PASSED    |
| `test_update_moves_snake`       | `update()` двигает змейку вправо            | PASSED    |
| `test_update_when_paused`       | На паузе `update()` не двигает змейку       | PASSED    |
| `test_update_when_game_over`    | После `GAME_OVER` `update()` не работает    | PASSED    |
| `test_eat_apple_score`          | Яблоко: +10 очков                           | PASSED    |
| `test_eat_bonus_score`          | Бонус: +25 очков                            | PASSED    |
| `test_eat_grows_snake`          | Поедание увеличивает длину                  | PASSED    |
| `test_new_food_spawned`         | Новая еда после поедания                    | PASSED    |
| `test_score_accumulation`       | 3 яблока: счёт = 30                         | PASSED    |
| `test_wall_collision_right`     | Столкновение с правой стеной - `GAME_OVER`  | PASSED    |
| `test_wall_collision_left`      | Столкновение с левой стеной - `GAME_OVER`   | PASSED    |
| `test_wall_collision_top`       | Столкновение с верхней стеной - `GAME_OVER` | PASSED    |
| `test_wall_collision_bottom`    | Столкновение с нижней стеной - `GAME_OVER`  | PASSED    |
| `test_self_collision`           | Самопересечение определяется                | PASSED    |
| `test_pause`                    | Пауза: состояние = `PAUSED`                 | PASSED    |
| `test_resume`                   | Повторная пауза: состояние = `RUNNING`      | PASSED    |
| `test_restart`                  | Рестарт: счёт = 0, состояние = `RUNNING`    | PASSED    |
| `test_handle_input`             | Ввод меняет `pending_direction`             | PASSED    |
| `test_handle_input_when_paused` | Ввод на паузе игнорируется                  | PASSED    |
| `test_game_over`                | `game_over()` меняет состояние              | PASSED    |
| `test_check_collision_inside`   | Внутри поля коллизии нет                    | PASSED    |
| `test_check_collision_wall`     | За стеной коллизия есть                     | PASSED    |

### `test_position.py` - класс `Position`

| Тест                        | Что проверяет                              | Результат |
|-----------------------------|--------------------------------------------|-----------|
| `test_create`               | Создание позиции с x=5, y=10               | PASSED    |
| `test_equality_same`        | Одинаковые позиции равны                   | PASSED    |
| `test_equality_different_x` | Разные x не равны                          | PASSED    |
| `test_equality_different_y` | Разные y не равны                          | PASSED    |
| `test_hash`                 | Хеширование: set из 3 позиций = 2 элемента | PASSED    |
| `test_in_list`              | Вхождение в список работает                | PASSED    |

### `test_snake.py` - класс `Snake`

| Тест                               | Что проверяет                           | Результат |
|------------------------------------|-----------------------------------------|-----------|
| `test_initial_length`              | Начальная длина = 3                     | PASSED    |
| `test_head_position`               | Голова в (10, 10)                       | PASSED    |
| `test_body_positions`              | Тело: (10,10), (9,10), (8,10)           | PASSED    |
| `test_initial_direction`           | Начальное направление = `RIGHT`         | PASSED    |
| `test_move_right`                  | Движение вправо: голова (11, 10)        | PASSED    |
| `test_move_up`                     | Движение вверх: голова (10, 9)          | PASSED    |
| `test_move_down`                   | Движение вниз: y увеличивается          | PASSED    |
| `test_move_left`                   | Движение влево: голова (9, 9)           | PASSED    |
| `test_body_follows_head`           | Тело следует за головой                 | PASSED    |
| `test_length_unchanged_after_move` | Длина не меняется при движении          | PASSED    |
| `test_grow`                        | Рост: длина +1                          | PASSED    |
| `test_grow_multiple`               | 5 ростов: длина = 8                     | PASSED    |    
| `test_grow_after_move`             | Рост после движения: длина = 4          | PASSED    |
| `test_no_self_collision`           | Нет самопересечения                     | PASSED    |
| `test_self_collision_true`         | Есть самопересечение                    | PASSED    |
| `test_head_in_body`                | Голова совпадает с телом - коллизия     | PASSED    |
| `test_set_valid_direction`         | Валидное направление устанавливается    | PASSED    |
| `test_set_opposite_direction`      | Противоположное игнорируется            | PASSED    |
| `test_set_same_direction`          | Совпадающее направление устанавливается | PASSED    |
| `test_direction_applied_on_move`   | Направление применяется при движении    | PASSED    |

---

## Запуск

```bash
pytest lab5_unit/ -v --cov=snake_game --cov-report=term-missing
```