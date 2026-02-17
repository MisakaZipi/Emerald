extends Node

func show_text(lines: Array) -> void:
    if DialogueBox.instance != null:
        DialogueBox.instance.show_lines(lines)
