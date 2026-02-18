class_name DialogueBox
extends CanvasLayer

static var instance: DialogueBox

@onready var panel: Panel = $Panel
@onready var label: Label = $Panel/Label
@onready var portrait: TextureRect = $Panel/Portrait

var _queue: Array = []

signal dialogue_opened
signal dialogue_closed

func _ready() -> void:
    instance = self
    set_process_unhandled_input(true)
    hide()

func show_lines(lines: Array) -> void:
    _queue = lines.duplicate()
    dialogue_opened.emit()
    _show_next()

func _show_next() -> void:
    if _queue.is_empty():
        hide()
        dialogue_closed.emit()
        return
    show()
    var entry = _queue.pop_front()
    if entry is Dictionary:
        var speaker := String(entry.get("speaker", ""))
        var text := String(entry.get("text", ""))
        var portrait_path: String = String(entry.get("portrait", ""))
        if portrait_path != "":
            var path: String = Data.to_res_path(portrait_path)
            if ResourceLoader.exists(path):
                portrait.texture = load(path)
                portrait.visible = true
            else:
                portrait.visible = false
        else:
            portrait.visible = false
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
