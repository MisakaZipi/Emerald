extends Node

signal state_changed(new_state: String)

const STATE_FIELD := "field"
const STATE_BATTLE := "battle"
const STATE_MENU := "menu"

var state: String = STATE_FIELD
var _states: Dictionary = {}
var _current: Node = null
var _context: Node = null

func _ready() -> void:
    pass

func setup(context: Node) -> void:
    _context = context
    if _states.is_empty():
        _states[STATE_FIELD] = preload("res://scripts/core/state/FieldState.gd").new()
        _states[STATE_BATTLE] = preload("res://scripts/core/state/BattleState.gd").new()
        _states[STATE_MENU] = preload("res://scripts/core/state/MenuState.gd").new()
    change_state(STATE_FIELD)

func change_state(new_state: String) -> void:
    if state == new_state:
        return
    if _current != null:
        _current.exit(_context)
    state = new_state
    _current = _states.get(state, null)
    if _current != null:
        _current.enter(_context)
    state_changed.emit(state)

func _process(delta: float) -> void:
    if _current != null:
        _current.update(delta, _context)
