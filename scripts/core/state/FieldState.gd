extends GameState

func enter(context: Node) -> void:
    if context.has_node("World"):
        context.get_node("World").visible = true
    if context.has_node("Battle"):
        context.get_node("Battle").visible = false

func update(_delta: float, _context: Node) -> void:
    pass

func exit(_context: Node) -> void:
    pass
