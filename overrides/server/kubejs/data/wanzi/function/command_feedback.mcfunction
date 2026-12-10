# Initialize the Super Powers toggle regardless of which load function runs first.
scoreboard objectives add svm_ep.gamerule dummy
execute unless score sendCommandFeedback svm_ep.gamerule matches 0..1 run gamerule sendCommandFeedback true
execute unless score sendCommandFeedback svm_ep.gamerule matches 0..1 run scoreboard players set sendCommandFeedback svm_ep.gamerule 1
