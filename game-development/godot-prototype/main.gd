extends Node2D

const PLAYER_SPEED := 260.0
const PLAYER_RADIUS := 16.0
const TARGET_RADIUS := 9.0
const TARGET_COUNT := 8

var player_position := Vector2(480, 270)
var targets: Array[Vector2] = []
var score := 0
var screen_size := Vector2(960, 540)


func _ready() -> void:
    screen_size = get_viewport_rect().size
    _spawn_targets()
    queue_redraw()


func _process(delta: float) -> void:
    var direction := Vector2.ZERO
    direction.x = Input.get_action_strength("ui_right") - Input.get_action_strength("ui_left")
    direction.y = Input.get_action_strength("ui_down") - Input.get_action_strength("ui_up")

    if direction.length_squared() > 0.0:
        player_position += direction.normalized() * PLAYER_SPEED * delta

    player_position.x = clampf(player_position.x, PLAYER_RADIUS, screen_size.x - PLAYER_RADIUS)
    player_position.y = clampf(player_position.y, PLAYER_RADIUS, screen_size.y - PLAYER_RADIUS)

    for i in range(targets.size() - 1, -1, -1):
        if player_position.distance_to(targets[i]) < PLAYER_RADIUS + TARGET_RADIUS:
            targets.remove_at(i)
            score += 1

    if targets.is_empty():
        _spawn_targets()

    queue_redraw()


func _spawn_targets() -> void:
    targets.clear()
    for i in range(TARGET_COUNT):
        var margin := 35.0
        targets.append(Vector2(
            randf_range(margin, screen_size.x - margin),
            randf_range(margin, screen_size.y - margin)
        ))


func _draw() -> void:
    draw_rect(Rect2(Vector2.ZERO, screen_size), Color("#171c2b"))
    for target in targets:
        draw_circle(target, TARGET_RADIUS, Color("#f4c95d"))
    draw_circle(player_position, PLAYER_RADIUS, Color("#69b7ff"))
    draw_string(ThemeDB.fallback_font, Vector2(20, 32), "Targets collected: %d" % score,
        HORIZONTAL_ALIGNMENT_LEFT, -1, 20, Color.WHITE)
    draw_string(ThemeDB.fallback_font, Vector2(20, 58), "Move with WASD or arrow keys",
        HORIZONTAL_ALIGNMENT_LEFT, -1, 14, Color("#c4ccdc"))
