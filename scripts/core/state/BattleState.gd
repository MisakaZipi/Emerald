extends GameState

func enter(context: Node) -> void:
    if context.has_node("World"):
        context.get_node("World").visible = false
    if context.has_node("Battle"):
        context.get_node("Battle").visible = true
        BattleSystem.on_battle_entered()

func update(_delta: float, _context: Node) -> void:
    pass

func exit(_context: Node) -> void:
    pass
