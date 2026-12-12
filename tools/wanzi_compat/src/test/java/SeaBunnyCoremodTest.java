import java.io.IOException;
import java.io.InputStreamReader;
import java.io.Reader;
import java.lang.invoke.MethodHandles;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.jar.JarFile;

import cpw.mods.modlauncher.api.ITransformer;
import net.neoforged.coremod.CoreModScriptingEngine;
import net.neoforged.coremod.ICoreModScriptSource;
import org.objectweb.asm.ClassReader;
import org.objectweb.asm.ClassWriter;
import org.objectweb.asm.Opcodes;
import org.objectweb.asm.tree.AnnotationNode;
import org.objectweb.asm.tree.ClassNode;
import org.objectweb.asm.tree.MethodInsnNode;
import org.objectweb.asm.tree.MethodNode;

public final class SeaBunnyCoremodTest {
    private static final String CRITTERS = "io/github/bonsaistudi0s/crittersandcompanions/common/mixin/LivingEntityMixin";
    private static final String PRESTIGE = "org/hanyu/kaleidoscope_prestige/mixin/LivingEntityTravelMixin";
    private static final String ENTITY = "net/minecraft/world/entity/LivingEntity";
    private static final String REDIRECT = "Lorg/spongepowered/asm/mixin/injection/Redirect;";
    private static final String HANDLER = "prestige$lavaCountsAsWater";

    public static void main(String[] args) throws Exception {
        try (var mod = new JarFile(args[0]); var critters = new JarFile(args[1]); var prestige = new JarFile(args[2]);
             var client = new JarFile(args[3]); var server = new JarFile(args[4])) {
            var engine = new CoreModScriptingEngine();
            engine.loadCoreMod(new ICoreModScriptSource() {
                public String getOwnerId() { return "wanzi_compat"; }
                public String getDebugSource() { return mod.getName(); }
                public Reader getAdditionalFile(String file) throws IOException {
                    return new InputStreamReader(mod.getInputStream(mod.getJarEntry(file)), StandardCharsets.UTF_8);
                }
                public Reader readCoreMod() throws IOException { return getAdditionalFile("coremods/sea_bunny_travel.js"); }
            });
            var transforms = engine.initializeCoreMods();
            check(transforms.size() == 2, "Expected exactly two coremod targets");
            var c = read(critters, CRITTERS);
            var p = read(prestige, PRESTIGE);
            byte[] cExpected = cBytesWithOrdinal(critters);
            var pAnnotations = redirects(p);
            check(!crittersAt(c).values.contains("ordinal") && pAnnotations.contains(HANDLER), "Conflict not present in inputs");
            apply(transforms, c);
            apply(transforms, p);
            check(crittersAt(c).values.getLast().equals(1) && java.util.Arrays.equals(cExpected, bytes(c)),
                "Critters redirect was not limited to ordinal 1 or other bytes changed");
            check(pAnnotations.equals(redirects(p)), "Prestige redirect annotations changed");
            for (var jar : List.of(client, server)) {
                var travel = read(jar, ENTITY).methods.stream()
                    .filter(m -> m.name.equals("travel") && m.desc.equals("(Lnet/minecraft/world/phys/Vec3;)V"))
                    .findFirst().orElseThrow();
                long water = calls(travel, ENTITY, "isInWater", "()Z");
                long move = calls(travel, ENTITY, "moveInFluid", "(Lnet/minecraft/world/level/material/FluidState;Lnet/minecraft/world/phys/Vec3;D)Z");
                check(water == 2 && move == 1, "Unexpected travel calls in " + jar.getName() + ": " + water + "/" + move);
            }
            runPredicate(p);
            System.out.println("PASS: real NeoForge coremods engine; Critters narrowed to ordinal 1; both Prestige redirects retained; client/server travel anchors; 16 predicate combinations and short-circuit order");
        }
    }

    private static AnnotationNode crittersAt(ClassNode critters) {
        var handler = critters.methods.stream().filter(m -> m.name.equals("redirectIsInWater")).findFirst().orElseThrow();
        var redirect = handler.visibleAnnotations.stream().filter(a -> a.desc.equals(REDIRECT)).findFirst().orElseThrow();
        return (AnnotationNode) redirect.values.get(redirect.values.indexOf("at") + 1);
    }

