extends CanvasLayer

signal item_selected(item_id: String)
signal closed

@onready var label: Label = $Panel/Label

var _items: Array = []
var _index := 0

func _ready() -> void:
    hide()
    _items = InventorySystem.get_item_ids()
    _refresh()
    InventorySystem.inventory_changed.connect(_refresh)

func open() -> void:
    _index = 0
    _items = InventorySystem.get_item_ids()
    show()
    _refresh()

func close() -> void:
    hide()
    closed.emit()

func _refresh() -> void:
    if not visible:
        return
    _items = InventorySystem.get_item_ids()
    if _items.is_empty():
        label.text = "Bag\n(Empty)\n\nEsc: Back"
        return
    var lines := ["Bag"]
    for i in range(_items.size()):
        var id: String = _items[i]
        var item: Dictionary = Data.get_item(id)
        var name := String(item.get("name", id))
        var count := InventorySystem.get_count(id)
        var prefix := "> " if i == _index else "  "
        lines.append("%s%s x%d" % [prefix, name, count])
    lines.append("\nEnter: Use  Esc: Back")
    label.text = "\n".join(lines)

func _unhandled_input(event: InputEvent) -> void:
    if not visible:
        return
    if event.is_action_pressed("ui_up"):
        _index = (_index - 1 + _items.size()) % _items.size()
        _refresh()
    elif event.is_action_pressed("ui_down"):
        _index = (_index + 1) % _items.size()
        _refresh()
    elif event.is_action_pressed("ui_accept"):
        item_selected.emit(_items[_index])
        close()
    elif event.is_action_pressed("ui_cancel"):
        close()
