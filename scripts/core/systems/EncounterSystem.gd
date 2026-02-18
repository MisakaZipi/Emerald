extends Node

var step_counter: int = 0
var current_area_id: String = ""
var _table: Dictionary = {}
var _rng := RandomNumberGenerator.new()
var _rate: float = 0.12

func _ready() -> void:
    _rng.randomize()

func set_area(map_id: String) -> void:
    current_area_id = map_id
    _table = Data.load_json("res://data/encounters/%s.json" % map_id)
    if _table == null:
        _table = {}
    _rate = float(_table.get("rate", 0.12))

func check_encounter(tags: Array) -> Dictionary:
    if not tags.has("encounter"):
        return {}
    step_counter += 1
    if _table.is_empty():
        return {}

    if _rng.randf() > _rate:
        return {}

    var entries: Array = _table.get("encounters", [])
    if entries.is_empty():
        return {}

    var total := 0
    for e in entries:
        total += int(e.get("weight", 1))
    var roll := _rng.randi_range(1, max(1, total))
    var acc := 0
    for e in entries:
        acc += int(e.get("weight", 1))
        if roll <= acc:
            var min_lv := int(e.get("min_lv", 2))
            var max_lv := int(e.get("max_lv", min_lv))
            var lv := _rng.randi_range(min_lv, max_lv)
            return {"monster_id": e.get("monster_id", ""), "level": lv}

    return {}

func pick_encounter() -> Dictionary:
    if _table.is_empty():
        return {}
    var entries: Array = _table.get("encounters", [])
    if entries.is_empty():
        return {}
    var total := 0
    for e in entries:
        total += int(e.get("weight", 1))
    var roll := _rng.randi_range(1, max(1, total))
    var acc := 0
    for e in entries:
        acc += int(e.get("weight", 1))
        if roll <= acc:
            var min_lv := int(e.get("min_lv", 2))
            var max_lv := int(e.get("max_lv", min_lv))
            var lv := _rng.randi_range(min_lv, max_lv)
            return {"monster_id": e.get("monster_id", ""), "level": lv}
    return {}
