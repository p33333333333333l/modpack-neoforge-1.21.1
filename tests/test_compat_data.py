"""Static contracts for same-ID recipe and loot overrides (no game or JARs needed)."""

import json
from pathlib import Path
import unittest


DATA = Path(__file__).resolve().parents[1] / "overrides/server/kubejs/data"
CONDITIONS = "neoforge:conditions"


def item(item_id):
    return {"item": item_id}


def item_exists(item_id):
    return {"type": "neoforge:item_exists", "item": item_id}


def loot_item(item_id):
    return {"type": "minecraft:item", "name": item_id}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


class CompatDataTests(unittest.TestCase):
    def load(self, kind, resource_id):
        namespace, path = resource_id.split(":", 1)
        with (DATA / namespace / kind / f"{path}.json").open(encoding="utf-8") as stream:
            return json.load(stream, object_pairs_hook=unique_keys)

    def test_caramel_recipes_preserve_optional_filling(self):
        for product, base in (
            ("apple", "minecraft:apple"),
            ("roll", "minecraft:bread"),
            ("waffle", "create_factory:waffle"),
        ):
            resource_id = f"create_factory:caramel_{product}"
            with self.subTest(resource_id=resource_id):
                self.assertEqual(self.load("recipe", resource_id), {
                    CONDITIONS: [{"type": "neoforge:mod_loaded", "modid": "create_confectionery"}],
                    "type": "create:filling",
                    "ingredients": [item(base), {
                        "type": "neoforge:single", "amount": 250, "fluid": "create_confectionery:caramel",
                    }],
                    "results": [{"id": resource_id}],
                })

    def test_sails_keep_distinct_ingredients_and_original_outputs(self):
        for recipe, output, material in (
            ("chorus_sail_craft", "chorus_sail", "minecraft:purpur_block"),
            ("jaboticaba_sail_craft", "jaboticaba_sail", "stardewcraft:mystic_tree_planks"),
            ("raboutan_sail_c_raft", "ramboutan_sail", "stardewcraft:mahogany_planks"),
            ("mangrove_sail_craft_backport", "mangrove_sail", "wildbackport:mangrove_planks"),
        ):
            with self.subTest(recipe=recipe):
                expected = {
                    "type": "minecraft:crafting_shaped",
                    "key": {"A": item("create:andesite_alloy"), "S": {"tag": "c:rods/wooden"}, "W": item(material)},
                    "pattern": ["WS", "SA"],
                    "result": {"count": 2, "id": f"create_things_and_misc:{output}"},
                }
                if recipe == "mangrove_sail_craft_backport":
                    expected[CONDITIONS] = [item_exists(material)]
                self.assertEqual(self.load("recipe", f"create_things_and_misc:{recipe}"), expected)

    def test_recipes_with_deleted_outputs_require_the_output(self):
        deleted = "create_things_and_misc:deleted_mod_element"
        for recipe, pattern, key, count in (
            ("copper_scaffolding_craft", ["aba", "a a", "a a"],
             {"a": item("minecraft:copper_ingot"), "b": item("minecraft:string")}, 6),
            ("schematic_chair", ["aaa", " b "],
             {"a": {"tag": "minecraft:wooden_slabs"}, "b": item("minecraft:smooth_stone")}, 1),
        ):
            with self.subTest(recipe=recipe):
                self.assertEqual(self.load("recipe", f"create_things_and_misc:{recipe}"), {
                    CONDITIONS: [item_exists(deleted)],
                    "type": "minecraft:crafting_shaped",
                    "category": "misc",
                    "pattern": pattern,
                    "key": key,
                    "result": {"id": deleted, "count": count},
                })

    def test_barrel_recipes_keep_their_distinct_grains_and_brewing_properties(self):
        for drink, ingredients in (
            ("maotai", ["minecraft:wheat", "stardewcraft:unmilled_rice"]),
            ("dassai", ["stardewcraft:rice"]),
        ):
            with self.subTest(drink=drink):
                self.assertEqual(self.load("recipe", f"kaleidoscope_world_liquor:barrel/{drink}"), {
                    "type": "kaleidoscope_tavern:barrel",
                    "carrier": item("kaleidoscope_tavern:empty_bottle"),
                    "fluid": "minecraft:water",
                    "ingredients": [item(ingredient) for ingredient in ingredients],
                    "result": {"id": f"kaleidoscope_world_liquor:{drink}"},
                    "unit_time": 2400,
                })

    def test_block_loot_keeps_self_drops_when_the_items_exist(self):
        for namespace, block in (
            ("kaleidoscope_world_liquor", "bamboo_barrel"),
            *(("kaleidoscope_world_liquor", f"doll_{i}") for i in range(6)),
            ("create_sa", "propeller_render_prop"),
        ):
            resource_id = f"{namespace}:blocks/{block}"
            item_id = f"{namespace}:{block}"
            with self.subTest(resource_id=resource_id):
                pool = {
                    "rolls": 1.0,
                    "conditions": [{"condition": "minecraft:survives_explosion"}],
                    "entries": [loot_item(item_id)],
                }
                if namespace == "kaleidoscope_world_liquor":
                    pool["bonus_rolls"] = 0.0
                self.assertEqual(self.load("loot_table", resource_id), {
                    CONDITIONS: [item_exists(item_id)],
                    "type": "minecraft:block",
                    "random_sequence": resource_id,
                    "pools": [pool],
                })

    def test_advancement_loot_keeps_original_rewards_and_requires_optional_items(self):
        twilight_items = [f"twilightforest:{name}" for name in (
            "ore_meter", "pocket_watch", "moon_dial", "crumble_horn",
            "peacock_feather_fan", "moonworm_queen", "transformation_powder",
        )]
        stars = loot_item("minecraft:nether_star")
        stars["functions"] = [{"function": "minecraft:set_count", "add": False, "count": 3.0}]
        mead = "kaleidoscope_dim_wine:mead_essence"
        for reward, required, entries, rolls in (
            ("mead_essence", [mead], [loot_item(mead)], 1.0),
            ("twilightforest_wine", twilight_items, [stars, *map(loot_item, twilight_items)], 2.0),
        ):
            resource_id = f"kaleidoscope_dim_wine:advancements/{reward}"
            with self.subTest(resource_id=resource_id):
                self.assertEqual(self.load("loot_table", resource_id), {
                    CONDITIONS: [item_exists(item_id) for item_id in required],
                    "type": "minecraft:advancement_reward",
                    "random_sequence": resource_id,
                    "pools": [{"bonus_rolls": 0.0, "rolls": rolls, "entries": entries}],
                })
