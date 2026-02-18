class_name TurnManager
extends Node

func get_turn_order(player: PokemonInstance, enemy: PokemonInstance, player_priority: int, enemy_priority: int) -> Array:
    if player_priority != enemy_priority:
        return ["player", "enemy"] if player_priority > enemy_priority else ["enemy", "player"]
    var spd_p := player.get_stat("spd")
    var spd_e := enemy.get_stat("spd")
    if spd_p == spd_e:
        return ["player", "enemy"]
    return ["player", "enemy"] if spd_p > spd_e else ["enemy", "player"]
