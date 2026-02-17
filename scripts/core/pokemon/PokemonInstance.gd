class_name PokemonInstance
extends RefCounted

var species_id: String = ""
var level: int = 1
var name: String = ""
var types: Array = []
var stats: Dictionary = {}
var moves: Array = []

func _init(species: Dictionary, lv: int) -> void:
    species_id = String(species.get("id", ""))
    name = String(species.get("name", ""))
    types = species.get("types", [])
    level = lv
    stats = species.get("base_stats", {})
    moves = species.get("moves", [])
