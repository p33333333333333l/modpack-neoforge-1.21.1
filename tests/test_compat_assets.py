import json
import shutil
import unittest

from tools.compat_assets import ANGEL, DRINK_PREFIX, POTIONS, WIND, WIND_MODEL, generate


@unittest.skipUnless(shutil.which('node'), 'Node.js is required for the KubeJS callback fixture')
class CompatAssetsTests(unittest.TestCase):
    def test_drink_changes_only_invalid_rotations_and_respects_pack_priority(self):
        bad, legal, hidden = (DRINK_PREFIX + name + '.json' for name in ('bad', 'legal', 'hidden'))
        original = {'textures': {'body': '#b'}, 'elements': [
            {'rotation': {'axis': 'x', 'angle': -17.5, 'rescale': True}},
            {'rotation': {'axis': 'z', 'angle': 45}}, {'name': 'no rotation'},
        ]}
        expected = json.loads(json.dumps(original))
        expected['elements'][0]['rotation']['angle'] = -22.5
        base = ('file/' + POTIONS, {bad: json.dumps(original), legal: json.dumps(expected), hidden: json.dumps(original)})
        result = generate([base, ('file/higher.zip', {hidden: '{}'})])
        self.assertEqual({loc: json.loads(text) for loc, text in result.items()}, {bad: expected})
        self.assertEqual(generate([('file/not-the-installed-pack.zip', base[1])]), {})

    def test_wind_preserves_turn_and_uvs_with_legal_residual(self):
        original = {'textures': {'core': 'foo:animated'}, 'display': {'foo': 1}, 'elements': [{
            'from': [6, 0, 9], 'to': [8, 2, 11], 'rotation': {'x': 0, 'y': 110, 'z': 0, 'origin': [8, 0, 8]},
            'faces': {
                'north': {'cullface': 'north', 'texture': '#core', 'uv': [0, 0, 1, 2]},
                'up': {'texture': '#core', 'uv': [6, 2, 8, 3]},
                'down': {'texture': '#core', 'rotation': 90, 'uv': [2, 2, 3, 3]},
            },
        }]}
        result = json.loads(generate([('file/' + WIND, {WIND_MODEL: json.dumps(original)})])[WIND_MODEL])
        self.assertEqual(result['textures'], original['textures'])
        self.assertEqual(result['display'], original['display'])
        self.assertEqual(result['elements'], [{
            'from': [9, 0, 8], 'to': [11, 2, 10], 'rotation': {'axis': 'y', 'angle': 22.5, 'origin': [8, 0, 8]},
            'faces': {
                'west': {'cullface': 'west', 'texture': '#core', 'uv': [0, 0, 1, 2]},
                'up': {'texture': '#core', 'rotation': 270, 'uv': [6, 2, 8, 3]},
                'down': {'texture': '#core', 'rotation': 180, 'uv': [2, 2, 3, 3]},
            },
        }])

    def test_angel_precedence_and_only_failed_expression_changes(self):
        flight = '(!query.is_on_ground && !query.is_in_water && !query.is_riding)'
        source = {'animations': {'flight': ['(-7.5+(1-0.7)*ysm.head_pitch))+(ctrl.elytra_fly==true?-30:0)',
                                            'ctrl.elytra_fly == true ? 1 : 0', 'ysm.head_yaw']}}
        base = ('mod_resources', {ANGEL: json.dumps(source)})
        self.assertEqual(json.loads(generate([base])[ANGEL])['animations']['flight'], [
            '(-7.5+(1-0.7)*ysm.head_pitch)+(' + flight + '?-30:0)',
            flight + ' ? 1 : 0', 'ysm.head_yaw',
        ])
        self.assertEqual(generate([base, ('file/higher.zip', {ANGEL: '{"animations":{}}'})]), {})


if __name__ == '__main__':
    unittest.main()
