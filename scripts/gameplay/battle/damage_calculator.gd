class_name DamageCalculator
extends Node

func calculate(attacker: PokemonInstance, defender: PokemonInstance, move: Dictionary, multipliers: Dictionary = {}) -> int:
    var power := int(move.get("power", 40))
    var category := String(move.get("category", "physical"))
    var atk := attacker.get_stat("atk")
    var def := defender.get_stat("def")
    if category == "special":
        atk = attacker.get_stat("spa")
        def = defender.get_stat("spd2")

    var atk_mul := float(multipliers.get("atk", 1.0))
    var def_mul := float(multipliers.get("def", 1.0))
    atk = int(max(1, atk * atk_mul))
    def = int(max(1, def * def_mul))

    var damage := int(((2 * attacker.level / 5.0 + 2) * power * atk / max(1, def)) / 50.0) + 2
    return max(1, damage)
