extends Node

signal inventory_changed

var items: Dictionary = {}

func _ready() -> void:
    if items.is_empty():
        items = {
            "monster_ball": 5,
            "great_ball": 2,
            "potion": 3,
            "super_potion": 1
        }

func get_count(item_id: String) -> int:
    return int(items.get(item_id, 0))

func add_item(item_id: String, amount: int = 1) -> void:
    items[item_id] = get_count(item_id) + amount
    inventory_changed.emit()

func consume_item(item_id: String, amount: int = 1) -> bool:
    var cur := get_count(item_id)
    if cur < amount:
        return false
    items[item_id] = cur - amount
    inventory_changed.emit()
    return true

func get_item_ids() -> Array:
    var ids: Array = []
    for key in items.keys():
        if get_count(String(key)) > 0:
            ids.append(String(key))
    ids.sort()
    return ids
