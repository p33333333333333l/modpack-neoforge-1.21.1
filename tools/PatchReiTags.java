import java.io.*;
import java.nio.file.*;
import java.security.MessageDigest;
import java.util.HexFormat;
import java.util.zip.*;
import org.objectweb.asm.*;
import static org.objectweb.asm.Opcodes.*;

// Run with Java 21 and ASM on the classpath. Arguments: original.jar patched.jar
class PatchReiTags extends ClassVisitor {
    static final String ORIGINAL = "dae9610fd6da7bbd55c7836fcce4bb25e86e7bd000d383c9caa54b506141e2ee";
    static final String TARGET = "me/shedaniel/rei/plugin/common/displays/tag/TagNodes$Client.class";
    static final String MANAGER = "dev/architectury/networking/NetworkManager";
    static final String SPLIT = "dev/architectury/networking/transformers/SplitPacketTransformer";
    static final String PREFIX = "(L" + MANAGER + "$Side;Lnet/minecraft/resources/ResourceLocation;";
    static final String RECEIVER = "L" + MANAGER + "$NetworkReceiver;)V";
    int matches;

    PatchReiTags(ClassWriter writer) { super(ASM9, writer); }

    @Override public MethodVisitor visitMethod(int access, String name, String desc, String sig, String[] errors) {
        var method = super.visitMethod(access, name, desc, sig, errors);
        if (!name.equals("init") || !desc.equals("()V")) return method;
        return new MethodVisitor(ASM9, method) {
            @Override public void visitMethodInsn(int op, String owner, String name, String desc, boolean itf) {
                if (op == INVOKESTATIC && owner.equals(MANAGER) && name.equals("registerReceiver")
                        && desc.equals(PREFIX + RECEIVER)) {
                    // Mirror TagNodes.init on the dedicated server, before Architectury decodes the buffer.
                    visitTypeInsn(NEW, SPLIT);
                    visitInsn(DUP);
                    super.visitMethodInsn(INVOKESPECIAL, SPLIT, "<init>", "()V", false);
                    super.visitMethodInsn(INVOKESTATIC, "java/util/Collections", "singletonList",
                            "(Ljava/lang/Object;)Ljava/util/List;", false);
                    visitInsn(SWAP); // side, id, transformers, receiver
                    desc = PREFIX + "Ljava/util/List;" + RECEIVER;
                    matches++;
                }
                super.visitMethodInsn(op, owner, name, desc, itf);
            }
        };
    }

    public static void main(String[] args) throws Exception {
        byte[] jar = Files.readAllBytes(Path.of(args[0]));
        if (!HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(jar)).equals(ORIGINAL))
            throw new IllegalArgumentException("Expected official REI 16.0.799 NeoForge");
        var output = new ByteArrayOutputStream();
        var writer = new ClassWriter(ClassWriter.COMPUTE_MAXS);
        var patch = new PatchReiTags(writer);
        try (var in = new ZipInputStream(new ByteArrayInputStream(jar)); var out = new ZipOutputStream(output)) {
            for (ZipEntry entry; (entry = in.getNextEntry()) != null;) {
                var copy = new ZipEntry(entry.getName());
                copy.setTimeLocal(entry.getTimeLocal());
                out.putNextEntry(copy);
                if (entry.getName().equals(TARGET)) {
                    new ClassReader(in.readAllBytes()).accept(patch, 0);
                    out.write(writer.toByteArray());
                } else in.transferTo(out);
                out.closeEntry();
            }
        }
        if (patch.matches != 1) throw new IllegalStateException("Expected exactly one tag receiver");
        Files.write(Path.of(args[1]), output.toByteArray(), StandardOpenOption.CREATE_NEW);
    }
}
