// REI 16 draws in the container foreground, before the recipe book's depth-free buttons.
const InventoryScreen = Java.loadClass('net.minecraft.client.gui.screens.inventory.InventoryScreen')
const CraftingScreen = Java.loadClass('net.minecraft.client.gui.screens.inventory.CraftingScreen')
let pendingTooltip = null

NativeEvents.onEvent('highest', 'net.neoforged.neoforge.client.event.RenderTooltipEvent$Pre', event => {
    const screen = Client.screen
    if (pendingTooltip || !(screen instanceof InventoryScreen || screen instanceof CraftingScreen)) return
    if (!screen.getRecipeBookComponent().isVisible() || event.getX() < screen.getGuiLeft() + screen.getXSize()) return
    if (event.getItemStack().isEmpty()) return
    const graphics = event.getGraphics()
    if (!('renderTooltipInternal' in graphics) || !('tooltipStack' in graphics)) return

    pendingTooltip = { screen: screen, event: event }
    event.setCanceled(true)
})

NativeEvents.onEvent('net.neoforged.neoforge.client.event.ScreenEvent$Render$Post', render => {
    if (!pendingTooltip) return
    const event = pendingTooltip.event
    const graphics = render.getGuiGraphics()
    if (render.getScreen() !== pendingTooltip.screen || graphics !== event.getGraphics()) {
        pendingTooltip = null
        return
    }
    const previous = graphics.tooltipStack
    try {
        // REI exposes these two GuiGraphics members. Keep the guard set during the nested Pre.
        graphics.tooltipStack = event.getItemStack()
        graphics.renderTooltipInternal(event.getFont(), event.getComponents(), event.getX(), event.getY(), event.getTooltipPositioner())
    } finally {
        graphics.tooltipStack = previous
        pendingTooltip = null
    }
})
