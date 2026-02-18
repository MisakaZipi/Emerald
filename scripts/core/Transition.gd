extends CanvasLayer

signal faded_out
signal finished

@export var fade_duration: float = 0.2

var _rect: ColorRect

func _ready() -> void:
    _rect = ColorRect.new()
    _rect.color = Color(0, 0, 0, 0)
    _rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
    _rect.anchor_left = 0.0
    _rect.anchor_top = 0.0
    _rect.anchor_right = 1.0
    _rect.anchor_bottom = 1.0
    _rect.offset_left = 0.0
    _rect.offset_top = 0.0
    _rect.offset_right = 0.0
    _rect.offset_bottom = 0.0
    add_child(_rect)

func fade_out_in() -> void:
    await _fade_to(1.0)
    faded_out.emit()
    await _fade_to(0.0)
    finished.emit()

func _fade_to(alpha: float) -> void:
    var tween := create_tween()
    var color := _rect.color
    color.a = alpha
    tween.tween_property(_rect, "color", color, fade_duration)
    await tween.finished
