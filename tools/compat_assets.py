"""Read-only fixture runner for the actual client compatibility script (requires Node.js)."""

import argparse
import json
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile


SCRIPT = Path(__file__).resolve().parents[1] / 'overrides/client/kubejs/client_scripts/compat_assets.js'
POTIONS = 'Just 3D Potions 1.21 Backport.zip'
WIND = 'Animated 3D Wind Charge.zip'
PROMAID = 'Touhou.Little.Maid-Promaid-1.21.1-neoforge-1.4.0.jar'
DRINK_PREFIX = 'minecraft:models/item/drink/'
WIND_MODEL = 'minecraft:models/item/wind_charge.json'
ANGEL = 'maid_smart:animation/bullet_angel.animation.json'
ANGLES = {-45, -22.5, 0, 22.5, 45}

# Exercise the published callback with fresh PackResources on each invocation. The Java
# API surface is mocked here; this is not an in-game integration test.
HARNESS = r'''
const assert = require('node:assert/strict')
const fs = require('node:fs')
const packs = JSON.parse(fs.readFileSync(0, 'utf8'))
const output = Object.create(null)
let opened = 0
let streams = 0
function location(namespace, path) { return { key: `${namespace}:${path}`, getPath: () => path } }
const api = {
  Minecraft: { getInstance: () => ({ getResourcePackRepository: () => ({
    getSelectedPacks: () => ({ iterator: () => {
      let index = 0
      return { hasNext: () => index < packs.length, next: () => {
        const [id, resources] = packs[index++]
        return { getId: () => id, open: () => {
          opened++
          return {
            getResource: (type, loc) => resources[loc.key] ?? null,
            listResources: (type, ns, prefix, accept) => {
              for (const [key, body] of Object.entries(resources)) {
                if (key.startsWith(`${ns}:${prefix}/`)) accept(location(ns, key.split(':')[1]), body)
              }
            },
            close: () => { opened-- },
          }
        } }
      } }
    } }),
  }) }) },
  PackType: { CLIENT_RESOURCES: 'client' },
  ResourceLocation: { fromNamespaceAndPath: location },
  Resource: class { constructor(pack, supplier) { this.body = supplier }
    open() { streams++; return { readAllBytes: () => this.body, close: () => { streams-- } } }
  },
  String: String,
}
global.Java = { loadClass: name => api[name.split('.').pop()] }
global.ClientEvents = { generateAssets: (phase, callback) => {
  assert.equal(phase, 'last')
  callback({ getGenerated: loc => output[loc.key] ?? null, text: (loc, payload) => {
    assert.equal(output[loc.key], undefined)
    output[loc.key] = payload
  } })
} }
require(process.argv[1])
assert.equal(opened, 0)
assert.equal(streams, 0)
process.stdout.write(JSON.stringify(output))
'''


def generate(packs):
    result = subprocess.run(
        ['node', '-e', HARNESS, str(SCRIPT)], input=json.dumps(packs), text=True,
        encoding='utf-8', capture_output=True,
    )
    if result.returncode:
        raise RuntimeError(f'Node exit {result.returncode}: {result.stderr}')
    return json.loads(result.stdout)


def read_assets(archive, predicate):
    with ZipFile(archive) as source:
        result = {}
        for name in source.namelist():
            if name.startswith('assets/') and name.endswith('.json'):
                location = name.removeprefix('assets/').replace('/', ':', 1)
                if predicate(location):
                    result[location] = source.read(name).decode('utf-8')
    return result


def pinned_assets(client):
    return [
        ('mod_resources', read_assets(client / 'mods' / PROMAID, lambda loc: loc == ANGEL)),
        ('file/' + POTIONS, read_assets(client / 'resourcepacks' / POTIONS, lambda loc: loc.startswith(DRINK_PREFIX))),
        ('file/' + WIND, read_assets(client / 'resourcepacks' / WIND, lambda loc: loc == WIND_MODEL)),
    ]


def invalid_rotations(model):
    return [
        e['rotation'] for e in model.get('elements', []) if 'rotation' in e and
        (e['rotation'].get('angle') not in ANGLES or e['rotation'].get('axis') not in ('x', 'y', 'z'))
    ]


def verify_original(client, log=None):
    packs = pinned_assets(client)
    generated = generate(packs)
    original = {loc: text for _, assets in packs for loc, text in assets.items()}
    bad_models = {loc for loc, text in original.items() if loc != ANGEL and invalid_rotations(json.loads(text))}
    if len(bad_models) != 51 or WIND_MODEL not in bad_models or set(generated) != bad_models | {ANGEL}:
        raise ValueError('generated locations do not match the 50 failing drink models, wind model and angel animation')
    for loc in sorted(bad_models):
        before, after = json.loads(original[loc]), json.loads(generated[loc])
        elements, patched = before.pop('elements'), after.pop('elements')
        if before != after or len(elements) != len(patched) or invalid_rotations({'elements': patched}):
            raise ValueError(f'invalid or missing model content: {loc}')
        if loc.startswith(DRINK_PREFIX):
            for old, new in zip(elements, patched):
                expected = dict(old)
                if old.get('rotation', {}).get('angle') not in ANGLES and 'rotation' in old:
                    angle = old['rotation']['angle']
                    nearest = min(ANGLES, key=lambda legal: (abs(angle - legal), -abs(legal)))
                    expected['rotation'] = {**old['rotation'], 'angle': nearest}
                if expected != new:
                    raise ValueError(f'drink changed outside incompatible angle: {loc}')

    old, new = original[ANGEL], generated[ANGEL]
    malformed = '(-7.5+(1-0.7)*ysm.head_pitch))'
    query = '(!query.is_on_ground && !query.is_in_water && !query.is_riding)'
    expected = old.replace(malformed, malformed[:-1]).replace('ctrl.elytra_fly==true', query)
    json.loads(new)
    if old.count(malformed) != 4 or old.count('ctrl.elytra_fly==true') != 193 or new != expected:
        raise ValueError('angel animation differs beyond the 193 flight expressions and four unmatched parentheses')

    if log is not None:
        lines = log.read_text(encoding='utf-8', errors='replace').splitlines()
        model_log = [loc for line in lines for loc in re.findall(
            r'Failed to load model (minecraft:models/item/(?:drink/\S+|wind_charge\.json))', line
        )]
        if set(model_log) != bad_models:
            raise ValueError('model locations differ from the supplied original log')
        failed_props = sum('Failed to parse value' in line and 'Failed to get property: elytra_fly' in line for line in lines)
        failed_parens = sum(malformed in line and 'Expected a semicolon, but was RPAREN' in line for line in lines)
        if not failed_props or not failed_parens or failed_props * 4 != failed_parens * 189:
            raise ValueError(f'original log does not match the 189 property / 4 parenthesis failures per load: {failed_props}/{failed_parens}')

    return f'{len(bad_models) - 1} drink models, 1 wind model, 193 angel expressions (4 unmatched parentheses) verified against assets'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('client', type=Path, help='installed client root (read-only input)')
    parser.add_argument('--original-log', type=Path)
    args = parser.parse_args()
    print(verify_original(args.client, args.original_log))


if __name__ == '__main__':
    main()
