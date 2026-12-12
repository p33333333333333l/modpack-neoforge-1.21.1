// Run with node tests/test_country_roads.js.
const assert = require('node:assert/strict')
const config = { roadsInOldChunks: true }
const queued = []
const classes = {
    Config: { get: () => config },
    RoadColumns: { handled: chunk => chunk.handled },
    RoadGate: { deferred: pos => pos.deferred },
    Retrofit: { onLoad(world, chunk, generated) {
        assert.equal(world, level)
        assert.equal(generated, false)
        queued.push(chunk)
        chunk.handled = true
    } }
}
let tick
global.Java = { loadClass: name => classes[name.split('.').pop()] }
global.ServerEvents = { tick: callback => { tick = callback } }
require('../overrides/server/kubejs/server_scripts/country_roads.js')

const pos = (x, z) => ({ getX: () => x, getZ: () => z })
const missing = { getPos: () => ({}) }
const spawn = { getPos: () => ({}) }
const loaded = new Map([
    ['0,0', spawn], ['-17,9', missing], ['-16,9', { handled: true }],
    ['-15,9', { getPos: () => ({ deferred: true }) }]
])
let reads = 0
const level = {
    getSharedSpawnPos: () => pos(0, 0),
    players: { size: () => 1, get: () => pos(-256.1, 145) },
    getChunkSource: () => ({ getChunkNow: (x, z) => { reads++; return loaded.get(`${x},${z}`) } })
}
function scan() {
    for (let t = 1; t <= 90; t++) {
        const before = reads
        tick({ server: { getTickCount: () => t, overworld: () => level } })
        assert.ok(reads - before <= 9)
    }
}
config.roadsInOldChunks = false
scan()
config.roadsInOldChunks = true
classes.Retrofit.paused = true
scan()
classes.Retrofit.paused = false
classes.RoadGate.stopping = true
scan()
classes.RoadGate.stopping = false
assert.equal(reads, 0)
scan()
assert.equal(reads, 162)
assert.deepEqual(queued, [spawn, missing])
scan()
assert.equal(queued.length, 2)
