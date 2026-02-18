#!/usr/bin/env python3
import argparse
import json
from collections import deque
from pathlib import Path

def load_json(path: Path):
    with path.open('r', encoding='utf-8') as f:
        return json.load(f)

def save_json(path: Path, data):
    text = json.dumps(data, ensure_ascii=False, indent=2)
    path.write_text(text + "\n", encoding='utf-8')

def build_blocked(tileset_data):
    blocked = set()
    for t in tileset_data.get('tiles', []):
        tags = t.get('tags', [])
        if 'blocked' in tags:
            blocked.add(int(t.get('index', -1)))
    return blocked

def layer_by_name(map_data):
    out = {}
    for layer in map_data.get('layers', []):
        if isinstance(layer, dict) and 'name' in layer:
            out[layer['name']] = layer
    return out

def is_blocked(map_data, blocked, x, y):
    w, h = map_data['size']
    if x < 0 or y < 0 or x >= w or y >= h:
        return True
    layers = layer_by_name(map_data)
    for name in ('ground', 'decor'):
        data = layers.get(name, {}).get('data', [])
        if not data:
            continue
        idx = int(data[y * w + x])
        if idx in blocked:
            return True
    return False

def nearest_walkable(map_data, blocked, x, y, max_radius=20, forbidden=None):
    if forbidden is None:
        forbidden = set()
    if not is_blocked(map_data, blocked, x, y):
        if (x, y) not in forbidden:
            return (x, y)
    w, h = map_data['size']
    start = (x, y)
    q = deque([start])
    seen = {start}
    while q:
        cx, cy = q.popleft()
        if abs(cx - x) + abs(cy - y) > max_radius:
            continue
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = cx + dx, cy + dy
            if nx < 0 or ny < 0 or nx >= w or ny >= h:
                continue
            if (nx, ny) in seen:
                continue
            if not is_blocked(map_data, blocked, nx, ny) and (nx, ny) not in forbidden:
                return (nx, ny)
            seen.add((nx, ny))
            q.append((nx, ny))
    return None

def main():
    ap = argparse.ArgumentParser(description='Validate map spawn/exits against blocked tiles.')
    ap.add_argument('--check-only', action='store_true', help='Only report issues; do not modify files')
    ap.add_argument('--max-radius', type=int, default=20, help='Max Manhattan radius for auto-fix search')
    ap.add_argument('--maps-dir', default='data/maps', help='Maps directory')
    ap.add_argument('--tilesets-dir', default='data/tilesets', help='Tilesets directory')
    args = ap.parse_args()

    maps_dir = Path(args.maps_dir)
    tilesets_dir = Path(args.tilesets_dir)

    maps = {p.stem: load_json(p) for p in maps_dir.glob('*.json')}
    tilesets = {p.stem: load_json(p) for p in tilesets_dir.glob('*.json')}

    issues = []
    changed = []

    for map_id, m in maps.items():
        tileset_id = m.get('tileset', '')
        tileset = tilesets.get(tileset_id)
        if tileset is None:
            issues.append((map_id, 'tileset_missing', tileset_id))
            continue
        blocked = build_blocked(tileset)

        # spawn
        spawn = m.get('spawn')
        exit_tiles = set()
        for ex in m.get('exits', []):
            frm = ex.get('from')
            if isinstance(frm, list) and len(frm) == 2:
                exit_tiles.add((int(frm[0]), int(frm[1])))
        if isinstance(spawn, list) and len(spawn) == 2:
            sx, sy = int(spawn[0]), int(spawn[1])
            if is_blocked(m, blocked, sx, sy):
                issues.append((map_id, 'spawn_blocked', [sx, sy]))
                if not args.check_only:
                    found = nearest_walkable(m, blocked, sx, sy, args.max_radius, forbidden=exit_tiles)
                    if found is not None:
                        m['spawn'] = [found[0], found[1]]
                        changed.append(map_id)
            elif (sx, sy) in exit_tiles:
                issues.append((map_id, 'spawn_on_exit', [sx, sy]))
                if not args.check_only:
                    found = nearest_walkable(m, blocked, sx, sy, args.max_radius, forbidden=exit_tiles)
                    if found is not None:
                        m['spawn'] = [found[0], found[1]]
                        changed.append(map_id)
        # exits
        for ex in m.get('exits', []):
            if not isinstance(ex, dict):
                continue
            frm = ex.get('from')
            if isinstance(frm, list) and len(frm) == 2:
                fx, fy = int(frm[0]), int(frm[1])
                if is_blocked(m, blocked, fx, fy):
                    issues.append((map_id, 'exit_from_blocked', [fx, fy], ex.get('to')))
            to_id = ex.get('to')
            to_pos = ex.get('to_pos')
            if to_id in maps and isinstance(to_pos, list) and len(to_pos) == 2:
                tm = maps[to_id]
                tileset2 = tilesets.get(tm.get('tileset', ''))
                if tileset2 is None:
                    issues.append((map_id, 'exit_to_tileset_missing', to_id))
                    continue
                blocked2 = build_blocked(tileset2)
                tx, ty = int(to_pos[0]), int(to_pos[1])
                if is_blocked(tm, blocked2, tx, ty):
                    issues.append((map_id, 'exit_to_blocked', [tx, ty], to_id))
                    if not args.check_only:
                        found = nearest_walkable(tm, blocked2, tx, ty, args.max_radius)
                        if found is not None:
                            ex['to_pos'] = [found[0], found[1]]
                            changed.append(map_id)

    if not args.check_only:
        for map_id in set(changed):
            path = maps_dir / f"{map_id}.json"
            save_json(path, maps[map_id])

    if issues:
        print('Issues found:')
        for it in issues:
            print('-', it)
    else:
        print('No issues found.')

    if not args.check_only:
        if changed:
            print('Fixed maps: ' + ', '.join(sorted(set(changed))))
        else:
            print('No maps changed.')

if __name__ == '__main__':
    main()
