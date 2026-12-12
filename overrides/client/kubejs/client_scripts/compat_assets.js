// Minecraft 1.21.1 reads the generated pack last, including on the initial reload.
(() => {
  const Minecraft = Java.loadClass('net.minecraft.client.Minecraft')
  const PackType = Java.loadClass('net.minecraft.server.packs.PackType')
  const Resource = Java.loadClass('net.minecraft.server.packs.resources.Resource')
  const ResourceLocation = Java.loadClass('net.minecraft.resources.ResourceLocation')
  const JavaString = Java.loadClass('java.lang.String')
  const potionPack = 'file/Just 3D Potions 1.21 Backport.zip'
  const windPack = 'file/Animated 3D Wind Charge.zip'
  const drinkPrefix = 'models/item/drink'
  const windPath = 'models/item/wind_charge.json'
  const angelPath = 'animation/bullet_angel.animation.json'

  function legalAngle(angle) {
    return Math.max(-45, Math.min(45, Math.sign(angle) * Math.round(Math.abs(angle) / 22.5) * 22.5))
  }

  // Bake whole turns of 90 degrees into the wind model's cuboids and their UV directions.
  // This keeps all four quadrants of its texture animation when we quantize the remainder.
  function rotateWindQuarter(element, origin) {
    const from = element.from
    const to = element.to
    element.from = [origin[0] + from[2] - origin[2], from[1], origin[2] - to[0] + origin[0]]
    element.to = [origin[0] + to[2] - origin[2], to[1], origin[2] - from[0] + origin[0]]

    const directions = { north: 'west', west: 'south', south: 'east', east: 'north', up: 'up', down: 'down' }
    const rotated = {}
    Object.keys(element.faces).forEach(direction => {
      var face = element.faces[direction]
      if (face.cullface) face.cullface = directions[face.cullface]
      if (direction === 'up' || direction === 'down') {
        face.rotation = ((face.rotation || 0) + (direction === 'up' ? 270 : 90)) % 360
      }
      rotated[directions[direction]] = face
    })
    element.faces = rotated
  }

  function patchModel(text, wind) {
    const model = JSON.parse(text)
    let changed = false
    for (var element of model.elements || []) {
      var rotation = element.rotation
      if (!rotation) continue

      var modernY = wind && rotation.angle === undefined && rotation.x === 0 && rotation.z === 0
      var angle = modernY ? rotation.y : rotation.angle
      if (typeof angle !== 'number' || (!modernY && angle === legalAngle(angle))) continue

      let remainder = angle
      if (wind && (modernY || rotation.axis === 'y') && Math.abs(angle) > 45) {
        var quarterTurns = Math.round(angle / 90)
        var positiveTurns = (quarterTurns % 4 + 4) % 4
        for (let turn = 0; turn < positiveTurns; turn++) rotateWindQuarter(element, rotation.origin)
        remainder -= quarterTurns * 90
      }
      if (modernY) {
        element.rotation = { origin: rotation.origin, axis: 'y', angle: legalAngle(remainder) }
      } else {
        rotation.angle = legalAngle(remainder)
      }
      changed = true
    }
    return changed ? JSON.stringify(model) : null
  }

  function patchAngel(text) {
    // Promaid uses custom flight rather than vanilla elytra. Use TLM's supported entity queries
    // to select its existing airborne pose, excluding swimming and riding.
    const flying = '(!query.is_on_ground && !query.is_in_water && !query.is_riding)'
    const patched = text.replace(/\(-7\.5\+\(1-0\.7\)\*ysm\.head_pitch\)\)\+\(ctrl\.elytra_fly==true\?/g,
      '(-7.5+(1-0.7)*ysm.head_pitch)+(ctrl.elytra_fly==true?')
      .replace(/\bctrl\.elytra_fly\s*==\s*true\b/g, flying)
    return patched === text ? null : patched
  }

  function readResource(pack, supplier) {
    const stream = new Resource(pack, supplier).open()
    try {
      return String(new JavaString(stream.readAllBytes(), 'UTF-8'))
    } finally {
      stream.close()
    }
  }

  ClientEvents.generateAssets('last', event => {
    // KubeJS injects this callback before the new ResourceManager exists. Open the current
    // repository selection instead of reading the previous reload's ResourceManager.
    const selected = Minecraft.getInstance().getResourcePackRepository().getSelectedPacks()
    const packs = []

    function emit(pack, location, supplier, patch) {
      if (supplier == null || event.getGenerated(location) != null) return
      const updated = patch(readResource(pack, supplier))
      if (updated !== null) event.text(location, updated)
    }

    function patchedModel(index, location, supplier, wind) {
      // Respect any pack selected above the original, including manual model overrides.
      for (let higher = index + 1; higher < packs.length; higher++) {
        if (packs[higher].resources.getResource(PackType.CLIENT_RESOURCES, location) != null) return
      }
      emit(packs[index].resources, location, supplier, text => patchModel(text, wind))
    }

    try {
      // Rhino's interpreted mode does not reliably support block-scoped const in try/loops.
      var iterator = selected.iterator()
      while (iterator.hasNext()) {
        var pack = iterator.next()
        packs.push({ id: String(pack.getId()), resources: pack.open() })
      }

      for (let index = 0; index < packs.length; index++) {
        var source = packs[index]
        if (source.id === potionPack) {
          source.resources.listResources(PackType.CLIENT_RESOURCES, 'minecraft', drinkPrefix, (location, supplier) => {
            if (String(location.getPath()).endsWith('.json')) patchedModel(index, location, supplier, false)
          })
        } else if (source.id === windPack) {
          var location = ResourceLocation.fromNamespaceAndPath('minecraft', windPath)
          patchedModel(index, location, source.resources.getResource(PackType.CLIENT_RESOURCES, location), true)
        }
      }

      var angel = ResourceLocation.fromNamespaceAndPath('maid_smart', angelPath)
      for (let index = packs.length - 1; index >= 0; index--) {
        var resources = packs[index].resources
        var supplier = resources.getResource(PackType.CLIENT_RESOURCES, angel)
        if (supplier == null) continue
        emit(resources, angel, supplier, patchAngel)
        break
      }
    } finally {
      for (var entry of packs) entry.resources.close()
    }
  })
})()
