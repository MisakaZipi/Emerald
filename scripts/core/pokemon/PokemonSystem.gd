extends Node

var _species: Dictionary = {}
var _moves: Dictionary = {}

func _ready() -> void:
    _load_species()
    _load_moves()

func _load_species() -> void:
    var list = Data.load_json("res://data/monsters/monsters.json")
    if list == null:
        return
    _species.clear()
    for s in list:
        if s is Dictionary and s.has("id"):
            _species[String(s["id"])] = s

func _load_moves() -> void:
    var list = Data.load_json("res://data/moves/moves.json")
    if list == null:
        return
    _moves.clear()
    for m in list:
        if m is Dictionary and m.has("id"):
            _moves[String(m["id"])] = m

func get_species(id: String) -> Dictionary:
    return _species.get(id, {})

func get_move(id: String) -> Dictionary:
    return _moves.get(id, {})

func create_instance(id: String, level: int) -> PokemonInstance:
    var species := get_species(id)
    if species.is_empty():
        return null
    return PokemonInstance.new(species, level)