    private static byte[] cBytesWithOrdinal(JarFile critters) throws IOException {
        var node = read(critters, CRITTERS);
        crittersAt(node).visit("ordinal", 1);
        return bytes(node);
    }

    private static byte[] bytes(ClassNode node) {
        var writer = new ClassWriter(0);
        node.accept(writer);
        return writer.toByteArray();
    }

    private static List<String> redirects(ClassNode node) {
        return node.methods.stream().filter(m -> m.visibleAnnotations != null &&
                m.visibleAnnotations.stream().anyMatch(a -> a.desc.equals(REDIRECT))).map(m -> m.name).toList();
    }

    @SuppressWarnings("unchecked")
    private static void apply(List<ITransformer<?>> transforms, ClassNode node) {
        var transformer = (ITransformer<ClassNode>) transforms.stream().filter(t -> t.targets().stream()
            .anyMatch(target -> target.className().replace('.', '/').equals(node.name))).findFirst().orElseThrow();
        check(transformer.transform(node, null) == node, "Unexpected transformed node");
    }

    private static ClassNode read(JarFile jar, String name) throws IOException {
        var node = new ClassNode();
        try (var in = jar.getInputStream(jar.getJarEntry(name + ".class"))) {
            new ClassReader(in).accept(node, 0);
        }
        return node;
    }

    private static long calls(MethodNode method, String owner, String name, String desc) {
        return java.util.Arrays.stream(method.instructions.toArray()).filter(i -> i instanceof MethodInsnNode call
                && call.owner.equals(owner) && call.name.equals(name) && call.desc.equals(desc)).count();
    }

    public static final class Probe {
        final int bits;
        final StringBuilder trace = new StringBuilder();
        Probe(int bits) { this.bits = bits; }
        public boolean isInWater() { trace.append('W'); return (bits & 1) != 0; }
        public static boolean lava(Probe probe) { probe.trace.append('L'); return (probe.bits & 6) == 6; }
        public static boolean slime(Probe probe) { probe.trace.append('S'); return (probe.bits & 8) != 0; }
    }

    private static void runPredicate(ClassNode prestige) throws Exception {
        var method = prestige.methods.stream().filter(m -> m.name.equals(HANDLER)).findFirst().orElseThrow();
        check(calls(method, "wanzi/compat/SeaBunnyTravel", "isOnSeaBunnySlime", "(L" + ENTITY + ";)Z") == 1,
            "Transformed handler must use exactly one slime fallback");

        // Run the real rewritten control flow with probe calls instead of game objects.
        String probe = Probe.class.getName().replace('.', '/');
        method.access = Opcodes.ACC_PUBLIC | Opcodes.ACC_STATIC;
        method.desc = "(Ljava/lang/Object;L" + probe + ";)Z";
        method.parameters = null;
        method.localVariables = null;
        method.visibleAnnotations = null;
        for (var instruction : method.instructions) {
            if (instruction instanceof MethodInsnNode call) {
                call.owner = probe;
                call.name = switch (call.name) {
                    case "prestige$lavaLoverInLava" -> "lava";
                    case "isOnSeaBunnySlime" -> "slime";
                    case "isInWater" -> "isInWater";
                    default -> throw new AssertionError("Unexpected call: " + call.name);
                };
                call.desc = call.desc.replace(ENTITY, probe);
            }
        }
        var writer = new ClassWriter(ClassWriter.COMPUTE_FRAMES);
        writer.visit(Opcodes.V21, Opcodes.ACC_PUBLIC, "SeaBunnyPredicateFixture", null, "java/lang/Object", null);
        method.accept(writer);
        var fixture = MethodHandles.lookup().defineHiddenClass(writer.toByteArray(), false).lookupClass();
        var predicate = fixture.getMethod(HANDLER, Object.class, Probe.class);
        for (int bits = 0; bits < 16; bits++) {
            var input = new Probe(bits);
            boolean water = (bits & 1) != 0;
            boolean lavaLoverInLava = (bits & 6) == 6;
            boolean expected = water || lavaLoverInLava || (bits & 8) != 0;
            check(predicate.invoke(null, null, input).equals(expected), "Wrong result: input " + bits);
            check(input.trace.toString().equals(water ? "W" : lavaLoverInLava ? "WL" : "WLS"), "Wrong call sequence: input " + bits);
        }
    }

    private static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
}
