class_name WorldSystem
extends Node2D

@export var map_id: String = "map_town_01"

@onready var ground: TileMap = $Ground
@onready var decor: TileMap = $Decor
@onready var collision_root: Node2D = $Collision
@onready var events_root: Node2D = $Events

var _tile_size: int = 16
var _blocked_indices: Dictionary = {}
var _tile_tags: Dictionary = {}
var _map_data: Dictionary = {}
var _tileset_data: Dictionary = {}
var _player: Node = null

func _ready() -> void:
    _load_map(map_id)

func _load_map(id: String) -> void:
    _map_data = Data.get_map(id)
    if _map_data.is_empty():
        return
    var tileset_id: String = _map_data.get("tileset", "")
    _tileset_data = Data.get_tileset(tileset_id)
    if _tileset_data.is_empty():
        return

    _tile_size = int(_tileset_data.get("tile_size", 16))
    var tileset := _build_tileset(_tileset_data)

    ground.tile_set = tileset
    decor.tile_set = tileset

    _cache_blocked(_tileset_data)
    _build_layers(_map_data)
    _build_collisions(_map_data)
    _spawn_events(_map_data)
    _spawn_player(_map_data)
    EncounterSystem.set_area(id)

func _build_tileset(tileset_data: Dictionary) -> TileSet:
    var ts := TileSet.new()
    var atlas := TileSetAtlasSource.new()

    var image_path: String = Data.to_res_path(tileset_data.get("image", ""))
    atlas.texture = load(image_path)
    atlas.texture_region_size = Vector2i(_tile_size, _tile_size)

    var source_id := ts.add_source(atlas)

    var tex: Texture2D = atlas.texture
    var cols := int(tex.get_width() / _tile_size)

    var tiles: Array = tileset_data.get("tiles", [])
    for tile in tiles:
        if not (tile is Dictionary) or not tile.has("index"):
            continue
        var idx := int(tile["index"])
        var ax := idx % cols
        var ay := idx / cols
        var coords := Vector2i(ax, ay)
        if not atlas.has_tile(coords):
            atlas.create_tile(coords)

    return ts

func _cache_blocked(tileset_data: Dictionary) -> void:
    _blocked_indices.clear()
    _tile_tags.clear()
    var tiles: Array = tileset_data.get("tiles", [])
    for tile in tiles:
        if not (tile is Dictionary) or not tile.has("index"):
            continue
        var tags: Array = tile.get("tags", [])
        _tile_tags[int(tile["index"])] = tags
        if tags.has("blocked"):
            _blocked_indices[int(tile["index"])] = true

func _build_layers(map_data: Dictionary) -> void:
    var size: Array = map_data.get("size", [0, 0])
    var w := int(size[0])
    var h := int(size[1])

    var layers: Array = map_data.get("layers", [])
    var layer_by_name := {}
    for layer in layers:
        if layer is Dictionary and layer.has("name"):
            layer_by_name[layer["name"]] = layer

    _fill_tilemap(ground, layer_by_name.get("ground", {}), w, h)
    _fill_tilemap(decor, layer_by_name.get("decor", {}), w, h)

func _fill_tilemap(tilemap: TileMap, layer: Dictionary, w: int, h: int) -> void:
    tilemap.clear()
    var data: Array = layer.get("data", [])
    if data.is_empty():
        return

    var source_id := tilemap.tile_set.get_source_id(0)
    var tex: Texture2D = tilemap.tile_set.get_source(0).texture
    var cols := int(tex.get_width() / _tile_size)

    var i := 0
    for y in range(h):
        for x in range(w):
            var idx := int(data[i])
            if idx >= 0:
                var ax := idx % cols
                var ay := idx / cols
                tilemap.set_cell(0, Vector2i(x, y), source_id, Vector2i(ax, ay))
            i += 1

func _build_collisions(map_data: Dictionary) -> void:
    for child in collision_root.get_children():
        child.queue_free()

    var size: Array = map_data.get("size", [0, 0])
    var w := int(size[0])
    var h := int(size[1])

    var layers: Array = map_data.get("layers", [])
    var layer_datas: Array = []
    for layer in layers:
        if layer is Dictionary:
            layer_datas.append(layer.get("data", []))

    var body := StaticBody2D.new()
    collision_root.add_child(body)

    for y in range(h):
        for x in range(w):
            var blocked := false
            for data in layer_datas:
                var idx := int(data[y * w + x])
                if idx >= 0 and _blocked_indices.has(idx):
                    blocked = true
                    break
            if blocked:
                var shape := RectangleShape2D.new()
                shape.size = Vector2(_tile_size, _tile_size)
                var col := CollisionShape2D.new()
                col.shape = shape
                col.position = Vector2((x + 0.5) * _tile_size, (y + 0.5) * _tile_size)
                body.add_child(col)

func _spawn_events(map_data: Dictionary) -> void:
    for child in events_root.get_children():
        child.queue_free()

    var events: Array = map_data.get("events", [])
    for ev in events:
        if not (ev is Dictionary) or not ev.has("type"):
            continue
        var pos: Array = ev.get("pos", [0, 0])
        var world_pos := Vector2((pos[0] + 0.5) * _tile_size, (pos[1] + 0.5) * _tile_size)
        var t := String(ev["type"])
        match t:
            "npc":
                var npc_scene := preload("res://scenes/world/NPC.tscn")
                var npc := npc_scene.instantiate()
                npc.npc_id = String(ev.get("npc_id", ""))
                npc.position = world_pos
                events_root.add_child(npc)
            "sign":
                var sign_scene := preload("res://scenes/world/Sign.tscn")
                var sign := sign_scene.instantiate()
                sign.text = String(ev.get("text", ""))
                sign.position = world_pos
                events_root.add_child(sign)
            "trigger":
                var trg_scene := preload("res://scenes/world/EventTrigger.tscn")
                var trg := trg_scene.instantiate()
                trg.trigger_type = String(ev.get("trigger", "battle"))
                trg.one_shot = bool(ev.get("once", true))
                trg.position = world_pos
                events_root.add_child(trg)

func _spawn_player(map_data: Dictionary) -> void:
    if _player != null:
        return
    var player_scene := preload("res://scenes/world/Player.tscn")
    var player := player_scene.instantiate()
    var spawn: Array = map_data.get("spawn", [4, 12])
    player.position = Vector2((spawn[0] + 0.5) * _tile_size, (spawn[1] + 0.5) * _tile_size)
    player.stepped.connect(_on_player_step)
    _player = player
    add_child(player)

func _on_player_step(world_pos: Vector2) -> void:
    var tags := get_tags_at_world(world_pos)
    var encounter := EncounterSystem.check_encounter(tags)
    if not encounter.is_empty():
        BattleSystem.start_wild(encounter)

func get_tags_at_world(world_pos: Vector2) -> Array:
    if _map_data.is_empty():
        return []
    var size: Array = _map_data.get("size", [0, 0])
    var w := int(size[0])
    var h := int(size[1])
    var tx := int(floor(world_pos.x / _tile_size))
    var ty := int(floor(world_pos.y / _tile_size))
    if tx < 0 or ty < 0 or tx >= w or ty >= h:
        return []
    var layers: Array = _map_data.get("layers", [])
    for layer in layers:
        var data: Array = layer.get("data", [])
        var idx := int(data[ty * w + tx])
        if idx >= 0 and _tile_tags.has(idx):
            return _tile_tags[idx]
    return []
