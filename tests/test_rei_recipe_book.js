// Run with node tests/test_rei_recipe_book.js. Simulate the two NeoForge callbacks.
const assert = require('node:assert/strict')
class InventoryScreen {
    getRecipeBookComponent() { return { isVisible: () => this.open } }
    getGuiLeft() { return 100 }
    getXSize() { return 176 }
}
class CraftingScreen extends InventoryScreen {}
const handlers = {}
global.Java = { loadClass: name => ({ InventoryScreen, CraftingScreen })[name.split('.').pop()] }
global.Client = {}
global.NativeEvents = { onEvent: (...args) => { handlers[args.at(-2).split('.').pop()] = args.at(-1) } }
require('../overrides/client/kubejs/client_scripts/rei_recipe_book.js')

const draws = []
const item = { isEmpty: () => false }
const lines = ['name', 'description', 'id']
const graphics = {
    tooltipStack: 'original',
    renderTooltipInternal(...args) {
        assert.equal(this.tooltipStack, item)
        assert.equal(hover(), false, 'replaying the tooltip must not cancel it again')
        draws.push(args)
    }
}
function hover(x = 300, gui = graphics) {
    let canceled = false
    handlers['RenderTooltipEvent$Pre']({
        getX: () => x, getY: () => 42, getGraphics: () => gui, getItemStack: () => item,
        getFont: () => 'font', getComponents: () => lines, getTooltipPositioner: () => 'positioner',
        setCanceled: value => { canceled = value }
    })
    return canceled
}
function finish() {
    handlers['ScreenEvent$Render$Post']({ getScreen: () => Client.screen, getGuiGraphics: () => graphics })
}

for (const Screen of [InventoryScreen, CraftingScreen]) {
    Client.screen = new Screen()
    assert.equal(hover(), false)
    Client.screen.open = true
    assert.equal(hover(275), false)
    assert.equal(hover(300, {}), false)
    assert.equal(hover(), true)
    assert.equal(draws.length, 0)
    finish()
    finish()
    assert.deepEqual(draws.splice(0), [['font', lines, 300, 42, 'positioner']])
    assert.equal(graphics.tooltipStack, 'original')
    assert.equal(hover(), true)
    Client.screen = {}
    finish()
    assert.equal(hover(), false)
    assert.equal(draws.length, 0)
}
