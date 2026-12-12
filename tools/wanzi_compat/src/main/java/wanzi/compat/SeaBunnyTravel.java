package wanzi.compat;

import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.level.block.Block;

public final class SeaBunnyTravel {
    private static final ResourceKey<Block> SEA_BUNNY_SLIME = ResourceKey.create(
            Registries.BLOCK, ResourceLocation.fromNamespaceAndPath("crittersandcompanions", "sea_bunny_slime_block"));

    private SeaBunnyTravel() {
    }

    public static boolean isOnSeaBunnySlime(LivingEntity entity) {
        return entity.getBlockStateOn().is(SEA_BUNNY_SLIME);
    }
}
