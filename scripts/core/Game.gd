extends Node

signal state_changed(new_state: int)

enum GameState {
    BOOT,
    WORLD,
    BATTLE,
    MENU,
}

var state: int = GameState.BOOT

func _ready() -> void:
    set_state(GameState.WORLD)

func set_state(new_state: int) -> void:
    if state == new_state:
        return
    state = new_state
    state_changed.emit(state)
