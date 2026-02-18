extends CanvasLayer

@onready var label: Label = $Label
@onready var background: TextureRect = $Background
@onready var trainer_sprite: TextureRect = $TrainerSprite

var _menu_index: int = 0
var _move_index: int = 0
var _mode: String = "menu"

const MENU_OPTIONS := ["Fight", "Bag", "Run"]

func _ready() -> void:
    hide()
    BattleEngineBridge.battle_log.connect(_on_battle_log)
    BattleEngineBridge.battle_updated.connect(_refresh)

func _on_state_changed(new_state: String) -> void:
    if new_state == Game.STATE_BATTLE:
        _mode = "menu"
        _menu_index = 0
        _move_index = 0
        _refresh()

func _refresh() -> void:
    if not visible:
        return
    _apply_background()
    _apply_trainer()
    label.text = _build_status_text()

func _build_status_text() -> String:
    var p := BattleEngineBridge.player_pokemon()
    var w := BattleEngineBridge.enemy_pokemon()
    if p == null or w == null:
        return "Battle..."

    var text := ""
    text += "You: %s HP %d/%d\n" % [p.name, p.current_hp, p.get_max_hp()]
    text += "Wild: %s HP %d/%d\n\n" % [w.name, w.current_hp, w.get_max_hp()]

    if _mode == "menu":
        for i in range(MENU_OPTIONS.size()):
            var prefix := "> " if i == _menu_index else "  "
            text += "%s%s\n" % [prefix, MENU_OPTIONS[i]]
    else:
        var moves := p.moves
        for i in range(moves.size()):
            var move_id := String(moves[i])
            var move := PokemonSystem.get_move(move_id)
            var name := String(move.get("name", move_id))
            var prefix := "> " if i == _move_index else "  "
            text += "%s%s\n" % [prefix, name]
        text += "\nPress Esc to back"

    return text

func _on_battle_log(text: String) -> void:
    label.text = label.text + "\n" + text

func _apply_background() -> void:
    var path: String = BattleEngineBridge.battle_bg
    if path != "" and ResourceLoader.exists(path):
        background.texture = load(path)
        background.visible = true
    else:
        background.visible = false

func _apply_trainer() -> void:
    if not BattleEngineBridge.is_trainer_battle():
        trainer_sprite.visible = false
        return
    var trainer := BattleEngineBridge.current_trainer()
    var sprite_path := String(trainer.get("sprite", ""))
    if sprite_path == "":
        trainer_sprite.visible = false
        return
    var path := Data.to_res_path(sprite_path)
    if ResourceLoader.exists(path):
        trainer_sprite.texture = load(path)
        trainer_sprite.visible = true
    else:
        trainer_sprite.visible = false

func _unhandled_input(event: InputEvent) -> void:
    if not visible:
        return
    if DialogueBox.instance != null and DialogueBox.instance.visible:
        return
    if BattleEngineBridge.state_phase() != BattleEngineBridge.PHASE_COMMAND:
        return

    if event.is_action_pressed("ui_up"):
        if _mode == "menu":
            _menu_index = (_menu_index - 1 + MENU_OPTIONS.size()) % MENU_OPTIONS.size()
        else:
            var count := BattleEngineBridge.player_pokemon().moves.size()
            _move_index = (_move_index - 1 + count) % max(1, count)
        _refresh()
    elif event.is_action_pressed("ui_down"):
        if _mode == "menu":
            _menu_index = (_menu_index + 1) % MENU_OPTIONS.size()
        else:
            var count2 := BattleEngineBridge.player_pokemon().moves.size()
            _move_index = (_move_index + 1) % max(1, count2)
        _refresh()
    elif event.is_action_pressed("ui_accept"):
        if _mode == "menu":
            var opt: String = MENU_OPTIONS[_menu_index]
            if opt == "Fight":
                _mode = "moves"
                _refresh()
            elif opt == "Bag":
                Game.change_state(Game.STATE_MENU)
            elif opt == "Run":
                BattleEngineBridge.player_choose_run()
        else:
            BattleEngineBridge.player_choose_move(_move_index)
    elif event.is_action_pressed("ui_cancel"):
        if _mode == "moves":
            _mode = "menu"
            _refresh()
