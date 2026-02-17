class_name DialogueBox
extends CanvasLayer

static var instance: DialogueBox

@onready var panel: Panel = $Panel
@onready var label: Label = $Panel/Label

var _queue: Array = []

func _ready() -> void:
    instance = self
    hide()

func show_lines(lines: Array) -> void:
    _queue = lines.duplicate()
    _show_next()

func _show_next() -> void:
    if _queue.is_empty():
        hide()
        return
    show()
    var entry = _queue.pop_front()
    if entry is Dictionary:
        var speaker := String(entry.get("speaker", ""))
        var text := String(entry.get("text", ""))
        if speaker != "":
            label.text = "%s: %s" % [speaker, text]
        else:
            label.text = text
    else:
        label.text = String(entry)

func _unhandled_input(event: InputEvent) -> void:
    if not visible:
        return
    if event.is_action_pressed("ui_accept"):
        _show_next()
