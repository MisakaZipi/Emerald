class_name BattleState
extends RefCounted

enum BattleType { WILD, TRAINER }
enum Phase { START, COMMAND, RESOLVE, END }

var battle_type: int = BattleType.WILD
var phase: int = Phase.START
var turn_count: int = 0

var player_party: Array = []
var enemy_party: Array = []
var player_active: PokemonInstance = null
var enemy_active: PokemonInstance = null

var field_effects: Dictionary = {}
var escape_attempts: int = 0
var trainer: Dictionary = {}
var battle_bg: String = ""
