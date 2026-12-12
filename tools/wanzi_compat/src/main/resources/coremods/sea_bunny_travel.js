var Opcodes = Java.type('org.objectweb.asm.Opcodes');
var InsnList = Java.type('org.objectweb.asm.tree.InsnList');
var MethodInsnNode = Java.type('org.objectweb.asm.tree.MethodInsnNode');
var VarInsnNode = Java.type('org.objectweb.asm.tree.VarInsnNode');

var livingEntity = 'net/minecraft/world/entity/LivingEntity';
var predicateDescriptor = '(L' + livingEntity + ';)Z';

function findHandler(node, name) {
    var methods = node.methods;
    for (var i = 0; i < methods.size(); i++) {
        var method = methods.get(i);
        if (method.name === name && method.desc === predicateDescriptor && method.access === Opcodes.ACC_PRIVATE) {
            return i;
        }
    }
    throw new Error('Unexpected handler in ' + node.name + ': ' + name + predicateDescriptor);
}

function annotationValue(annotation, key) {
    var values = annotation.values;
    for (var i = 0; i < values.size(); i += 2) {
        if (values.get(i) === key) {
            return values.get(i + 1);
        }
    }
    return null;
}

function narrowCrittersRedirect(node) {
    var method = node.methods.get(findHandler(node, 'redirectIsInWater'));
    var annotations = method.visibleAnnotations;
    if (annotations.size() !== 1 || annotations.get(0).desc !== 'Lorg/spongepowered/asm/mixin/injection/Redirect;') {
        throw new Error('Unexpected Critters travel redirect annotation');
    }
    var redirect = annotations.get(0);
    var selector = annotationValue(redirect, 'method');
    var at = annotationValue(redirect, 'at');
    if (selector.size() !== 1 || selector.get(0) !== 'travel(Lnet/minecraft/world/phys/Vec3;)V' ||
        annotationValue(at, 'value') !== 'INVOKE' || annotationValue(at, 'ordinal') !== null ||
        annotationValue(at, 'target') !== 'L' + livingEntity + ';isInWater()Z') {
        throw new Error('Unexpected Critters travel redirect selector');
    }

    // NeoForge travel has two water calls. Keep Critters on the second only;
    // Prestige owns ordinal 0 and gains the same slime check there.
    at.values.add('ordinal');
    at.values.add(1);
    return node;
}

function extendPrestigeRedirect(node) {
    var method = node.methods.get(findHandler(node, 'prestige$lavaCountsAsWater'));
    var instructions = method.instructions;
    var code = [];
    for (var i = 0; i < instructions.size(); i++) {
        var instruction = instructions.get(i);
        if (instruction.getOpcode() >= 0) {
            code.push(instruction);
        }
    }
    if (code.length !== 10 || code[1].getOpcode() !== Opcodes.INVOKEVIRTUAL ||
        code[1].owner !== livingEntity || code[1].name !== 'isInWater' || code[1].desc !== '()Z' ||
        code[4].getOpcode() !== Opcodes.INVOKESTATIC || code[4].owner !== node.name ||
        code[4].name !== 'prestige$lavaLoverInLava' || code[4].desc !== predicateDescriptor ||
        code[6].getOpcode() !== Opcodes.ICONST_1 || code[8].getOpcode() !== Opcodes.ICONST_0 ||
        code[9].getOpcode() !== Opcodes.IRETURN) {
        throw new Error('Unexpected water/lava predicate in ' + node.name);
    }

    // Only substitute the false result. The two original true branches and frames stay intact.
    var fallback = new InsnList();
    fallback.add(new VarInsnNode(Opcodes.ALOAD, 1));
    fallback.add(new MethodInsnNode(Opcodes.INVOKESTATIC, 'wanzi/compat/SeaBunnyTravel',
        'isOnSeaBunnySlime', predicateDescriptor, false));
    instructions.insertBefore(code[8], fallback);
    instructions.remove(code[8]);
    return node;
}

function initializeCoreMod() {
    return {
        'narrowCrittersTravelRedirect': {
            'target': {'type': 'CLASS', 'name': 'io.github.bonsaistudi0s.crittersandcompanions.common.mixin.LivingEntityMixin'},
            'transformer': narrowCrittersRedirect
        },
        'extendPrestigeTravelRedirect': {
            'target': {'type': 'CLASS', 'name': 'org.hanyu.kaleidoscope_prestige.mixin.LivingEntityTravelMixin'},
            'transformer': extendPrestigeRedirect
        }
    };
}
