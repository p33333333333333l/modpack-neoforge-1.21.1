# Apply once per world, so later /gamerule changes are kept.
scoreboard objectives add gamerule_defaults dummy
execute unless score #applied gamerule_defaults matches 1 run function gamerule_defaults:apply
scoreboard players set #applied gamerule_defaults 1
