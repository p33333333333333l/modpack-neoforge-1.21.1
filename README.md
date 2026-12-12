# NeoForge 1.21.1 休闲生活服

Minecraft **1.21.1** · NeoForge **21.1.268** · Java **21**。原版风格的多人休闲生活整合包。

## 当前状态

截至 2026-12-12：

- [官网客户端](https://mc.p3l.me/downloads/latest.mrpack) `20261212-4c46424` 与发布附件逐字节一致。内测服已冷备并用原世界升级，未换档。**请先导入新版客户端再进服**，酒馆装饰的网络通道有变化。两条线路的游戏列表和网页地图正常，实际进服、重连和存档内容待[联测](#首测清单)。
- 双端已加装 Quark Oddities。隔离服已确认七项功能开启，[背包和两种附魔台的配方](#已知问题与补丁)已核对。背包存取、死亡结算和附魔界面待联测。
- [REI 提示遮挡补丁](#已知问题与补丁)已在本机背包界面实测通过：展开原版配方书后，「压缩盒」的说明能完整显示。工作台界面待[首测](#首测清单)。
- 新客户端的[默认按键](overrides/client/configureddefaults/options.txt)已与本机核对，167 项一致。已有实例保留玩家键位，首次启动和升级效果待[首测](#首测清单)。
- 12-12 内测服已用全新随机种子和新版 [FTA 预设](#地形)重新开图。启动日志确认平原和草原垂直缩放均为 `0.55`。已读档核对，新出生点周围半径 2,000 格的方形区域内，63,001 个区块全部为 `full`。地表落差和洞口数量待[首测](#首测清单)。
- 内测服已部署[道路自动补绘](#已知问题与补丁)，玩家无需更新客户端。出生点附近的石桥、村道和另外三段断路已接通，重启后游戏列表和网页地图正常。已核对存档，待[进服步行验收](#首测清单)。预生成完成不代表所有道路都已铺好，旧路仍可能错位。
- 官网客户端和专服包均包含同一份道路补绘脚本，单人世界待实测。
- 从 `20261212-ee81e7a` 起，补充汉化随客户端更新，内测服已停止推送。官网下载包与正式附件逐字节一致，已核对 147 份译文和署名。本机已同步，重启后两条线路的游戏列表和网页地图均可访问。单人显示和进服提示待[首测](#首测清单)。
- 本机客户端和新实例预设已用 Vanilla Ultra 0.9 替换 Stay True。已核对资源包文件和启用顺序，Create Ultra 2.8 优先。LabPBR 显示效果与帧时间待[首测](#首测清单)。
- 双端移除 Harvest Sweep，收割、食物和燃料提示统一用 Quark。旧实例退出游戏后移出 `mods/harvestsweep-1.0.3-1.21.1-neoforge.jar`，客户端另按[物品提示说明](#功能与资源重叠)关闭重复提示。收割范围与提示显示待实测。
- 本机客户端和内测服已移除 Sable: MaidRagdoll 及 RagdollLib。内测服已冷备并用原世界重启，游戏列表查询正常，女仆跟随登船待联测。其他旧实例请退出游戏，从 `mods/` 移出 `sablemaidragdoll-2.3.3-beta-hotfix.jar` 和 `sableragdolllib-1.6-beta.jar`。
- 新客户端让远景处理和铁路规划后台线程自动按硬件分配；单人世界沿用专服的铁路规划范围预设，缩小首次扫描范围。已有实例保留原配置，帧时间和单人开图耗时待实测。
- 当前锁定清单共 263 条。196 个 JAR 为双端，47 个仅客户端，2 个仅服务端（Vouch、Heracles 官方版），另有 18 个客户端外置包。客户端应有 243 个 JAR 和 18 个锁定包，标准服务端应有 198 个 JAR。游戏内项目见首测清单。[锁定清单](pack.lock.json)
- [模组更新核查](#模组更新核查)：升级 29 项，新增双端前置 TxniLib。Sodium 和 Sodium Extra 因 Sable 内嵌的 Veil 版本限制保留旧版。本机按正式发布包装配的独立客户端已通过文件校验，Axolotl 暂无现成实例，待导入复核。
- 登录需要正版验证和 Vouch 0.4.1 的本服独立密码，换图保留原登录数据。
- BlueMap 移出标准服务端配装，内测服在清单之外单独保留一份，网页地图 `map.p3l.me` 已恢复。BlueMap 只在区域文件保存后更新，已保存的区块才会上地图，预生成的区块和玩家新走到的区域要等保存后才陆续上地图。带 BlueMap 的这次启动没有再触发看门狗。见[已知问题与补丁](#已知问题与补丁)。
- 12-12 因藏宝图闪退，内测服和锁定清单已移除训练假人及其兼容补丁。已有客户端更新时也需移出两个旧 JAR。重连和地图显示待联测。见[已知问题与补丁](#已知问题与补丁)。

## 安装

在 [Releases](https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/tag/latest) 下载最新构建：

- **客户端**用 Axolotl Launcher 或 Prism Launcher 导入 `.mrpack`，启动器会下载模组及 Heracles 补丁。部分启动器可能限制 CurseForge 下载，含此类链接的包不能上传到 Modrinth 网站。
- **服务端**用 Python 3.8+，解压 ZIP 后运行 `python3 -B install_server.py /path/to/server`。脚本校验 NeoForge 安装器后执行，再下载并校验模组、复制配置和地形数据包。升级前先停服并备份，移出不在当前服务端清单中的 JAR。`--force` 会覆盖同名预置文件。接受 Minecraft EULA 后可加 `--accept-eula` 写入同意记录。详见 Release 说明。

新实例预设启用资源包，语言为简体中文，最大帧率为无限制。为减轻帧率压力，渲染距离 10、模拟距离 8、粒子「减少」、生物群系过渡 1、关闭实体阴影、云为「快速」。视场角默认 100，界面尺寸默认 5（窗口放不下时游戏自动降到最大可用档）。默认开启高级提示框（物品提示显示物品 ID 和耐久，等同按 F3+H）。原版会把 `advancedItemTooltips` 写进每个实例的 `options.txt`，所以这项只对新实例生效，已有实例按一次 F3+H 即可。Distant Horizons 默认不渲染（「Distant Horizons 设置 → 启用渲染」可打开）。光影默认开启 Complementary Unbound，设置按维护者当前配置预置（`configureddefaults/config/iris.properties` 和 `configureddefaults/shaderpacks/ComplementaryUnbound_r5.10.1.zip.txt`）：阴影渲染距离 32，日月样式 `SUN_MOON_STYLE_DEFINE=1`，资源包支持与视差映射详见下文，其余为光影默认值。显卡吃力时可在「视频设置 → 光影包」关闭。Complementary Unbound 自带的语言文件只有英文，许可也不允许整合包改动光影包内容，所以光影设置的中文放在 `kubejs/assets/minecraft/lang/zh_cn.json`。这份译文是本整合包自己翻译的，KubeJS 会把它作为常驻资源加载，Iris 查找选项名时会优先用游戏语言表里的条目，所以不用改光影包，玩家也不用做任何操作。光影更新后运行 `python3 tools/shader_lang.py <光影包 zip>` 检查有没有缺漏或多余的键。Diorama 地图按维护者当前设置预置（`configureddefaults/diorama/config.json`）：左上角 96 像素方形小地图、锁定北向，显示指南针、坐标和生物群系，雷达显示玩家、生物和掉落物头像，死亡点、床位置和路点都会标出。多人游戏列表预置「丸子星（国内线路）」`mc.p3l.me` 和「丸子星（海外线路）」`mc-global.p3l.me`（`configureddefaults/servers.dat`）。这些预设由 Configured Defaults 在实例没有对应文件时写入，`options.txt` 缺的项会补上，更新整合包不会覆盖玩家改过的设置。

新实例使用[整合包默认按键](overrides/client/configureddefaults/options.txt)。左 Ctrl 疾跑，`M` 打开地图，`N` 打开路点列表，小键盘 `+` 新建路点，`B` 切换提灯。切换光影默认未绑定。鼠标中键在世界里选取方块，在容器界面整理容器或玩家物品栏。改键界面可能标红，但这两个场景不冲突。已有实例想采用整套新键位，请先退出游戏，备份实例根目录的 `options.txt`，只将其中以 `key_` 开头的行替换为新版 `configureddefaults/options.txt` 中的同类行，保留其余设置。

服务端安装脚本给新建的 `server.properties` 写入 `difficulty=normal`，已有实例需自行确认这一项；内测服已改为普通。移除 Moonlight 后，睡眠跳过夜晚的比例、Millager 野外戍民巡逻队和 Promaid 殉道坛生成沿用原版及各模组自身的默认值，已有世界保留这几项的存档值。

新版客户端通过 `kubejs/assets/` 加载补充汉化。选择简体中文后，菜单、单人游戏和联机都能使用，无需另装资源包。旧实例请更新客户端；如果曾手动启用本整合包的 `*-zh_cn-*.zip`，升级后请停用旧包，避免它覆盖新译文。I18n 会自动更新，同名条目的译名取决于资源包优先级。

保留模组自带的中文，包括进度高级提示里的「群组：stone」。只有自行补译时才按玩家理解玩法和操作的需要取舍，调试字段、内部 ID、条件名和命令参数不另作翻译。

[补充汉化](translations/zh_cn/)含 147 个命名空间、9,924 个不以 `_` 开头的键。约 2,400 条译文来自 CFPA 和其他公开汉化，其余由本整合包自行翻译。译文以 CC BY-NC-SA 4.0 发布，来源和许可见 [CREDITS](translations/zh_cn/CREDITS.md)。

Heracles 任务教程和 PackMenu 支持者页使用[客户端默认文件](overrides/client/configureddefaults/)。另有三本指南的正文尚未补译：Hexalia 和车万女仆的 Patchouli 手册分别有 32 和 55 个英文条目，Aquamirae 的 MCG 指南由独立目录管理，需先确认联网更新会不会覆盖译文。

资源包从下到上依次为 Serilum Mod Translations（Collective 在非英文语言下联网下载的 Serilum 模组译文。原版读取启用列表时这个包还没下载，会把它从列表里删掉，所以整合包预置了它的 `data/serilum/translations/pack.mcmeta`，让它从首次启动起就处于启用状态。首次下载的译文要按 F3+T 或重启后才显示）、模组自带包、Vanilla Ultra、Create Ultra、机械动力附属汉化、Modded Swords x Punchy!、Hyper Punchy、Punchy Swimming Fix、Drigo 3D Lanterns、Just 3D Potions、Animated 3D Wind Charge、Fresh End Crystal、Itemed arrows、Waystones 材质、I18n 汉化、钠汉化、Explorer's Compass 结构汉化。Punchy Swimming Fix 只标了 1.21.9 以后的包格式，内容只有 Punchy 的动作文件；它和结构汉化一样预设为「不兼容仍启用」。

新实例的 Complementary Unbound 预设使用 LabPBR（`RP_MODE=3`），关闭视差遮蔽映射（POM）。已有实例移除 Stay True，下载 Vanilla Ultra 和 Create Ultra 并按上述顺序启用，再到「视频设置 → 光影包 → 光影包设置」将「资源包支持」设为 LabPBR。

| 包 | 版本 | 用途 |
|---|---|---|
| [Vanilla Ultra](https://modrinth.com/resourcepack/vanilla-ultra-pbr/version/khI6BGOg) | 0.9 | 原版方块的 LabPBR 材质 |
| [Itemed arrows](https://modrinth.com/resourcepack/7ZutAWfU/version/vz0L4dTc) | 2 | 射出的箭显示成物品图标的样子 |
| [Fresh Waystones](https://modrinth.com/resourcepack/BcyGAwlg/version/p9SyNNXU) | 3.4 | Waystones 外观 |
| [Modded Swords x Punchy!](https://modrinth.com/resourcepack/dJ0eaUH6/version/uAIEPgpB) | 1.5.2 | 模组剑的 Punchy 握持动作 |
| [Hyper Punchy](https://modrinth.com/resourcepack/NVBMhec4/version/kZtBCHN5) | 2.8 | Punchy 的整套手部动作 |
| [Punchy Swimming Fix](https://modrinth.com/resourcepack/3gVQbJ6U/version/MPapteuB) | 0.1 | 修正 Punchy 的游泳动作 |
| [Drigo 3D Lanterns x Punchy](https://modrinth.com/resourcepack/X4S78Ho4/version/QOcINZ2E) | 1.1.0 | 手持灯笼显示为 3D |
| [Just 3D Potions 1.21 Backport](https://modrinth.com/resourcepack/HJHc17pH/version/GkDN5SwX) | 1.0.0 | 药水瓶 3D 模型 |
| [Animated 3D Wind Charge](https://modrinth.com/resourcepack/EHP4vB6U/version/1E4Djhpf) | v1.0 | 风弹 3D 动画 |
| [Fresh End Crystal x Punchy](https://modrinth.com/resourcepack/rDe65SM5/version/4UR0FQTn) | 1.0 | 手持末影水晶的 3D 模型和动作 |
| [Translations for Sodium](https://modrinth.com/resourcepack/yfDziwn1/version/TIpF6VOz) | v9.3.0 | Sodium 设置汉化 |
| [Explorer's Compass 结构汉化](https://modrinth.com/resourcepack/nphazg3u/version/Qhg472r3) | v3.3 | 探险家指南针的结构名汉化 |
| [机械动力附属汉化包](https://modrinth.com/resourcepack/b1AN6IrD/version/6IpPawOQ) | 2.0.1 | 补充 Sable 等模组的缺失译名 |
| [Complementary Unbound](https://modrinth.com/shader/R6NEzAwj/version/6R8q1g3h)（光影） | r5.10.1 | 需要 Iris |
| [Create Ultra](https://modrinth.com/resourcepack/create-ultra-pbr/version/JYLtWbwN) | 2.8 | 机械动力及部分附属的 LabPBR 材质 |
| [Towers of the Wild: Reworked](https://modrinth.com/datapack/iqOgCgNa/version/ZX6y4Poc)（数据包） | 4.4.4 Regular | 野外高塔 |
| [Hopo Better Ruined Portals](https://modrinth.com/datapack/hIpLSyga/version/LPzbrvx2)（数据包） | 1.4.4b | 废弃传送门改版 |
| [Panda Temple](https://modrinth.com/datapack/z0qJSbtP/version/iH5FicSI)（数据包） | V1-1.21+ | 竹林熊猫神殿 |

I18n 汉化包由 I18n Update Mod 在运行时生成，不计入锁定清单的外置包。

实例根目录 `datapacks/` 里的 4 个 ZIP 需手动启用，其中 `reterraforged-preset-1.21.1.zip` 是新世界用的 FTA 地形预设。单人新世界在「创建世界 → 更多 → 数据包」拖入 ZIP，世界类型保持默认，专服放进世界目录的 `datapacks/`。已有世界只在新区块生成这些结构。FTA 隔离服已验证三个包共同加载、重启和退出正常，能定位高塔和熊猫神殿。废弃传送门定位及单人导入见[首测清单](#首测清单)。

服务端安装器先核对手动安装项，再将需要更新的模组下载到临时目录。整批校验通过后才替换 JAR，替换或最终校验失败时尝试恢复原 JAR。回滚不包括 NeoForge、配置和世界，升级前仍需停服备份。

安装脚本只补齐 `user_jvm_args.txt` 中缺少的 Country Roads 参数。已有的 `-Dcountryroads.scanThreads` 和 `-Dcountryroads.deferAll` 即使用单引号或双引号包住整项，也保留自定义值。旧版脚本若已追加重复项，升级前请删掉多余的默认值。

### 校验已有实例

在仓库根目录运行，把参数换成实例目录。脚本只读核对 `mods/` 顶层 JAR 的文件名和 SHA-256，客户端也核对清单内的资源包、光影包和数据包。为兼容不区分大小写的文件系统，同一端的锁定路径不能仅大小写不同。随包复制的 FTA 预设是预置文件，独立于锁定清单。

```sh
python3 -B verify_pack.py pack.lock.json client "$CLIENT_INSTANCE"
python3 -B verify_pack.py pack.lock.json server "$SERVER_INSTANCE"
```

## 构建与发布

- 推送到 `main` 且改了 `pack.lock.json`、`overrides/`、`translations/`、`licenses/`、`tools/`、`verify_pack.py` 或 `.github/workflows/release.yml` 时，GitHub Actions 重新构建并更新滚动的 `latest` Release。推送 `v*` 标签会生成对应版本的 Release，也可以手动触发。
- 本地构建用 `python3 -B tools/build_release.py`，产物在 `dist/`。
- 补充汉化和署名只随客户端 `.mrpack` 更新，不再生成独立汉化 ZIP 或服务端推送清单。保留历史汉化附件，供尚未升级的服务器使用。
- 发布流程先运行 `python3 -B -m unittest discover -s tests` 和 `node tests/test_country_roads.js`，构建后用 Java 21 从服务端 ZIP 安装到临时目录，按仓库清单校验服务端 JAR，并逐字节比对 FTA 预设和道路补绘脚本。任一步失败就停止发布。此步骤不启动游戏服。
- Release 附带版本号的客户端 `.mrpack`、服务端 ZIP 和 Heracles 补丁 JAR，补丁的 MIT 许可证在 Release 正文。其余模组用官方下载地址。构建核对锁定的 SHA-256 和清单中已有的 SHA-512，再从实际下载的文件计算 `.mrpack` 索引所需的 SHA-1 和 SHA-512。
- `main` 的 `latest` Release 额外提供固定文件名 `modpack-neoforge-1.21.1.mrpack`，内容与同次构建的带版本号附件完全相同。更新 Release 时清理旧整合包附件，保留旧包引用的补丁 JAR。[下载最新发布的客户端整合包](https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/download/latest/modpack-neoforge-1.21.1.mrpack)
- 构建从 `latest` 下载并校验 Heracles 补丁。发布时保留摘要相同的补丁附件，补丁内容有变化时使用新文件名。若误删 `latest`，先恢复 Release 及补丁 JAR，再触发构建。
- 两端预置文件按实例根目录的相对路径放入 `overrides/client/` 或 `overrides/server/`。构建前会检查两端各自的铁路配置，以及共用的 FTA 预设、`promaid-common.toml`、道路补绘脚本、矩阵附魔台配方和 Easy Magic 排除标签，缺失、同名目录或符号链接都会中止构建。
- CurseForge CDN 优先用 `edge.forgecdn.net`。Spice of Life: Carrot Edition 的 `/files/7374/098/` 曾返回 403，改用 `edge.forgecdn.net/files/7374/98/` 可下载。

## 服务器维护

- 改配装前先冷备世界和 Vouch 数据。
- 停推旧版汉化前，先从官网下载新版 `.mrpack`，核对 `overrides/kubejs/assets/` 下的补充译文和 `overrides/kubejs/zh_cn-CREDITS.md`。通知玩家更新客户端后，停服并备份 `server.properties`。新版 `install_server.py` 升级时会清理指向本项目旧汉化附件的推送设置，保留服主自配的其他资源包。也可在确认 `resource-pack` 指向本项目旧汉化包后，手动删除 `resource-pack`、`resource-pack-sha1`、`require-resource-pack` 和 `resource-pack-prompt` 四项，再启动服务器。之后更新译文无需改服。
- 临时实例升级验证通过：用服务端 ZIP 的安装器加 `--skip-neoforge` 升级，旧汉化的四项推送设置已清除，其他配置行逐字节不变，当时的服务端 JAR 和 FTA 预设均通过校验。此项未启动游戏服。
- rcon 平时关闭，需要时临时打开，用完关闭并重启。
- 专服冒烟测试要求到达 `Done` 后进程持续存活，游戏列表状态查询有响应。执行 `stop` 后各维度保存、进程以 `0` 退出、`level.dat` 非空。检查日志中是否有新增 `ERROR` 或 `FATAL`，已知启动和停服报错见[已知问题与补丁](#已知问题与补丁)。

## 地形

主世界用 ReTerraForged: From the Ashes（FTA）0.0.37，双端安装。客户端装它是为了单人世界也用同一套地形，联机时不依赖客户端这一份。预设是 [fta-isles-v2](presets/reterraforged/fta-isles-v2.json)，世界高度 576（Y-64 到 Y511）。

- **预设只在世界第一次启动前生效**：专服把数据包 [reterraforged-preset-1.21.1.zip](overrides/server/world/datapacks/reterraforged-preset-1.21.1.zip) 放进世界的 `datapacks/`，`level-type` 保持 `minecraft:normal`。单人用实例 `datapacks/` 里的同一个文件（构建时从服务端这份复制进 `.mrpack`，仓库不另存），在创建世界时拖入。
- **平地起伏。** 新世界将 FTA 的 `plains` 和 `steppe` 垂直缩放从 `1.0` 调到 `0.55`，保留山地、河流和群岛参数。旧世界升级时保留原地形包，避免新旧区块交界处出现落差。
- **地表裂隙。** 平原、向日葵平原、积雪平原、草甸、热带草原和热带草原高原的 `neoforge:remove_carvers` 现在同时限制峡谷（`minecraft:canyon`）和普通洞穴（`minecraft:cave`），保留深层洞穴。全局峡谷概率仍为 `0.005`，传统洞穴概率 `0.07`，面条洞穴限制在 `Y < 48`。内测服原预设只在上述群系移除峡谷，出生点周围 2,000 格内的平原仍有 12 处疑似深沟，部分可能是坡地。新版群系规则和实际高度差待[首测](#首测清单)。
- **首次启动慢**：12-09 的 FTA 世界第一次启动到 `Done` 用了 494 秒，主要是 Country Roads 扫描道路时调用 FTA 的地形计算，之后重启约 6 秒。12-11 的新世界第一次启动用了 27.6 秒，之后两次重启约 9 秒。
- **Millager**：`command_post_scan_radius` 从 6 改为 2。它在主线程同步取区块，FTA 测试服上触发过 60 秒看门狗崩溃。

### 为什么换成 FTA

原版村庄建在坡上时，农田的水可能顺坡淹村。旧方案 UltraTerraForged（UTG）用 Improved Village Placement（IVP）把村庄限制在平地。FTA 维护者称其地形生成会避开山地来放村庄等地表结构。12-08 用同一种子和相同的其余模组对比，村庄统计范围为出生点周围 1,000 格。[MC-140619](https://mojira.dev/MC-140619)

| 指标 | UTG + IVP | FTA 默认预设，无 IVP |
|---|---|---|
| 新世界首次启动 | 57–60 s | 134 s，之后重启 3 s |
| `/locate` 针叶林村庄 | 7.3 s | 1.0 s |
| Infinite Railways 首次规划 | 超过 1 小时未完成 | 97 s，152 站 |
| 村庄、被淹的村庄 | 1、0 | 10、0 |

这组耗时反映两套方案的整体表现，FTA 默认预设也更平缓。

新世界沿用河流、群岛和大陆设置，但种子已变，旧世界的水面占比和岛屿分布不再适用。

改世界高度要同步改生成好的文件：`dimension_type/overworld.json` 和 `noise_settings/overworld.json` 的高度，`density_function/overworld/depth.json` 的梯度终点，以及洞穴 `spaghetti_2d.json` 的上限（`noodle.json` 已封顶在 `Y < 48`）。专服不能导出预设，要用客户端预设界面的 Export As Datapack。

## Infinite Railways

Create: Infinite Railways 0.3.1 和前置 Railways Untold 1.2.2 装在两端，满足它对 Create `[6.0.10,7)` 和 Railways Untold `[1.2.2,1.3)` 的要求。项目只有 Discord，没有公开 issue 区。服务端配置在 [overrides](overrides/server/config/infiniterailways-common.toml)：

| 选项 | 值 | 原因 |
|---|---|---|
| `precomputeRadius` | 8000 | 默认 30000 时首次扫描要好几个小时。 |
| `useMainLines` | false | 主干线按半径 30000 设计，缩到 8000 后一条都规划不出来。关闭后相邻车站直连。 |
| `maxConnectDist` | 4000 | 相邻车站直连的最远距离。 |
| `avoidStructures` | false | 开启后要逐个核对约 9 万个结构，预计 6 小时以上。 |
| `backgroundThreads` | 单人 `0`，专服 `4` | 单人由模组自动分配，专服固定 4 个后台线程。 |

客户端线程数使用模组的自动分配；单人首次规划半径从 30,000 格降至 8,000 格，按半径平方估算，覆盖面积约为原来的 7%。这是范围变化，不代表耗时同比缩短。线路随探索分批规划，不再主动绕开非村庄结构。联机仍由专服决定线路。

已有实例不会覆盖 `config/infiniterailways-common.toml`。要沿用新预设，先退出游戏，备份单人存档和原配置，再将规划半径和线路选项同步到该文件；这个改动会影响该实例所有单人世界后续规划的线路，想保留旧规划规则请另建实例。

- 规划在后台线程运行，结果随停服存盘，重启不用重扫。
- 12-11 新世界首次联机后完成第一轮规划，当时站名数据有 5 条，后续探索时仍观察到规划线程。出生点周围 1,000 格半径内，新旧世界每千个完整区块分别有 115 和 119 个含轨道方块，单计 Create 轨道则是 17 和 4 个。统计含地下轨道，地表线路是否连通仍需试车。
- `/railway build` 预建会卡主线程，用户决定不预建。轨道等玩家走到附近、区块加载时由模组自己铺。
- 0.3.1 缺两个斜向桥梁结构文件（`bridge/stone_deck_diag.nbt`、`stone_railing_diag.nbt`），斜向石桥可能缺桥面或栏杆。
- **断轨与 Country Roads**：12-10 内测服 (1344, −128)→(1344, 0) 一段铺轨失败，日志 `Dropping segment after 600 retries … TRACK GAP HERE`，`/railway repair` 无效。原因是 Infinite Railways 用区块票据在后台加载要铺轨的区块，等这些区块生成完再铺，最多重试 600 次（约 10 分钟，写死在代码里）。Country Roads 1.0.0-beta.10 会让新区块在结构起点和地物两步等周边道路规划完成，只有主线程卡在某个区块上超过 2 秒才放行（`countryroads.waitCapMs`），后台票据加载的区块不会触发这个放行，规划没完成就一直等。当时 3 个扫描线程已满载约 1 小时，那片从没规划过的海面 10 分钟内规划不完。修复是启动参数加 `-Dcountryroads.deferAll=true`：区块不再等道路规划，道路由 `roadsInOldChunks` 随后补画。内测服 18:45 带这个参数重启后，玩家走到断口附近，18:54 断段自动补铺，随后 2 分钟内又铺了 19 段，没有用命令。服务端安装脚本会自动把这项写进 `user_jvm_args.txt`。路边营地另有一处同类等待，`deferAll` 不管它，目前没有发现它卡住铁轨。单人游戏的内置服务端拿不到这个参数（`.mrpack` 不能带 JVM 参数），单人世界里仍可能出现断轨，需要在启动器的 Java 参数里手动加上。以上原因来自反编译两个模组的代码和线程转储，Country Roads 和 Infinite Railways 都没有对应的公开 issue。

## 卡顿

12-08 玩家进服时，主线程等新区块生成，3 分钟内停了 3 次，最长 52 秒。有一次线程转储显示 Millager 0.7.7 的 `millager$findNearStructures` 同步调用 `Level.getChunk`，当时同机其他进程也占用了 CPU 和内存。

12-09（旧世界）无人在线时用 Chunky 预生成出生点周围 1,500 格，43 分钟完成 35,721 个区块。预生成期间 3 次 `Can't keep up`，最长落后 19 秒。覆盖范围内的实际游玩表现待联测。见[首测清单](#首测清单)。

旧世界玩家走出预生成范围后，日志出现 28 次 `Can't keep up`，最长落后 53.9 秒。线程转储显示主线程在原版刷怪阶段同步等区块生成到 `full`（`NaturalSpawner` → `ChunkGenerator.getMobsAt` → `StructureManager.fillStartsForStructure` → `Level.getChunk`）。新世界首次探索时仍可能遇到生成卡顿。

上一张地图预生成到 103 个区块时，Chunky 进度停了约 4 分 36 秒。线程转储显示区块生成线程在 `RoadNetwork.plansNear` 等道路规划，主线程在 `waitUntilNextTick`。Country Roads 报告未找到路线后，Chunky 自行恢复生成。判断预生成是否继续，以 Chunky 自己的区块计数为准，不能只看远景模组的超时提示。

12-10 内测服反复卡顿的主因是 Ketket's FurniCraft 每 tick 序列化全部实体，已移除，见[选装取舍](#选装取舍)。

12-10 移除 FurniCraft 后复查了 02:27–03:39 的日志，期间一名玩家在线约 65 分钟。日志里的 35 条 `SERVER_STALL` 都停在 `waitUntilNextTick`，每条前约 10 秒都有 Multiplayer Server Pause 的 `Saving and pausing game...`。这是唯一在线玩家打开暂停菜单后服务端按 `pauseWhenAllPlayersPaused = true` 暂停，不是卡顿。真正落后只有 03:32 一次 `Can't keep up`，落后 2.9 秒（58 tick）。之后无人在线的 10 小时里，服务端进程 CPU 约 0.3 核，DH 线程没有空转，符合首测 14③ 的空闲条件；有人在线时的内存增长还没观察。

Diorama 提示改用处理器绘图时，影响的是客户端帧率。

新客户端默认关闭 Distant Horizons 渲染，不预设线程数，由模组按硬件选择默认值。已有实例如需恢复自动分配，先退出游戏并备份配置，删除 `config/DistantHorizons.toml` 中 `[common.multiThreading]` 下的 `numberOfThreads` 一行，再把 `config/infiniterailways-common.toml` 中 `[Performance]` 下的 `backgroundThreads` 设为 `0`。重启后核对这两项，保持光影、视距和路线相同，开启远景后比较帧时间尖峰和远景补齐耗时。

12-10 线程转储显示，玩家进服后 Country Roads 的 `CountryRoads-scan` 线程会长时间占满 CPU。它为规划道路反复计算村庄和结构位置，每次都调用 FTA 的地形计算，结果不跨会话保存，每次进服都重算。扫描线程数默认是 CPU 核心数的一半，可用 `-Dcountryroads.scanThreads` 调整。

| 场景 | 扫描线程 | 结果 |
|---|---|---|
| 内测服 12 核，玩家 14:14 进服 60 秒后下线 | 6 | 6 核跑满约 20 分钟，玩家下线后不停 |
| 本机单人存档副本，24 核，`roadsInOldChunks=true` | 12 | 进入后 5 分钟内每分钟耗 476–595 CPU 秒，未停 |
| 同上，`roadsInOldChunks=false` | 12 | 每分钟 537、455、215 CPU 秒，第 4 分钟停 |

按作者的更新日志，`roadsInOldChunks` 也负责补画生成时来不及等规划的区块的道路，关掉可能留下断路，所以保持开启。内测服从 12-10 14:53 起在启动参数加 `-Dcountryroads.scanThreads=3`，把 CPU 让给主线程和区块生成，代价是新地形的道路晚一些画出来。新装专服的做法写在 Release 的服务端安装步骤里。12-10 15:05–15:24 两人在线时实测：3 个扫描线程一直满载，每 30 秒约 90 秒 CPU，相当于 3 个核心。整个进程平时每 30 秒 120–140 秒 CPU，没有出现 "Can't keep up"。

15:21 起整个进程升到每 30 秒约 280 秒 CPU（12 核里的 9 核）。两次线程转储间隔约 22 秒，差值显示 Distant Horizons 的 6 个 `DH-World Gen Thread` 各用约 11 秒，合计约 66 秒，比 Country Roads 的 19.5 秒还多，其余是 G1 回收（10.4 秒）和主线程（9.4 秒）。原因是有玩家打开了客户端远景，服务端按 DH 默认值用 6 个线程、在 4096 区块半径内真实生成区块。服务端预置 `config/DistantHorizons.toml`，把 `numberOfThreads` 降为 2、`maxGenerationRequestDistance` 降为 512 区块（8192 格），远景生成变慢，但最多只占 2 个核心。内测服 15:25 起改用这份配置。这份文件只在服务端安装时随包写入，已有专服要手动改这两项后重启。降配后两人在线的实测待补。

## 选型与排除

- 沿用已定方案：地形 FTA，地图 Diorama 0.13.0，配方查看 REI 16.0.799，机械 Create 6.0.10，航空 Sable 2.0.6 及其附属。渲染用 Sodium 0.8.13、Iris 1.8.14-beta.1 和 Sodium Extra 0.9.5，三者的版本要求只在 Sodium 0.8.13 上重合。
- 优先从用户收藏中选装。端别、版本和前置以平台发行和 JAR 里的声明为准，问题查公开 issue 和发行说明。
- 单人玩家也要能玩到几乎全部内容。改地形、结构、战利品和玩法的模组装双端。Vouch 只用于专服，Heracles 在专服用官方版、客户端用补丁版。平台标为「客户端不支持」的世界生成或数据类模组，联机时由专服运行，单人时由内置服务端运行。

### 选装取舍

| 项目 | 决定 | 依据 |
|---|---|---|
| Quark Oddities 1.21.1 | 双端全开 | 收藏中已有 Oddities、Quark 和 Zeta。Oddities 要求安装 Quark，不限具体版本。使用 [Quark 4.1-490](https://modrinth.com/mod/qnQsVE2z/version/EAcIW3dC)、[Zeta 1.1-41](https://modrinth.com/mod/MVARlG2f/version/K1ud4eOu)（≥ 1 且 < 1.2）和 Quark 内嵌的 Biolith 3.0.14（≥ 3.0.0 且 < 3.1.0）。NeoForge 21.1.268 满足 Quark 和 Zeta 中较高的下限 21.1.252，无需另装库。 |
| Sable: MaidRagdoll 2.3.3-beta-hotfix、RagdollLib 1.6-beta | 12-12 已移除 | 不再使用女仆布娃娃效果。其余模组未声明依赖这两个项目，保留 Sable、车万女仆和 `tlm_sablecompat`。 |
| Create Ultra 2.8 | 客户端默认启用 | 发行支持 1.21.1，已有的 Create、Iris 与 Colorwheel 满足渲染要求。2.8 修正工业铁窗和飞行器贴图错位。采用 LabPBR，飞行器和机械材质待实测。[发行说明](https://modrinth.com/resourcepack/create-ultra-pbr/version/JYLtWbwN) |
| [Vanilla Ultra 0.9](https://modrinth.com/resourcepack/vanilla-ultra-pbr/version/khI6BGOg) | 客户端默认启用 | Vanilla Ultra 支持 1.21.1，主要沿用原版底图，针对 Complementary 的 LabPBR 制作，可关闭 POM。方块法线和高光贴图中 2,211 张为 32×32。与 Create Ultra 2.8 有 10 张同名但内容不同的铜块和红石火把贴图，由上方的 Create Ultra 覆盖。项目页未列公开问题追踪器。 |
| [SPBR Legacy 261207](https://modrinth.com/resourcepack/spbr/version/btgV0mwV) | 低分辨率备选，未启用 | 支持 1.21.1 和 LabPBR，1,973 张方块法线和高光贴图中 1,957 张宽 16 像素，但另有灯笼和药水模型与现有包重叠。社区曾在 1.21.1、Iris 1.8.1 下报告[下界岩视差异常](https://github.com/ShulkerSakura/SPBR/issues/15)，该问题已关闭，本包关闭 POM，未实机复现。 |
| UltimaCraft PBR 1.9 | 暂不装 | 贴图按 UltimaCraft 主包绘制。和 Vanilla Ultra 叠加时，多处法线或高光会套在不同的底图上。1.9 支持 1.21.1，附带的 OptiFine 专用材质不会由 Iris 加载。[项目说明](https://modrinth.com/resourcepack/ultimacraft-pbr) |
| Super Powers 1.72.1 | 12-11 移除 | 用户决定，已移出双端清单、内测服和收藏，并删除配套的 `kubejs/data` 命令回显规避脚本。 |
| WebDisplaysTogether 1.08 + MCEF 2.1.6-1.21.1 | 12-11 暂不装 | 用户决定，改查替代方案。NeoForge 1.21.1 1.08 存在客户端启动崩溃（`OverlayMixin` 找不到 `Gui.screenWidth`）和放置键盘崩溃，公开问题 [#3](https://github.com/He-Horatio/WebDisplaysTogether/issues/3) 未修；专服需手动部署 `mods/mcef-libraries`、Xvfb 及系统库，并由服务端运行无头 Chromium 与 FFmpeg 软编码推流，负载高且无 macOS 编解码构建；另有无头服务端渲染进程崩溃白屏报告（[#1](https://github.com/He-Horatio/WebDisplaysTogether/issues/1)）。均未在收藏中。 |
| WaterFrames 3.0.0-alpha.2 + WATERMeDIA 3.0.4 + WATERMeDIA: Binaries 3.0.4 | 12-11 已收藏待正式版 | 多人看视频首选替代方案，已加入 Axolotl 收藏夹（主模组归 `Neoforge 1.21.1`，两项前置归 `lib`），等 WaterFrames 3.0 正式版再联测。双端装 WaterFrames 与 WATERMeDIA（专服仅跑轻量同步时钟，默认关闭文件服务器），仅客户端装 Binaries（约 152.5 MB，内置 FFmpeg 9.0.3，不再需要 VLC 或 CreativeCore，支持 Win/Linux x64 & ARM64/macOS）。原生支持 B 站（无 Cookie 480p，填 Cookie 最高 1080p/8K）、YouTube（按需下载校验 `yt-dlp`）、Twitch/Kick/直链与直播流；3.0.0-alpha.1 已修 Create 动态结构崩溃（[#294](https://github.com/SrRapero720/waterframes/issues/294)），3.0.0-alpha.2 补了 Sable 立体声兼容。风险：WaterFrames 3.0 仍为 alpha，NeoForge 1.21.1 有 3.x 无声（[#315](https://github.com/SrRapero720/waterframes/issues/315)）和空播放列表加链接崩溃（[#307](https://github.com/SrRapero720/waterframes/issues/307)）未关闭；与默认光影 Complementary Unbound r5.10.1 的显色/过曝及 Create/Sable 联动待实测。2.1.23 正式版依赖旧版 WATERMeDIA 2.1.x 与系统 VLC（Linux 沙盒不兼容、Windows D3D11VA 硬解易静默闪退、Create 列车装电视崩存档），不建议选。 |
| Block Cinema 0.3.0 / WebDisplays 1.21.1 社区移植 | 12-11 不推荐 | 多人看视频备选调研，未在收藏中。Block Cinema 0.3.0（仅 CurseForge、ARR 闭源，发布约 1 个月）支持 YouTube/Twitch/自建 Jellyfin/直链实时同步且专服免装 MCEF，但不支持 B 站且客户端仍依赖 MCEF 2.1.6。WebDisplays Fork 2.6.0（要求非官方 MCEF 2.2.0）与 WebDisplays REMASTER 2.1.0 无真正的多人进度同步；WebDisplay Improved 4.0.0 网页播放仅支持 Windows 64 位。 |
| Raise Sound Limit Simplified 1.1.18（客户端） | 按需联测 | NeoForge 1.21.1 无外置硬前置。提高并发声源上限，并把部分声音处理移出渲染线程。1.1.17 修过声音重载线程问题，1.1.18 调整了并发数据结构。社区曾报告 NeoForge 1.21.1 正常退出时崩溃（[#29](https://github.com/RelativityMC/raise-sound-limit-simplified/issues/29)）。只有密集音效下出现掉音或帧时间尖峰时再单独测，检查连续重载资源、退出游戏和女仆自定义语音。 |
| Dynamic Surroundings 0.4.9（OreCruncher，客户端） | 可选氛围模组 | 有 NeoForge 1.21.1 构建，无外置硬前置。环境音与 Ambient Environment 有重叠，脚步与 Presence Footsteps 有重叠。社区曾报告与本包同版本 Sable 2.0.6 的机械结构碰撞时卡顿（[#185](https://github.com/OreCruncher/DynamicSurroundingsFabric/issues/185)），作者称修复已随 0.4.7 发布，0.4.9 又限制了密集声源的空间计算。若试装，先用 Low 预设，关闭重复的环境音和脚步模块，并关闭 Enhanced Sound Processing 来隔离女仆语音测试，再以 Sable 碰撞场景比较帧时间。尚未在本包实测。 |
| YuelingsPack 1.1（汉化资源包） | 不装 | 59 MB 中大部分是所属整合包的菜单背景图，对本包有用的只有 Create: Things and Misc 的译文。这部分改为合并 Miracles-Journey-I18N 的译文并自行补译，放进补充汉化包。 |
| Moonlight 3.9.3 | 移除 | 用户决定，接受游戏规则默认值失效。12-12 仅客户端试装时，联机因服务端缺少 Moonlight 网络通道被拒绝，已撤回试装。 |
| Create Compatible Storage 2.14.0 | 随 Moonlight 移除 | 声明里 Moonlight 是可选，但构造时直接调用 Moonlight 注册接口，缺少时服务端启动失败（`NoClassDefFoundError: net/mehvahdjukaar/moonlight/api/platform/RegHelper`）。 |
| MmmMmmMmmMmm（训练假人）和 Target Dummy Dependency Fix | 12-12 双端移除 | 训练假人的兼容桩令 Civillis 误启用地图联动，收到藏宝图数据时客户端闪退。用户决定移除这两项，继续排除 Moonlight。 |
| 暮色森林、领地类模组 | 不装 | 用户决定。 |
| Do a Barrel Roll 3.8.2 | 移除 | 实测鞘翅更难操作。 |
| Slots Machine 1.1.8 | 移除 | 试玩后认为用处不大。 |
| Touhou Little Maid：BetterGap 1.3.3 | 移除 | 实机复现联机按 `G` 打开女仆终端必定掉线。`OpenTerminalPacket` 的 `StreamCodec.unit` 无法编码未实现 `equals` 的新实例，报 `Failed to encode packet 'serverbound/minecraft:custom_payload'`。 |
| Ketket's FurniCraft 4.4 | 12-10 移除 | 用户决定。它的 `tick.mcfunction` 每 tick 执行 `execute as @e[nbt={SelectedItem:...}]`，把全服所有实体序列化一遍做比对。内测服日志里有 11 次 `SERVER_STALL` 和多次落后约 2 秒的 `Can't keep up`，看门狗线程转储停在 `EntitySelectorOptions` 的 nbt 判断和 `Entity.saveWithoutId`。 |
| Blueprint 8.2.1、Buzzier Bees 7.0.1、High Noon 1.1.2 | 12-10 移除 | 用户不想用 Blueprint 及依赖它的模组。包内只有 Buzzier Bees 硬依赖 Blueprint，High Noon 又硬依赖 Buzzier Bees（`[7.0.1,)`），三者一起移除。移除前冷备了世界和 Vouch 数据；已生成的 Buzzier Bees 方块和物品会消失。 |
| The Bumblezone 7.20.2 | 12-09 移除 | 用户决定。前置 Resourceful Lib 仍被 Enderman Overhaul、Golem Overhaul、Heracles 依赖，保留。 |
| UltraTerraForged 1.0.4、Improved Village Placement 1.2.0 | 12-09 移除 | 地形换成 FTA。Lithostitched 仍被 Abridged 和 More Fossils 依赖，保留。 |
| 仅服务端改双端：FTA、Lithostitched、Abridged、Deeper Oceans、Formations 及 Formations Overworld、Moog's 结构库和 5 个结构包、More Fossils、Hopo Better Underwater Ruins、Better Chorus Trees、Village Spawn Point、Loot Integrations 及其 Hopo 附属、Civillis 两个兼容包 | 12-10 改为双端 | 用户要求单人也能体验完整内容。都是世界生成、战利品或数据类模组，联机时以服务端为准。FTA 0.0.36 的 `neoforge.mods.toml` 两端都声明，带建世界界面的客户端 Mixin；公开 issue 里 NeoForge 1.21.1 创建世界崩溃（#19、#39）已修或查明是其他模组，没有客户端专属的未关闭问题。单人建世界和进服未实测。 |
| FTA 0.0.37（双端） | 采用 | 沿用原预设，作者报告预生成加快，地形与 0.0.36 相同。见[地形](#地形)。 |
| FreeTerraForged 1.0.0 | 不装 | 2026-09-18 后没有稳定版，有未关闭的海岸断层 [#383](https://github.com/ETcodehome/FreeTerraForged/issues/383)、海洋替换 [#388](https://github.com/ETcodehome/FreeTerraForged/issues/388)、卡死 [#374](https://github.com/ETcodehome/FreeTerraForged/issues/374)。 |
| Terralith、Tectonic、Aero Islands | 不装 | 与地形模组同改主世界，没有兼容声明。 |
| Save My Shaky Network 1.4.5（双端） | 12-09 装上 | 拦截 Placebo、Aquamirae、Quark 的赞助者名单和更新检查请求，不影响正版验证、皮肤和连服。默认配置。1.4.4 配 Aquamirae 会崩（[#20](https://github.com/gizmo-ds/smsn-mod/issues/20)），1.4.5 已修。 |
| ProjectE / Botania / Storage Drawers 13.11.4 / Pixelmon 9.4.3 | 不装 | 依次因为：专服崩溃；没有 1.21.1 版；压实抽屉吞物品；NPC 战斗崩溃。 |
| RoadWeaver 2.3.2 | 不装 | 有专服崩溃报告，功能与 Country Roads 重复。 |
| Crop Critters 1.5.0 | 12-10 移除 | 用户决定。它让作物种子能种在泥土、草方块等非耕地方块上（`VegetationBlockMixin` 放宽 `mayPlaceOn`，`CropBlockMixin` 让作物在泥土上不掉落），但不在耕地上的作物不会生长，配置里没有开关。它的杂草、作物小生物、灵魂耕地和种子球一起移除，已生成的这些方块和物品会消失。 |
| Moog's Paths 1.2.0 | 移除 | 与 Country Roads 重复，路面和路灯不合原版风格。 |
| Distant Horizons 3.4.1（双端） | 12-09 加入，待首测 | 远景地形。FTA 的地形客户端按种子算不出来，所以服务端也装，由服务端真实生成区块后出远景，结果准确但更吃 CPU。新实例客户端默认不渲染，需要时自己打开。未关闭的风险：Iris 1.8.14-beta.1 配 DH 报 `DhApi$Delayed.configs` NPE 后禁用光影（[Iris #3346](https://github.com/IrisShaders/Iris/issues/3346)）；专服玩家全退出后 DH-IO 线程占约 10 核（[#1362](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1362)，可用 `generation.plan DISABLED` 规避）；专服堆增长（[#1365](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1365)，26.3 Fabric 报告）；飞行器在远处被 LOD 遮挡（[Sable #376](https://github.com/ryanhcode/sable/issues/376)）。已不成立的旧备注：Chunky 专服崩溃（[#1329](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1329)）已关闭；深度排序问题（[#1304](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1304)）由 DH 要求 SSRD 高于 1.8.6 处理，包内为 2.1.1-beta；空转忙等（#1352）3.4.0 已修。DH 生成的区块不带光照数据，BlueMap 可能缺块。以上均为公开报告，尚未实机复现。 |
| Turbo for Distant Horizons 1.6.4 | 12-10 移除 | 内测服启动自检时，它算的主世界高度与 FTA 实际地形 32 个采样点全部不符（`heights agree on 0 of 32`），主世界自动退回 DH 自带生成，Turbo 只接管下界、末地等少数维度，对本包没有实际收益。已移出清单、内测服和收藏。社区另有指其抄袭 DH SeedGen 的留言（[#1](https://github.com/Pocky-l/dhturbo/issues/1)），未附证据。 |
| Distant Horizons SeedGen 0.9.1 | 不装 | 2026-10-12 后未更新，未声明支持 DH 3.4。自述对自定义区块生成器"按设计不兼容"，FTA 属此类；多人要求服务端所有改地形的模组和数据包也装在客户端；12-10 起 FTA 和 Lithostitched 已双端，但地形预设数据包仍只在服务器世界里。ARR 许可。 |
| Touhou Little Maid: Spell 1.9.2 | 技术阻断 | 它的 coremod 改 Create 的 `AbstractContraptionEntity`，让 Sable 的 Mixin 注入失败，已复现。 |
| Separate Sable Render Distance 1.8.8 | 技术阻断 | 与 Immersive Aeronautics 1.1.4 的 `@Overwrite` 冲突，首次追踪实体时崩溃。 |
| Goety 3.2.3、Goety Owned Fix | 技术阻断 | Goety 的 TOML 含未展开的 `${neo_version_range}`，加载器无法解析。 |
| Better Combat Particle、Even Better Enchants | 技术阻断 | 只有 Fabric 版，或必需前置只有 Fabric 版。 |
| Create Deep Seas / `irisflw` | 不装 | 与包内的 Colorwheel 冲突。Colorwheel 1.3.3 和 Colorwheel Patcher 1.0.5 已锁定为仅客户端。 |
| Better Trees 1.9.3 | 不装 | 与地形数据包有 14 个同名 `configured_feature`。 |
| Keep Some Inventory 2.0.1 | 不装 | 加载时强制 `keepInventory=true` 并改写死亡掉落，已移出收藏。Curios 服务端 `keepCurios = "ON"` 保留饰品栏物品，其余掉落由 Quark 留存图腾按条件收纳。 |
| Mandala's GUI - Dark mode 2.1 | 12-09 不装 | 用户决定，已移出收藏。格式号 64 没写兼容范围，游戏标为不兼容；只改原版界面，模组界面仍是浅色。 |
| Pixlli V58 2D Foliage 128x（仅客户端） | 移除 | 实测帧率过低，已移出收藏。附属 Pixlli Emiores V2 未装。 |
| Explorer's Compass 结构汉化 v3.3（仅客户端） | 启用 | 开启 `translateStructureNames`。本机模组和数据包中查到 284 个结构定义，现有语言资源覆盖 164 个，补充汉化补齐其余 120 个。按文件核对，不代表世界实际注册或生成的结构数。 |
| Translations for Sodium v9.3.0（仅客户端） | 替代钠汉化包 8.0 | Sodium 0.8.13 的 89 条英文键覆盖 88 条，旧包覆盖 73 条。旧包已移出清单和收藏。 |
| 机械动力附属汉化包 2.0.1（仅客户端） | 低优先级启用 | 给 Sable 等 6 个模组补 330 条中文。放在其他外置包下方可保留已有译名。 |
| Hopo Better Underwater Ruins 1.2.1b（双端） | 已装 | 新增 4 组水下遗迹，沉船间距从 24/4 改为 35/26，分布扩至海滩和河流。与现有文件无覆盖冲突。FTA 隔离服启停和重启无新增 `ERROR`，能定位水下城市、小遗迹和化石。对照中最近的沉船从 376 格变为 1,903 格。只影响新区块。 |
| Better Chorus Trees 1.1.0.0（双端） | 已装 | 替换 `minecraft:blocks/chorus_flower`，砍茎会掉紫颂花。无同表覆盖，与 Hopo 水下遗迹通过 FTA 隔离服启停测试。 |
| Fresh Animations 1.11.2 + Extensions 1.10.2 | 12-09 不装 | 用户决定，已移出收藏。要加 EMF 3.3.16 和 ETF 7.2.9（仅客户端）。EMF 有两个和本包相关的未关闭问题：玩家站在 Sable 物理结构上进入视距时动作冻结（[#552](https://github.com/Traben-0/Entity_Model_Features/issues/552)，最新 Sable 仍复现，触发条件是 Player Extensions），Create 仓库管理员帽子错位（[#541](https://github.com/Traben-0/Entity_Model_Features/issues/541)）。 |
| 3D Skin Layers 1.12.0（仅客户端） | 12-09 装上 | 替代 Fresh Animations，让玩家皮肤外层立体化，不需要 EMF。3D Skin Layers 有一个和 Sable 相关的未关闭问题：Sable Ragdolls 布娃娃状态下外层显示异常（[#330](https://github.com/tr7zw/3d-Skin-Layers/issues/330)），本包未安装该玩家布娃娃模组。Sable 的多个崩溃报告里出现 3D Skin Layers，但都不是它引起的。 |
| Wavey Capes 1.11.3 | 12-09 移除 | 用户决定，已移出收藏。 |
| Default Options 21.1.8（仅客户端） | 移除 | 用户反馈主菜单崩溃，日志有 NVIDIA Xid 31，时间与首次启用光影和 128x 材质重合，模组是否为主因未单独验证。已移除预置和收藏，Balm 留给 Waystones。 |
| Analog Audio 0.1.6（内嵌 AnalogLib 0.1.1、LampLib 0.1.0） | 双端移除 | 用户决定，已移出收藏。无其他模组依赖这两个库。内测服重启仅记录缺失，旧世界中该模组的方块和物品会消失。 |
| Create: Advanced Frequency Network 2.0.2、Touhou Maid: Steward 2.1.0 | 双端移除 | 用户决定，已移出收藏。内测服重启仅记录缺失，旧世界中 AFN 的方块和物品会消失。 |
| ItemPhysic 1.8.17（双端） | 已装 | 掉落物以平躺的 3D 模型显示。发行说明记录修复 Sable 性能和日志问题。复用 CreativeCore 2.13.58（要求 ≥2.13.48）。服务端用 `vanillaFlowBehavior=true`、`disableCactusDamage=false` 保留水流运物和仙人掌销毁物品，拾取保持原版。 |
| Punchy! Compat Collection 资源包（[合集](https://modrinth.com/collection/GypBAs4y)） | 12-10 装其中 6 个 | 用户决定只装不需要额外模组的：Hyper Punchy、Punchy Swimming Fix、Drigo 3D Lanterns、Just 3D Potions 1.21 Backport、Animated 3D Wind Charge、Fresh End Crystal，SHA-512 与 Modrinth 一致。zMezo's Punchy Tweaks 和 Swimming Fix 都改游泳动作，不装；Charmsy 是饰品挂件，未装。Swimming Fix 和 Fresh End Crystal 都带 `punchy/compat/tuning_template.json`，前者是 1,100 行的整份调参，后者只有末影水晶一项，End Crystal 排在上面，两者合并还是覆盖待实测。合集 80 项，其中资源包 67 个，53 个标了 1.21.1。不用额外模组就能用的：Hyper Punchy 2.8、Punchy Swimming Fix 0.1、zMezo's Punchy Tweaks 1.0、Drigo 3D Lanterns 1.1.0、Just 3D Potions 1.21 Backport 1.0.0、Animated 3D Wind Charge v1.0、Fresh End Crystal 1.0、Charmsy 1.0.0。动作包（Hyper Punchy、Untitled、Silly、Punched!、Punchy refined、KJPunchy、Gardenia、Polaris、Blacksea）都改同一套动作，只选一个做底。要 Modefite 才显示 3D 的：Refined Buckets / Tools / Torches / Totem、Refined Create Buckets、Luminous Lanterns、Fyoncle's 3D Trims、Just 3D Potions 1.2、Seo's 3D Bow & Arrow。不装：要 EMF、CIT Resewn 或 Sinytra Connector 的（LegacyTrident、Just 3D Armors、Totem Pets Fix、Fresh Flowers and Plants）；针对本包没有的模组的（Enderscape、Artifacts、Paragliders、Cobblemon、Spartan、背包等）；改风格的（Whimscape 整套换材质，还覆盖 Fresh Waystones；Karambit 刀皮；萌宠图腾）；已弃用的 Fresh food punchy fix；p1kl's 3D Items 和上面各包大面积重叠，1.21.1 还要 Puzzle。 |
| Modefite 1.0.1+1.21.1（仅客户端） | 12-10 待定 | 把 1.21.4 的物品模型定义移植到 1.21.1，上面一半 3D 包靠它。NeoForge 原生，无前置，GPL-3.0；NeoForge 1.21.1 只有 2026-05-12 这一版，5 个客户端 Mixin，其中一个改手持物品渲染，和 Punchy 改同一处。公开问题里没有 NeoForge 1.21.1 的崩溃；作者提示部分包自带的核心着色器会让资源重载失败。 |
| Don't Punch My TACZ 0.5.3-beta.1 | 不装 | 自动把 Create 土豆加农炮、伸缩手、建造之杖等加进 Punchy 黑名单，beta 版。先实测这几样物品，出问题再在 Punchy（F8）里手动拉黑。 |
| Immersive Interfaces 0.8（[Modrinth](https://modrinth.com/resourcepack/3sV1gvyJ)，仅客户端） | 12-10 不装 | 用户决定，已移出收藏。0.8 是最后一个标 1.21.1 的版本，格式 15–97。重绘原版界面，模组界面不变，和 Mandala's GUI 不装的理由相同。它改写 `rendertype_text` 等核心着色器，并用 `zh_cn.json` 把箱子等容器标题换成私用区字形来画插图。GitHub 有 50 多个未关闭问题，其中 1.21.1 NeoForge 上容器里堆叠数字被物品图标挡住（[#95](https://github.com/Shrimpsnail/Immersive-Interfaces/issues/95)），箱子界面和其他模组冲突时错乱（[#96](https://github.com/Shrimpsnail/Immersive-Interfaces/issues/96)），开光影时文字出现条纹（[#85](https://github.com/Shrimpsnail/Immersive-Interfaces/issues/85)）。与现有包只有 Hyper Punchy 的外语文件和图集文件重叠，图集会合并。都是社区反馈，未实机复现。 |
| Slightly Improved Font 1.1.6（[CurseForge](https://www.curseforge.com/minecraft/texture-packs/slightly-improved-font)，仅客户端） | 12-10 不装 | 用户决定，已移出收藏。latvian.dev 制作。只替换 5 张字体贴图（英文、带重音字母、非拉丁欧洲文字、灾厄村民字母、附魔文字），格式 15–9999。中文字形不变，中英混排时英文会换成新字形。与现有资源包和模组无文件重叠。 |
| Better Lanterns、Ray's 3D Rails / Ladders 等 3D 资源包 | 未装 | Pixlli 已移除，可重新评估这些包。3D Crops 仍使用 1.21.4 格式，Better 3D Beds 仍需要 EMF。 |
| Fancy Block Particles Renewed 21.1.6.0 | 12-09 暂缓 | NeoForge 上有方块变黑（[#54](https://github.com/Hantonik/FancyBlockParticles/issues/54)）和渲染不安全导致崩溃（[#74](https://github.com/Hantonik/FancyBlockParticles/issues/74)）的未关闭报告，Sable 本身也改粒子。 |
| 3D Armor 0.9.4.2 | 不装 | beta 版，要 EMF。 |
| Create: Treadmill 1.17 | 不装 | 专服加载客户端类崩溃，[#11](https://github.com/gly091020/CreateTreadmill/issues/11) 未关闭。 |
| TLM Agent Tweaks 1.0.0-beta.1 | 不装 | 与已装的 maid_self_talk 重复，服务端会连 OpenAI 接口。 |
| Server Browser 1.4.2 | 不装 | 默认从第三方拉服务器列表，私服用不上。 |
| Configured Defaults 21.1.3 | 已列入客户端清单 | 用于新实例的 `options.txt`、`config/DistantHorizons.toml` 和 `diorama/config.json` 预设，升级时是否保留玩家设置见首测清单。 |
| spark 1.10.124（双端） | 12-09 加入 | 帧率和卡顿诊断：客户端 `/sparkc profiler`，服务端 `/spark profiler`。GPL-3.0，NeoForge 1.21.1 最新版。 |
| Create: Let The Adventure Begin 4.1.1（双端） | 12-09 加入 | 纯数据包，33 种 Create 风格结构和 1 个附魔，GPL-3.0。FTA 隔离服验证：加载、6 类结构 `/locate` 可定位、重启正常，新增错误只是远距离 `/locate` 引起的停顿诊断。只有英文和俄文。 |
| Withering Heights | 不装 | 1.21.1 只有 2024-10 的 beta，Forge 专用，已移出收藏。 |
| ImmediatelyFast、EntityCulling、More Culling 等帧率模组 | 暂不装 | Liubai 已做实体、方块实体和粒子剔除，先用 spark 定位瓶颈再决定。 |

### 功能与资源重叠

12-12 静态核对：锁定清单 263 个文件的 SHA-256 各不相同。[Ponderer 1.12.3](https://modrinth.com/mod/voXQB5Hr/version/7ruBoDjP) 要求 [Ponderer Lib ≥ 0.1.4](https://modrinth.com/mod/ponderer-lib/version/Jo5plsee)，已切换到独立项目的 0.1.4。复用 Create 内嵌的 Ponder 和 Flywheel。[Satisfying Buttons 2.0.0](https://modrinth.com/mod/Zf8HMFM5/version/O49ffNlV) 仅装客户端，新增前置 [TxniLib 2.0.0](https://modrinth.com/mod/vBbPDuOs/version/tbo2cy4H) 按双端安装，满足 ≥ 2.0.0。Heracles 官方版与补丁版分端使用。

Quark 能覆盖实际需求且体验更好时，优先移除独立模组。只重叠部分功能时，先核对移除后会失去什么。

- **收割**：使用 Quark 的 `Simple Harvest` 和 `Hoe Harvesting`，普通锄和高级锄半径分别为 2 和 3。不再提供 Harvest Sweep 的条带收割、背包补种和甘蔗收割功能。单人和联机分别用空手和锄头右键成熟小麦，检查收割范围、掉落、补种和耐久是否正常，另测模组作物。
- **物品提示**：新客户端预设由 Quark 显示食物和燃料信息。已有实例退出游戏，在 `config/appleskin-client.toml` 的 `[client]` 下把 `showFoodValuesInTooltip` 和 `showFoodValuesInTooltipAlways` 改为 `false`，在 `config/better-advanced-tooltips-client.toml` 中把 `fuel_tooltip` 改为 `false`。悬停食物和煤炭，开关 F3+H 检查食物、燃料提示各显示一次，手持食物时饥饿条仍有预览，高级提示仍能显示标签和组件。

- **重复打包**：Kaleidoscope Lib 1.4.0 内嵌的 Resourceful Config 3.0.11 与双端独立 JAR 的 SHA-256 完全一致。客户端日志显示只选用了独立版。若精简，先在隔离实例移出独立版，确认两端仍加载 3.0.11、三个 Overhaul 模组依赖满足且能联机。Gliders、KubeJS、Fragmentum 分别内嵌 Player Animator、Better Advanced Tooltips、YACL，与独立文件版本或内容不同，日志也显示选用了独立版。
- **汉化**：排除以 `_` 开头的键后，补充汉化与本机 I18n 有 135 个同名键，71 个译文不同。Waystones 材质包的 144 个中文键在 I18n 中都有，136 个译文不同，按预设 I18n 优先；移除材质包也会失去其模型和贴图。机械动力附属汉化与钠汉化共用 88 个键，预设优先用钠汉化。
- **外置资源包**：按 1.21.1 对照 14 个锁定资源包与本机 I18n，除语言文件外，Punchy Swimming Fix 和 Fresh End Crystal 共用 `assets/minecraft/punchy/compat/tuning_template.json`。Punchy 3.2c 的 `PunchyTuningConfig` 会读取多层配置并合并，游泳包未定义 `minecraft:end_crystal`。同开后待实测空手游泳和手持末影水晶，两种动作都正常才算通过。Vanilla Ultra 与 Create Ultra 重叠的 10 张贴图以 Create Ultra 为准。
- **数据包**：本机和标准服务端的 FTA 预设哈希相同，分别用于单人和专服。其余三个外置包分别生成高塔、熊猫神殿和废弃传送门，需要手动启用。四包之间的 `data/` 文件没有同路径项；与客户端 JAR 根目录数据相比，仅 Hopo Better Ruined Portals 和 Lootr、Quark 共用 `minecraft:guarded_by_piglins` 方块标签，三方均追加条目，不替换整表。
- **死亡**：Quark 留存图腾默认允许其他玩家取物。被其他玩家击杀时不生成图腾；再次死亡会打散旧图腾，物品落地。与 Ghost、PlayerRevive、Curios 的结算顺序待[联测](#首测清单)。
- **附魔**：普通附魔台用 Easy Magic，矩阵附魔台用 Quark。Jade Enchantment Table Info 看附魔台信息，Enchantment Descriptions 解释附魔效果，提示对象不同。
- **远景**：Distant Horizons 3.4.1 处理远景地形，Separate Sable Render Distance 2.1.1-beta 延长 Sable 物理结构的显示距离。两者都带 `assets/distanthorizons/shaders/apply/blaze/frag.fsh`，内容不同。客户端日志确认后者已加载，未确认实际使用哪一份着色器。开启远景后，待检查飞行器跨越原版视距时是否消失或闪烁。
- **结构**：Towers of the Wild、Formations 和 Explorify 都有塔；Hopo、Aquamirae 和 Moog's Ocean Structures 都增加海上探索内容。主题相似不表示建筑相同。BOSA 和 Aquamirae 则确实同名定义了 `pirate_outpost` 和 `pirate_shelter` 两个结构集。若 BOSA 的版本生效，间距分别固定为 18 和 30 个区块，并混入 BOSA 变体。待在隔离世界核对生效的结构集和间距，再调生成密度。
- **配方**：本机模组和外置数据包根目录下的 6,501 份 `data/*/recipe/` JSON 没有重复 ID。按完整 JSON 内容比对，Archeological 的蓝色与紫色水生石岩画配方相同。待用 REI 对照输入和产物。两个酒馆系列模组都能合成蓝色吊灯，但一个用锁链和灵魂灯笼，另一个用黄色吊灯和蓝色染料。
- **手臂动画**：12-12 客户端日志中，抽查的 204 条 `Duplicate client extensions registration` 新旧对象标识相同，都是 `cocktail_decor` 自身的 `DecorArmAnimation`，没有证据表明是两个模组争用。待重连后检查手持蜂蜜瓶等物品的动作。
- **改键界面**：Controlling 和 Raw's Visual Keybinder 都能筛选按键、标出冲突，前者扩展原版列表，后者另有键盘布局和预设。若只用可视化界面，可先单独停用 Controlling，复测搜索、冲突提示和重启后改键是否保留。
- **任务与按键**：`U` 打开星野牧歌任务日志，小键盘回车打开 Heracles 任务，主键盘 `0` 打开 Ponderer 功能页。星野牧歌的表情轮盘和女仆语音聊天共用反引号键，待进世界检查是否会同时触发。

### 已装但有风险

| 项目 | 待排除的风险 |
|---|---|
| Quark Oddities 1.21.1 | 其他整合包在 NeoForge 21.1.230 上报告过[关闭背包界面后丢物品](https://github.com/VazkiiMods/Quark/issues/5658)。另有[留存图腾离开区块后消失](https://github.com/VazkiiMods/Quark/issues/5372)的报告，原作者后来未再复现。两项均未在本包实测，先用普通物品联测。 |
| Quark 4.1-489 及前置 | 发行说明要求与 Zeta 1.1-41 配套。社区报告过 [1.21.1 客户端按键注册时崩溃](https://github.com/VazkiiMods/Zeta/issues/83)，触发组合未定；内嵌的 [Biolith 3.0.14](https://github.com/TerraformersMC/Biolith/issues/73) 有切换单人存档时沿用上个世界群系数据的报告。首测检查客户端启动和连续换图，专服启动成功不能排除这两项。 |
| Starfield Pastoral 0.7.0fix4 | 0.6.3fix2 的主线程在 `MutantBugLairService.ensureRewardChest` 同步取区块，旧测试触发过两次看门狗。新版未确认修复。[#19](https://github.com/ChangQingElysium/Starfield-Pastoral/issues/19) 是 Forge 1.20.1 上首次进入星露谷前的卡顿报告，不能据此认定与本服同因。 |
| Satisfying Buttons 2.0.0 | 旧版有第二次进世界时崩溃的报告，已关闭但未注明修复版本。[#7](https://github.com/txnitxnichopper/SatisfyingButtons/issues/7) |
| Spider Overhaul 0.1.0 | 声明 Minecraft `[1.21]`，能加载，内容待确认。 |
| More Fossils 3.0.1（双端） | 注入世界生成，与 FTA 的兼容待确认。 |
| Village Spawn Point 6.1 | 有历史卡顿报告 [#3876](https://github.com/Serilum/.issue-tracker/issues/3876)。 |
| Bigger Better Statue 1.0.0 | 引用客户端渲染类的 Mixin 放在通用段，专服放雕像时可能报 invalid dist。 |
| Liubai 1.0.3（仅客户端） | 剔除实体、方块实体和粒子渲染，要和 Create、Sodium、Iris 一起看画面。 |
| Punchy! 3.2c + Better Combat Punchy Fix 1.0.1（仅客户端） | 闭源，只在 Discord 收问题，3.2c 的发行说明只写了“常规修复”。待看与 Vintage Animations、Spyglass Improvements 同屏时手部动作是否冲突；Create 的土豆加农炮、伸缩手、建造之杖手持时是否错位；Better Combat 武器的攻击动作由谁接管。不要装 Hold My Items，Punchy 会报冲突。 |

## 已知问题与补丁

- **PackMenu 主菜单缺图**。新旧配装的隔离客户端均报告 PackMenu 资源包加载失败。新版实测主菜单背景和左侧徽标显示紫黑方块，日志提示资源包缺少元数据，找不到 `background.png` 和 `logo.png`。仅在隔离实例开启 `Draw Panorama` 后背景恢复，徽标仍缺图，未改整合包默认配置。

- **Quark 背包**。只开 `oddities` 和 `Backpack` 不够，双端还要安装 [Quark Oddities 1.21.1](https://modrinth.com/mod/qeEEslrN/version/GKlsdzEg)。隔离服加装并重启后，配方管理器中有 `backpack`、无 `backpack_no_hide`。工作台左右两列各放 3 张皮革，中列从上到下放劫掠兽皮、木箱、铁锭。背包占胸甲栏，增加 27 格，清空后才能卸下。
- **矩阵附魔台**。隔离服实测 Easy Magic 21.1.4 会接管普通附魔台，也会替换直接放置的矩阵台。现用[无序配方](overrides/server/kubejs/data/wanzi/recipe/matrix_enchanter.json)将普通附魔台加 1 颗青金石做成矩阵台，并用[排除标签](overrides/server/kubejs/data/easymagic/tags/block/unaltered_enchanting_tables.json)保留矩阵台。复测配方产出 1 个 `quark:matrix_enchanter`，放置目标仍是 Quark 方块；普通台仍由 Easy Magic 接管。
- **配方书按钮遮住 REI 物品说明（背包已验证）**。REI 16.0.799 在容器前景阶段绘制提示，随后原版配方书绘制分类标签和绿色筛选按钮的底图时关闭深度测试，盖住了部分文字。新构建的 `.mrpack` 已包含[客户端脚本](overrides/client/kubejs/client_scripts/rei_recipe_book.js)，只在背包或工作台展开配方书时，把右侧物品提示延后到界面画完再显示。本机日志确认脚本已加载，玩家复测背包中的「压缩盒」时说明完整可见。`node tests/test_rei_recipe_book.js` 模拟验证了开关配方书、切换界面和提示只绘制一次。旧客户端可先点绿色书本收起配方书。若补丁导致提示消失，退出游戏后移出 `kubejs/client_scripts/rei_recipe_book.js` 再启动。
- **打开藏宝图后客户端闪退**。12-12 两份崩溃报告均显示，客户端处理 `ClientboundMapItemDataPacket` 时，Civillis 2.0.1 的 `CivilMapMoonlightClientMixin` 加载 `CustomMapData$Type` 失败。Target Dummy Dependency Fix 1.5 的兼容桩注册了 `moonlight` 模组 ID，导致 Civillis 启用了需要真实 Moonlight 地图 API 的联动。服务端和锁定清单已移除训练假人与兼容补丁。已有客户端退出游戏后，把 `dummmmmmy-1.21-2.1.2-neoforge.jar` 和 `target_dummy_dependency_fix-1.21.1-neoforge-1.5.jar` 移出 `mods/`。联测需确认已有玩家可重连、普通地图和藏宝图可以显示，两名玩家同时在线时保持连接。
- **容器整理按钮重叠**。Tidy Pockets 1.3.0 的整理按钮与 Quark 4.1-489 重叠，已从客户端清单移除，容器整理统一使用 Quark。已有实例退出游戏后，从 `mods/` 移出 `tidypockets-1.3.0-1.21.1-neoforge.jar`。如果曾关闭 Quark 的容器整理，在 `config/quark-common.toml` 的 `[management.inventory_sorting]` 中将 `"Enable Chests"` 改回 `true`。
- **多种树苗手种后掉落（玩家反馈，根因待确认）**。旧世界的现场截图确认金合欢树苗种在原版草方块上。12-12 核对了内测服全部 201 个锁定 JAR 的 SHA-256，另有已记录的 BlueMap。相同服务端模组配装的隔离平坦世界里，命令放置的金合欢、橡树和白桦树苗均经受住相邻方块更新。用模拟玩家调用物品放置时，三种树苗都消耗了一个物品并成功放在草方块上，约两秒后仍在原地。这个测试覆盖服务端的物品放置，普通玩家的完整右键流程和当前世界的复现位置待验证。首测时用主手在复现点和附近新铺的原版草方块各种一次，记录维度、坐标、物品消耗和掉落情况。
- **Heracles 2.0.3**（Odyssey Quests）官方客户端在同步任务时因 `Heracles.getRegistryAccess` 空指针断开。上游修复尚未发布。客户端用补丁版，只把 `HeraclesNeoForgeClient.class` 换为上游修复，专服仍用官方版。新版发布后换回官方版。[#292](https://github.com/terrarium-earth/Heracles/issues/292) · [上游提交 0f71ee8](https://github.com/terrarium-earth/Heracles/commit/0f71ee807a8e6fd1189a90085b0ff13995dc99bb)
- **Modded Swords x Punchy! 1.5.2**：包内 `vtaw_Longswords.json` 的大写字母不符合资源路径要求。客户端日志已确认这条兼容定义被跳过。保留锁定的原版 ZIP，其他剑的握持动作按首测清单确认。
- **BluemapCreateEntityAddon 1.3.0-5.7** 把整段弯轨或坡轨画在起点高清瓦片，起点离开加载范围后整段消失，调高 `hires-slider-default` 无效。内测服用 `createentityaddon-1.3.0-5.7-tileclip2.jar` 按瓦片分画。本地 225 块瓦片渲染耗时 25.8 秒（原版 25.7 秒），近景和斜视角均能看到完整双线。换 JAR 后重启专服，再用 `bluemap force-update <地图 ID>` 重画瓦片。修复已提交上游 [PR #16](https://github.com/BeneHenke/BluemapCreateEntityAddon/pull/16)（基于 1.4.0 分支重写，待合并），上游发布后换回官方版。[#15](https://github.com/BeneHenke/BluemapCreateEntityAddon/issues/15)
- **Create Stuff 'N Additions 2.1.5a** 默认禁用踏云附魔效果。服务端预置 `config/create-stuff-additions.toml` 已设 `enableAboveCloudEnchant=true`，修改后要重启，服务器会同步配置。
- **Relics 0.12.13 和 Create Stuff 'N Additions 2.1.5a** 在隔离专服启动时各报一次 `invalid dist DEDICATED_SERVER`。Relics 尝试加载客户端 `Screen`，Create Stuff 'N Additions 尝试加载 `AbstractClientPlayer`。两处模组注入（Mixin）被跳过，专服仍到达 `Done`。
- **隔离专服的数据加载**：Create Factory 0.7b 的三条焦糖配方引用未安装的可选联动模组 Create Confectionery，读取失败后被跳过。启动日志还记录了其他配方、标签、战利品表和数据包路径的加载错误，受影响内容待逐项联测。启动时主线程在第一个游戏刻之前会停约 10 秒，`SERVER_STALL` 由 StardewCraft 的诊断打印，堆栈落在 Promaid 1.4.0 扫描外部蓝图（`BlueprintFileIo.scanExternalBlueprints`），与 Starfield Pastoral 无关；新世界三次启动各出现一次，有无 BlueMap 都一样。移除 BlueMap 后，状态查询和存档正常完成。
- **Country Roads 1.0.0-beta.10 断路**：专服开启 `deferAll` 后，地形可能先于道路生成。模组只会[定期重查仍在延后列表里的区块](https://github.com/ProfetGit/country-roads/blob/b90b3c767315b1109c6ba9803825902991b9a9a2/src/main/java/io/github/profetgit/countryroads/retro/Retrofit.java#L110-L124)。如果区块已经加载，既没有处理记录也不在列表里，路面就可能一直缺一整段。
  - **整合包**：专服和单人世界共用[自动补绘脚本](overrides/server/kubejs/server_scripts/country_roads.js)。每 5 刻检查一行，轮流检查主世界出生点和玩家周围各 9×9 个区块，只把已加载且漏掉的区块交回模组。玩家无需执行命令或重进。保留 `roadsInOldChunks` 开关和模组对建筑、居住时间的检查，不强制加载区块。已有处理记录（含空记录）的地方不重画，也不延长原版村道。地形规划尚未完成时仍需等待。
  - **隔离专服验证**：同种子新世界模拟丢失待办记录后，脚本自动重新提交区块。停服读档核对，X=−482 和 −481 两列从 Z=975 到 992 连续，缺口内 16 行都有路面。两处高差为 1 格，上坡需要跳跃。
  - **旧图限制**：在隔离服加载修复前的区域文件，分别用内测服后续保存的地形缓存和同种子新世界的缓存复测。两次都补出了桥面，但北端与原路相差约 5 格，南端至少相差 1.5 格。原因未确认。脚本不修改模组规划的高度，也不拆改已生成的桥头。旧图升级前请备份，在副本里核对桥面两端，不能只看道路标记。
  - **内测服这张图**：X≈−481 的石桥有两处各 16 格的缺口。Z=1008 至 1023 后来自行补齐，Z=976 至 991 仍缺路面和标记。已单独补齐后者和道路标记，用半砖缓坡接通山路和原版村道尽头，增设护栏和照明。主路与村道支路的存档检查均通过，最大相邻高差 0.5625 格。
  - **全图核查范围**：12-12 部署前扫描主世界 76,119 条区块记录。63,293 个完整区块中，52 个有道路标记，548 个处理过但无道路，62,657 个仍在延后队列，36 个既无记录也不在队列。检查了已标记的 1,940 列路面及区块边界。未把延后区块当作断路，也未强制加载全图。日志中另有一对村庄规划失败，不能据此认定两村间曾经有路。
  - **错位与接驳**：隔离副本中，出生点周围漏掉的 30 个区块处理完后，Z=848 的规划路面比旧路头偏西 14 格。内测服按原路头接通北坡、西坡及东南铁路桥旁三段，在 5 个区块补齐 196 列路面，另给会生成错位路段的区块保留空处理记录。副本比对确认只改动天然方块、植被和空气，未改动轨道或方块实体。新路与两端相邻高差最大 0.5 格，头顶两格净空，重启后 6 个区块回读一致。补绘脚本只重新提交漏掉的区块，不会纠正偏移或重新处理空记录。
  - **待复查**：重启后原石桥及两端的地表和道路标记没有变化。原先漏掉的 36 个区块中，5 个已随接驳修复，出生点外围另有 25 个尚未读到处理记录，远处 6 个待加载后核对。这些区块不一定有路。等玩家走近、规划结束并保存后，再查道路标记和实际接头。
- **Country Roads 停服**：隔离服在建档后不久执行 `stop`，尚未完成的道路补绘任务报 `CancellationException: world closed`。首轮日志确认 13 个维度保存成功，并生成了非空的 `level.dat`。
- **BlueMap 5.7、Country Roads 1.0.0-beta.10 与 FTA 0.0.36**：隔离服重启时打印 `Done` 后，BlueMap 的 `onServerStarted` 在主线程同步保存区块。线程转储显示区块生成线程在 `RoadNetwork.plansNear` 等待道路计划，扫描线程仍在计算地形。约 60 秒后看门狗终止进程，退出码为 1。5.4 至 5.6 同样会在这个回调同步存档。世界副本仅移除 BlueMap 后，通过状态查询和保存退出。需要网页地图的部署应先在存档副本验证重启、状态查询和保存退出。已有标准实例升级前，将 `bluemap-5.7-neoforge.jar` 移出 `mods/`。12-11 新世界带 BlueMap 启动了一次，BlueMap 在 `Done` 后 16 秒加载完成，没有再触发看门狗；只观察了一次，原因未查。
  - Country Roads 的源码解释了为什么已有 `deferAll=true` 仍会卡住。已保存到洞穴雕刻阶段的区块会绕过道路延后登记，继续生成地物时仍可能同步等待道路规划。两秒放行只覆盖 `ServerChunkCache` 的取区块调用，BlueMap 触发的 `ChunkMap.saveAllChunks` 直接等待区块，绕过了这项保护。[延后登记源码](https://github.com/ProfetGit/country-roads/blob/b90b3c767315b1109c6ba9803825902991b9a9a2/src/main/java/io/github/profetgit/countryroads/mixin/ChunkGateMixin.java#L38-L44) · [等待保护源码](https://github.com/ProfetGit/country-roads/blob/b90b3c767315b1109c6ba9803825902991b9a9a2/src/main/java/io/github/profetgit/countryroads/mixin/ChunkWaitMixin.java#L31-L65)
- **Touhou Little Maid Promaid 1.4.0** 默认开启内置日语语音（`jarPackEnabled`），在系统消息、排班和亲昵台词时播放，优先级高于车万女仆语音包，播放时还会静音原生语音包，玩家切换的语音包听起来像没生效。联机时由服务端决定是否播放，单人用实例自己的配置，所以两端都预置了 `config/promaid-common.toml`，其中 `jarPackEnabled=false`：专服在 `overrides/server/config/`，客户端在构建 `.mrpack` 时复用服务端这份并放进 `configureddefaults/config/`（实例没有这个文件时才写入，仓库不另存）。关闭后，没装语音包的玩家听车万女仆自带的默认语音。改专服配置后要重启。
- **声音物理**：暂不装 Sound Physics Remastered 1.5.5，用户反馈仍有问题，具体触发条件待确认。Sound Physics Perfected 1.17.5 已移除，反编译确认它会包装位置音效，导致车万女仆在 `PlaySoundSourceEvent` 中无法通过原声音对象的 `ICustomSoundBuffer` 播放自定义语音。旧实例更新后可在 `mods/` 检查两款模组的 JAR 是否已移除。
- **Vouch 0.4.1** 的注册或登录命令可能把明文密码留在客户端聊天历史。联测只用一次性密码，正式上线前再评估。
- **Vouch 0.4.1 的 Tab 列表**已实机复现新玩家登录后仍不显示。`PreAuthManager.showInTabList` 只发 `ADD_PLAYER`，缺少 `UPDATE_LISTED`。专服已设 `ui.effects.hide_from_tab_list=false`，登录前仍由 `hide_from_others` 隐身。
- **IMBlocker 5.6.3**：5.6.2 在 NeoForge 1.21.1 上启动崩溃，5.6.3 已修（[#164](https://github.com/reserveword/IMBlocker/issues/164)）。Linux 下切换输入法的效果待确认。
- **Linux 客户端输入法**：启动脚本设置 `GTK_IM_MODULE=xim` 和 `XMODIFIERS=@im=ibus` 才能用 IBus 拼音。启动器升级后要复测。
- **客户端早期窗口卡住**：把 `earlyWindowControl` 设为 `false`，`.mrpack` 已预置。
- **Spyglass Improvements 1.5.7**：替换了 Just Zoom。只能用手持望远镜或按 `Z` 调用背包、腰带栏里的望远镜，支持滚轮调倍率。1.21.1 版停在 2024-08-16。有用户报告打开设置界面崩溃（[#57](https://github.com/juancarloscp52/spyglass-improvements/issues/57)、[#74](https://github.com/juancarloscp52/spyglass-improvements/issues/74)），崩了就直接改 `config/` 里的文件；连续观察一分钟后望远镜可能卡到副手（[#87](https://github.com/juancarloscp52/spyglass-improvements/issues/87)）。

### 模组更新核查

**上线核对**：正式客户端索引中的 261 个文件均通过 SHA-512 校验，服务端发布包内的清单与仓库一致。内测服核对通过 198 个标准 JAR，另保留 BlueMap。原世界加载成功，启动和服务端脚本均无加载错误。与升级前相比，启动日志少了 4 条标签错误，未新增 ERROR 或 FATAL。蓝图扫描时第一个游戏刻仍停顿约 10 秒，随后两条线路均返回协议 767，网页地图恢复访问。

12-12 按 Minecraft 1.21.1 和 NeoForge 核对 Modrinth、CurseForge（文件目录用 CFWidget 交叉核对）和 Heracles 补丁。31 项有新版，采用 22 个正式版和 7 个测试版，版本、下载地址和摘要见[锁定清单](pack.lock.json)。升级前备份世界、登录数据和原配装，整套替换锁定的 JAR，不要让新旧版共存。回退时一并恢复升级前的存档和配置。

- **客户端**：[Iceberg 1.3.3](https://modrinth.com/mod/5faXoLqX/version/fp4uVyPx) 修复部分堆叠数量超过 99 时的崩溃。同步更新 Punchy、3D Skin Layers、Satisfying Buttons 和 [Snappy Blocks 0.0.90](https://github.com/ProfetGit/snappy-blocks/blob/main/CHANGELOG.md)。
- **物品与交互**：[Quark 4.1-490](https://modrinth.com/mod/qnQsVE2z/version/EAcIW3dC) 修复[多附魔书丢出再捡起时提示失效](https://github.com/VazkiiMods/Quark/issues/5716)，沿用 Zeta、Quark Ponders 和 Lootr。内嵌 Biolith 3.0.14 仍有[连续换图后保留旧群系数据的报告](https://github.com/TerraformersMC/Biolith/issues/73)。[Critters and Companions 2.7.1](https://modrinth.com/mod/Yd4wb5wZ/version/zEJAY7PW) 允许未命名的水獭自然消失。同步更新 Glowing Torchflower、[Traveler's Lantern](https://github.com/ProfetGit/travelers-lantern/blob/main/CHANGELOG.md)、Jade、Waystones Sable 和 Create: Bitterballen。
- **世界生成**：[FTA 0.0.37](https://github.com/Vladeezyy/reterraforged/releases/tag/v0.0.37-1.21.1) 的作者报告 Chunky 预生成快 2%～5%，本包未测提速。Moog's 结构库和 6 个内容包一起更新。[下界结构 3.2.1](https://modrinth.com/mod/nGUXvjTa/version/heY9ASA2) 的 `config/moogs_structures.json` 中，`replace_nether_fortress` 新建配置实测为 `true`，旧实例和内测服保留 `false`，新生成区块仍用原版下界要塞。
- **农场与酒馆**：[星野牧歌 0.7.0fix4](https://modrinth.com/mod/starfield-pastoral/version/NEKjyv3o) 修复配偶前往无门农舍导致的服务端崩溃。0.7 系列调整背包和共享农场，旧存档的物品和归属待核对。Kaleidoscope Adventure、Lib 和 Mellow 的完整发行说明未能核实。JAR 显示 Mellow 原名 Tavern Decor，保留 `cocktail_decor` 标识，但移除了旧网络通道，客户端和服务端要一起升级。现有 Tavern 1.2.0 满足 `[1.2.0,1.3)`，Lib 1.4.0 满足两项附属共同要求的 ≥ 1.3.0。另更新 Collective、CreativeCore、Rhino、Ponderer 和 Ponderer Lib。

**测试版风险**：Waystones Sable 2.0.0-SNAPSHOT 更换了船上传送点的存档格式，未找到直接读取旧快照的代码。内测世界未发现旧快照文件，有船上传送点的其他存档可能需要重新绑定。Rhino 2101.2.8 改动了脚本引擎，启动和服务端脚本加载通过，仍要实测道路补绘。Jade 15.11.0 修复了 Create 蓝图提示报错。Create: Bitterballen 1.0.4-terra7 是活动用 alpha，进度根节点已改名。其余三个 beta 是 Mellow、Snappy Blocks 和 Traveler's Lantern。

**暂缓两项**：[Sodium 0.8.15](https://modrinth.com/mod/AANobbMI/version/npJ9iftz) 要求 Iceberg ≥ 1.3.3、Veil ≥ 4.5.3。Iceberg 已满足要求，但 [Sable 2.0.6 内嵌的 Veil 4.3.2](https://github.com/ryanhcode/sable/issues/1709) 仍会阻止启动。[Sodium Extra 0.9.7](https://modrinth.com/mod/PtjYWJkn/version/EFEzBx1v) 只接受 Sodium 0.8.15，因此保留 Sodium 0.8.13 和 Extra 0.9.5。

**隔离验证**：客户端 243 个 JAR 和 18 个外置包、服务端 198 个 JAR 均通过校验。客户端能进入中文主菜单。旧配装生成的测试世界升级后三次启动均可查询游戏列表、保存各维度并正常停服。相同预设和道路脚本下，服务端 ERROR 从 41 条降至 37 条，少了 4 条酒馆相关标签错误，未新增 ERROR 或 FATAL。原有的配方、战利品表和提示数据错误仍在，首次游戏刻前仍有约 10 秒的蓝图扫描停顿。隔离服不含 BlueMap，未使用内测服实际存档，未验证玩家联机。

## 首测清单

下列事项待玩家验证。专服启停按[服务器维护](#服务器维护)验收，已有的隔离服结果见[安装](#安装)和[选装取舍](#选装取舍)。

1. **卡顿。** 沿曾触发卡顿的路线探索新世界，分别记录首次生成和再次经过时有无 `Can't keep up` 或看门狗报告。
2. **铁路**：新实例首次启动后核对上表配置。用新旧预设在同一台机器上分别新建同种子的单人 FTA 世界，比较首次规划耗时和期间的卡顿次数，确认规划更快、卡顿不增加。检查出生点附近的车站和轨道完整，斜向石桥不缺件，初始列车能开到相邻车站。
3. **两人联测**：在 Sable 移动结构上按权限使用 Waystones，保存后重连，确认传送目标仍正确。核对星野牧歌背包、共享农场归属、酒馆旧家具和 Bitterballen 配方，无丢失或重复；探索奖励箱附近时不触发看门狗。
4. **地图和配方**：Diorama 能新建并显示路点；REI 能找到原版箱子配方，材料齐全时能填入工作台。在工作台展开配方书，悬停右侧 REI 的「压缩盒」，让提示框横跨分类标签和绿色筛选按钮，确认文字完整且只显示一次。收起配方书后再检查 REI 和背包格内的提示，移开鼠标后应消失。
5. **客户端外观**：逐个启用资源包和 Complementary Unbound 光影，光影设置的菜单、选项和悬停说明都显示中文；Spyglass Improvements 的缩放、遮罩、`Z` 键和设置界面；SelectiveBounds 的边界显示；Punchy 与 Better Combat、Vintage Animations、望远镜同用时动作不重复、不错位。3D Skin Layers 开着光影时不闪烁、不穿模；ItemPhysic 的掉落物在 Sable 飞行器甲板上、水流里和 Create 传送带旁表现正常，水流仍能把物品冲进收集口。
6. **改键界面**：Controlling 和 Raw's Visual Keybinder 都能打开、搜索和改键。
7. **数据包**：在单人 FTA 世界导入 Towers Regular、Hopo Better Ruined Portals、Panda Temple，确认重开后仍启用，并能用 `/locate` 定位三类结构。隔离服另补测废弃传送门定位。
8. **死亡流程**：两人用少量可丢弃的物品测试 Ghost 1.4.0、PlayerRevive 2.1.3、Curios 和 Quark 留存图腾。倒地获救不生成图腾；非 PvP 最终死亡只结算一次，核对饰品、背包和内容物无重复或丢失。再测他人领取、连续死亡及 PvP 例外。
9. **村庄选址和道路**：检查出生点附近村庄的陡坡和农田水流。关闭自动跳跃，从山路（−486，960）走到桥对岸（−481，1052），再从村道（−476，967）走到桥上（−481，987）。两条路线都应能双向步行，不用跳跃或垫方块。重进后检查路面、护栏和照明。
   - 沿北坡（−554，847）到（−557，864）、西坡（−560，872）到（−577，905）、东南铁路桥旁（−360，1151）到（−352，1166）双向步行。关闭自动跳跃应能走过接头，重进后不出现平行断头路，桥旁轨道应保持原样。
   - 在新单人世界和专服分别到出生点以外的村庄附近探索。遇到按区块边界截断的路，在附近等规划结束，不重登、不运行命令。核对缺口是否接通、存档重进是否保留、已改建的路段是否原样保留。若仍断路，记录坐标和 `countryroads:road_columns` 是缺失、为空还是已有道路记录。
10. **兼容性**：连续进出两个单人世界再重连专服，检查群系和新旧区块交界、提灯切换、按钮音效、超大堆叠提示、多附魔书丢出再捡起后的提示、Jade 和 Ponderer 界面均正常。检查[功能与资源重叠](#功能与资源重叠)中的待测组合和[已装但有风险](#已装但有风险)表里各项。
11. **女仆和其他新装模组**：进服后让女仆跟随玩家登上和离开 Sable 飞行器，确认移动正常、无闪退；用凿子做放大雕像，专服不报 invalid dist；Liubai 在 Create 机器和烟花附近画面不缺块；Stronger Farmland 的耕地被踩不退化；MoreMaidTask、Maid Function Extension 可用（后者要在 TLM 配置里开启函数调用）。
12. **单人完整度**：新实例创建单人世界，拖入 4 个数据包（含 FTA 预设），确认能进入世界、保留岛屿和 576 格高度、Moog's 结构和水下遗迹能 `/locate`、退出重进不报错；同一客户端再进内测服无注册表不一致提示。
    - **平地对照**：新旧预设分别用同一种子开图，在相同坐标选取至少 20 块 32×32 的平原或草原，排除树木和建筑。比较每块地最高与最低地面的落差，检查深沟和洞口。落差中位数下降、深沟和洞口总数不增加，且河岸和山脚无明显断层才通过。
13. **默认资源包**：用新构建的 `.mrpack` 新建一个实例，首次进主菜单时「选项 → 资源包」里已按预设顺序启用全部资源包，语言为简体中文，最大帧率为无限制，视场角为 100、界面尺寸为 5，多人游戏列表里有国内和海外两条丸子星线路，Explorer's Compass 结构汉化和 Punchy Swimming Fix 标为不兼容但仍启用；Punchy 资源包同开时游泳、末影水晶、灯笼、药水、风弹动作都正常；改几项视频设置和按键后用启动器更新同一实例，确认 `options.txt` 没有被预设覆盖。
14. **Distant Horizons**：①用当前客户端清单（含 Colorwheel）开 Complementary Unbound 进世界，开关光影 3 次并切换维度，不出现 `DhApi$Delayed.configs` 报错，远景连续无大洞；②在 FTA 世界选 20 个点比较远景高度和走到该处的实际高度，90% 的点误差不超过 4 格；③专服两人进出后观察 30 分钟，DH 线程在全员退出 5 分钟后低于 1 核，否则改 `generation.plan DISABLED`，游玩 2 小时内存不持续上涨；④飞行器在 256 格外不被远景吞没，Chunky 预生成和 DH 生成先后运行都不崩，BlueMap 不缺块，用公开线路首次进服时远景能在合理时间内加载。
15. **女仆自定义语音**：更新客户端并进服后，为女仆选 `felyne_cat`，互动确认播放猫叫。2026-12-10 用户在 `034a0f3` 客户端确认已生效。
16. **补充汉化**：新实例选简体中文，不进服先看钠的「使用球形迷雾」和 Punchy 的「第三人称」。检查 PackMenu 支持者页、Heracles「任务入门」和 Quark 自动化设置的「饲料槽」。单人游戏里查看 Hexalia 创造栏、配方标签、探险家指南针的「草药师小屋」和「国王城堡」，确认没有英文回退、裸键或格式错误。停推后将内测服的服务器资源包设置为「询问」，首次进服和重连均不应提示下载或加载旧汉化包。复查上述中文，记录同名键 `block.create_things_and_misc.card_reader_on` 在单人和联机时是否显示一致。
17. **默认按键与容器整理**。用新构建的 `.mrpack` 新建实例，首次启动后确认左 Ctrl 疾跑、`N` 打开路点列表、小键盘 `+` 新建路点、`B` 切换提灯，切换光影未绑定。确认 `U` 和小键盘回车能分别打开两个任务界面。在单人世界和联机服分别打开单箱和双箱，确认整理按钮悬停时只显示 Quark 的「整理容器」，点击后箱内物品正常排序。鼠标中键能整理容器和玩家物品栏，在世界里仍能选取方块。已有实例升级后应保留玩家保存过的键位。
18. **Create Ultra**。新导入实例首次启动后确认 Create Ultra 已启用且光影使用 LabPBR。进入世界观察铜外壳、工业铁窗、传动轴与运行中的 Sable 飞行器，对比关闭资源包前后的反光和帧时间，确认无缺失贴图和异常闪烁。
    - **Vanilla Ultra**：确认资源包列表中 Create Ultra 位于 Vanilla Ultra 上方。保持 LabPBR 开启、POM 关闭，在同一时段、同一路线预热后对比开关 Vanilla Ultra 的帧时间和显存。木板、石材、铜块和红石火把的反光与纹理应对齐，无闪烁或明显卡顿增加。
19. **Quark Oddities**。隔离服七个模块均已启用，内测服和隔离服均加载 7,419 条配方。单人和联机分别在 REI 查背包并合成，穿戴后多 27 格。放入普通物品，反复开关背包和饰品界面，重连后物品应仍在，清空后可卸下。分别放置普通台和矩阵台，确认能用两套界面完成附魔、材料只扣一次，放在矩阵台里的物品[读档后仍在](https://github.com/VazkiiMods/Quark/issues/5520)。用板条箱、铜管道和磁铁测试存取、输送和移动，检查物品数量不变；放置并交互小土豆，确认重连后仍在。按第 8 项测试留存图腾，补测离开区块再返回，确认物品仍能取回。
