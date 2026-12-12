# NeoForge 1.21.1 休闲生活服

Minecraft **1.21.1** · NeoForge **21.1.268** · Java **21**。原版风格的多人休闲生活整合包。

## 当前状态

**进服前请先[下载客户端](https://mc.p3l.me/downloads/latest.mrpack)，用 Axolotl Launcher 或 Prism Launcher 导入 `.mrpack`。** 新版新增双端兼容补丁，恢复三种帆和两种桶酿的配方。原地升级请按[旧客户端升级说明](#升级旧客户端)补齐文件并合并配置。

- **进服**：在多人游戏中选「丸子星（国内线路）」`mc.p3l.me` 或「丸子星（海外线路）」`mc-global.p3l.me`。需要正版验证和本服独立密码。Vouch 0.4.1 可能把密码留在聊天历史里，内测请用一次性密码。
- **已确认**（2026-12-12）：内测服已冷备并升级，沿用当天新开的世界和原登录数据。两条线路的游戏列表和网页地图均可访问。本次[更新 29 项模组](#模组更新核查)，Sodium 和 Sodium Extra 暂不升。
- **手册汉化**：客户端已内置[《海灵物语》和《翠绿魔典》](#汉化)的中文指南。书页排版和游戏内跳转待实测。
- **REI 查铁板**：官网客户端和内测服已加入 RCIF 1.1.0。单人实测对铁板按 `R` 能看到「冲压」页，原料是铁锭。实际加工待复测。
- **REI 联机标签**：[客户端补丁](#客户端显示和输入)修复 `No tag data`。隔离专服首次进服和重连后均能看到不死图腾的标签树。图腾本身没有合成配方，右键点 REI 列表里的图腾可查用途。
- **兼容修复已上线**：官网客户端和内测服已同步到 `20261212-33c2fb6`。内测服启动时不再报[海兔移动冲突、配方和战利品表解析错误](#启动日志)。隔离客户端已验证[主菜单和模型加载](#客户端显示和输入)。实际移动、合成、酿造和掉落待联测。
- **待联测**：本机 Axolotl 实例已通过文件校验。请优先[实测](#首测清单)进服、重连、藏宝图、旧物品和农场归属。

## 安装

启动器会下载模组和 Heracles、REI 的客户端补丁。若下载中断，先检查启动器是否限制 CurseForge 下载。客户端和服务端附件均见 [Releases](https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/tag/latest)。

### 单人开图

在「创建世界 → 更多 → 数据包」启用实例 `datapacks/` 下的 4 个 ZIP，世界类型保持默认。[FTA 地形预设](#地形)只在首次建档前设置，**旧世界请保留原预设**。另三个包生成高塔、废弃传送门和熊猫神殿，在旧世界只影响新区块。单人若遇断轨，见 [Infinite Railways](#infinite-railways)。

### 升级旧客户端

退出游戏，备份存档和配置。原地升级时按[锁定清单](pack.lock.json)替换模组，不要混用新旧 JAR。新建实例可跳过下面的清理步骤。

**兼容版升级**：从新版客户端合并 `overrides/`，把 [wanzi-compat-1.0.0.jar](https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/download/latest/wanzi-compat-1.0.0.jar) 放入 `mods/`。保留个人 `options.txt` 和存档。已有配置还需手动处理：

- 在资源包已选列表最底部启用 `Wanzi-I18n-Fallback-1.21.1.zip`，将 I18n 自动生成的包放在它上面。核对 `config/i18nupdatemod.json` 的检查间隔和排除项，已有自定义设置可保留。
- 若 `configureddefaults/packmenu/resources/` 和 `packmenu/resources/` 只有旧版 `supporters.txt`，退出游戏后备份并移出这两个目录，再启动让 PackMenu 解包。自定义菜单先单独备份，保留自己的贴图和按钮。默认 `config/packmenu.cfg` 开启 `Draw Panorama`、关闭 `Enable Logo`。
- 单人和专服均按[远景说明](#启动日志)合并 `config/DistantHorizons.toml` 的两个生成选项，保留原来的线程数和画面设置。

**REI 16.0.799 的版本号和安装文件名没有变化。** 如果已有机械动力加工页，只需用[标签补丁](https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/download/latest/RoughlyEnoughItems-16.0.799-neoforge-tagfix1.jar)替换客户端 `mods/RoughlyEnoughItems-16.0.799-neoforge.jar`，保留这个安装文件名，不要同时放两份。服务端继续用官方版。

<details>
<summary>检查旧文件、资源包和自定义设置</summary>

从 `mods/` 移出仍存在的旧文件，再[校验实例](#校验已有实例)：

| 变更 | 移出的文件 |
|---|---|
| 修复藏宝图闪退 | `dummmmmmy-1.21-2.1.2-neoforge.jar`、`target_dummy_dependency_fix-1.21.1-neoforge-1.5.jar` |
| 移除女仆布娃娃效果 | `sablemaidragdoll-2.3.3-beta-hotfix.jar`、`sableragdolllib-1.6-beta.jar` |
| 收割和容器整理改用 Quark | `harvestsweep-1.0.3-1.21.1-neoforge.jar`、`tidypockets-1.3.0-1.21.1-neoforge.jar` |
| 避免女仆语音异常 | Sound Physics Perfected 和 Sound Physics Remastered 的 JAR |

- 停用手动添加的 `*-zh_cn-*.zip`。移除 Stay True，启用 Vanilla Ultra 和 Create Ultra，后者放在上方。在「视频设置 → 光影包 → 光影包设置」把「资源包支持」设为 LabPBR，关闭视差遮蔽映射（POM）。
- 按[物品提示说明](#功能与资源重叠)关闭重复的食物和燃料提示。若曾关闭 Quark 整理，在 `config/quark-common.toml` 的 `[management.inventory_sorting]` 下恢复 `"Enable Chests"=true`。
- Configured Defaults 只写入缺失文件或补齐 `options.txt` 缺项。要改用整套[默认键位](overrides/client/configureddefaults/options.txt)，备份实例的 `options.txt`，仅用新版 `configureddefaults/options.txt` 中的 `key_` 行替换原文件的同类行。

</details>

### 安装服务端

解压服务端 ZIP，用 Python 3.8+ 运行 `python3 -B install_server.py /path/to/server`。接受 Minecraft EULA 后可加 `--accept-eula`。新服默认普通难度，地形包放在世界目录的 `datapacks/`。升级前先按[服务器维护](#服务器维护)停服备份，`--force` 会覆盖同名预置文件。

### 按键和画面

| 操作 | 新实例默认设置 |
|---|---|
| 移动与地图 | 左 Ctrl 疾跑，`B` 切换提灯，`M` 打开地图，`N` 查看路点，小键盘 `+` 新建路点 |
| 任务 | `U` 星野牧歌，小键盘回车 Heracles，主键盘 `0` Ponderer |
| 鼠标中键 | 在世界中选取方块，在容器界面整理容器或物品栏。改键界面可能标红，实际场景不冲突 |
| 提示 | `F3+H` 切换物品 ID 和耐久等高级提示，新实例默认开启 |
| 光影和远景 | 默认开 Complementary Unbound，未绑定切换键。帧率低时可在「视频设置 → 光影包」关闭。远景默认关闭，在「Distant Horizons 设置 → 启用渲染」打开 |

<details>
<summary>画面、地图和资源包的默认值及版本</summary>

- 简体中文，帧率不限，视场角 100，界面尺寸 5（窗口不足时自动调低）。渲染距离 10，模拟距离 8，粒子减少，生物群系过渡 1，关闭实体阴影，云为快速。
- Diorama 左上角 96 像素方形小地图，锁定北向，显示指南针、坐标、群系、玩家、生物、掉落物、死亡点、床和路点。
- 光影用 LabPBR（`RP_MODE=3`），关闭 POM，阴影距离 32，`SUN_MOON_STYLE_DEFINE=1`。预设在 `configureddefaults/config/iris.properties` 和 `configureddefaults/shaderpacks/ComplementaryUnbound_r5.10.1.zip.txt`。
- [资源包顺序](overrides/client/configureddefaults/options.txt)从下到上为 Serilum 翻译、模组自带包、Vanilla Ultra、Create Ultra、机械动力附属汉化、模组剑、Hyper Punchy、游泳修复、灯笼、药水、风弹、末影水晶、箭、Waystones、I18n、钠汉化、结构汉化。游泳修复仅含动作文件，标注 1.21.9 以上格式；它和结构汉化均预设为「不兼容仍启用」。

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

</details>

### 汉化

选择简体中文即可在菜单、单人和联机中使用[补充汉化](translations/zh_cn/)。译文随客户端 `kubejs/assets/` 更新，内测服不再推送。I18n 在运行时生成并自动更新，不计入外置包。同名译文取决于资源包优先级。Serilum 译文首次下载后按 `F3+T` 或重启生效。

**自动汉化下载失败时**：I18n 3.8.0 曾握手失败、回退超时，隔离客户端重试已生成并加载 `Minecraft-Mod-Language-Modpack-Converted-1.21.1.zip`。若下载恢复后仍缺汉化，请确认它在资源包已选列表中。兼容版另带[离线回退包](translations/i18n_fallback/CREDITS.md)，覆盖 11 个命名空间的 805 条译文，优先级最低，不替代完整的在线更新。

<details>
<summary>翻译范围、许可和维护</summary>

- 146 个命名空间，9,925 个非下划线开头的键。约 2,400 条来自 CFPA 等公开汉化，其余自行翻译。许可为 CC BY-NC-SA 4.0，见[来源和署名](translations/zh_cn/CREDITS.md)。保留模组原译（含「群组：stone」），不另译调试字段、内部 ID、条件名和命令参数。
- [海灵物语](overrides/client/kubejs/assets/mcgguide_aquamirae/mcg_guide/guide-7-2-zh.json)：未找到适配 7.2 的维护版中文指南，沿用模组译名，按第 14 次修订补译 12 步入门、23 篇专题和 77 个物品条目。用 MCG Core 1.1.0 的加载器验证，7.2.13 有无现有英文缓存都选中中文；保留联网更新。指南按模组版本而非游戏语言选择，7.2.x 切换语言后仍读中文版。更新指南或模组时需复核版本范围和修订号。`Contents`、`Search` 等界面文字由模组直接写死，仍为英文。
- [翠绿魔典](overrides/client/kubejs/assets/hexalia/patchouli_books/verdant_grimoire/zh_cn/)：CFPA 旧版与 Hexalia 1.3.8.3 的玩法和章节不同，沿用已有译名，按现版补齐 5 个分类、25 个条目和 177 页正文。已核对 60 处书内跳转和 61 页配方编号。
- 车万女仆手册的 139 个文字键均有模组自带简中译文，沿用原译。Heracles 教程使用[客户端默认文件](overrides/client/configureddefaults/)，PackMenu 的[支持者页](overrides/client/kubejs/assets/packmenu/texts/supporters.txt)由 KubeJS 提供。
- Complementary Unbound 仅带英文，许可不允许修改光影包。Iris 优先读取游戏语言表，故自译放在 `kubejs/assets/minecraft/lang/zh_cn.json`。光影更新后用 `python3 tools/shader_lang.py <光影包 zip>` 检查增删键。
- 预置 `data/serilum/translations/pack.mcmeta`，避免 Collective 下载译文前游戏就把 Serilum 从启用列表移除。

</details>

### 校验已有实例

[锁定清单](pack.lock.json)共 265 项：双端 196 个 JAR，仅客户端 48 个，仅服务端 3 个（Vouch、官方 Heracles 和官方 REI），另有 18 个客户端外置包。客户端应有 244 个 JAR 和 18 个包，标准服务端应有 199 个 JAR，不含内测服另装的 BlueMap。构建时生成的离线译文包不单独计入下载项。

在仓库根目录运行，把参数换成实例目录。脚本只读核对 `mods/` 顶层 JAR 的文件名和 SHA-256，客户端也核对清单内的资源包、光影包和数据包。为兼容不区分大小写的文件系统，同一端的锁定路径不能仅大小写不同。随包复制的 FTA 预设是预置文件，独立于锁定清单。

```sh
python3 -B verify_pack.py pack.lock.json client "$CLIENT_INSTANCE"
python3 -B verify_pack.py pack.lock.json server "$SERVER_INSTANCE"
```

## 构建与发布

- 首次发布或修改[双端兼容模组](tools/wanzi_compat/)时，先用 JDK 21 和已安装的 NeoForge 21.1.268 运行 `python3 -B tools/wanzi_compat/build.py --java-home "$JAVA_HOME" --libraries "$SERVER_INSTANCE/libraries" --side server`。构建器优先校验 `dist/` 下的同名产物。新文件先随 `main` 发布到 `latest`，确认能按清单下载后再发版本标签；不可覆盖已发布的同名 JAR。
- 本地运行 `python3 -B tools/build_release.py`，产物在 `dist/`。两端预置文件按实例相对路径分别放入 `overrides/client/`、`overrides/server/`。铁路配置、FTA 预设、Promaid 配置、道路脚本、矩阵附魔台配方和 Easy Magic 排除标签必须是普通文件，不能用符号链接。
- 推送到 `main` 时，修改 `pack.lock.json`、`overrides/`、`translations/`、`licenses/`、`tools/`、`verify_pack.py` 或 `.github/workflows/release.yml` 会更新 `latest`。推送 `v*` 标签发布对应版本，也可手动触发。
- 发布前运行 `python3 -B -m unittest discover -s tests` 和 `node tests/test_country_roads.js`。构建核对 SHA-256 和已有的 SHA-512，再计算客户端索引的 SHA-1、SHA-512。用 Java 21 从 ZIP 临时安装专服，核对 JAR、FTA 预设和道路脚本，不启动游戏服。任一步失败即停止发布。
- Release 提供带版本号的客户端、服务端和 Heracles、REI 补丁（MIT 许可见发布说明）。`latest` 另有[固定文件名客户端](https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/download/latest/modpack-neoforge-1.21.1.mrpack)，内容相同。补充汉化和署名只随客户端发布。含 CurseForge 下载链接的包不能上传到 Modrinth 网站。
- 构建从 `latest` 下载并校验 Heracles 和 REI 补丁。更新时清理旧整合包，保留旧汉化和补丁附件，补丁内容变更才换名。误删 `latest` 时先恢复 Release 和补丁，再构建。CurseForge CDN 优先用 `edge.forgecdn.net`，Spice of Life: Carrot Edition 的路径用 `/files/7374/98/`，补零曾报 403。

## 服务器维护

1. **停服冷备**世界、Vouch 数据、配置和原配装。移出清单外的旧 JAR，标准服包括 `bluemap-5.7-neoforge.jar`。需要网页地图时，先在副本里验证[重启和存档](#网页地图)。
2. 运行[服务端安装器](#安装服务端)。安装器核对手动安装项和 NeoForge 安装器，整批 JAR 校验通过后才替换。替换或最终校验失败时只尝试恢复 JAR。若要回退，还需恢复原版 NeoForge、配置和存档。
3. 核对 `server.properties` 的 `difficulty=normal` 和 `user_jvm_args.txt`。安装器只补缺少的 Country Roads 参数，保留自定义值（含引号），旧脚本写入的重复默认值需手动删除。移除 Moonlight 后，睡眠比例、戍民巡逻队和殉道坛生成沿用各自默认值，已有世界保留存档值。
4. [校验文件](#校验已有实例)后启动。打印 `Done` 后进程应持续存活，游戏列表可查询。执行 `stop` 后各维度应保存，退出码为 `0`，`level.dat` 非空。对照[已知问题](#已知问题与补丁)检查新增 `ERROR`、`FATAL`。RCON 仅在需要时开启，用完关闭并重启。

<details>
<summary>从服务端推送汉化迁移到客户端内置汉化</summary>

核对官网包中的 `overrides/kubejs/assets/` 和 `overrides/kubejs/zh_cn-CREDITS.md`，通知玩家更新，再停服备份 `server.properties`。安装器会清除本项目旧汉化推送，保留其他资源包。手动迁移时，确认 `resource-pack` 指向本项目旧包后再删除它和 `resource-pack-sha1`、`require-resource-pack`、`resource-pack-prompt`，然后重启。临时实例用 `--skip-neoforge` 验证过这四项清理，其他行未变，未启动游戏服。

</details>

## 地形

主世界用 ReTerraForged: From the Ashes（FTA）0.0.37，双端安装。客户端装它是为了单人世界也用同一套地形，联机时不依赖客户端这一份。预设是 [fta-isles-v2](presets/reterraforged/fta-isles-v2.json)，世界高度 576（Y-64 到 Y511）。

- **预设只在世界第一次启动前生效**：专服把数据包 [reterraforged-preset-1.21.1.zip](overrides/server/world/datapacks/reterraforged-preset-1.21.1.zip) 放进世界的 `datapacks/`，`level-type` 保持 `minecraft:normal`。单人用实例 `datapacks/` 里的同一个文件（构建时从服务端这份复制进 `.mrpack`，仓库不另存），在创建世界时拖入。
- **平地起伏。** 新世界将 FTA 的 `plains` 和 `steppe` 垂直缩放从 `1.0` 调到 `0.55`，保留山地、河流和群岛参数。旧世界升级时保留原地形包，避免新旧区块交界处出现落差。
- **洞口**：平原、向日葵平原、积雪平原、草甸、热带草原及其高原用 `neoforge:remove_carvers` 同时限制峡谷和普通洞穴，保留深层洞穴。全局峡谷概率 `0.005`，传统洞穴 `0.07`，面条洞穴限 `Y < 48`。
- **内测服**：12-12 换随机种子开图，日志确认两项缩放为 `0.55`。出生点向四周各 2,000 格的方形范围内，63,001 个区块均为 `full`。这不代表道路已铺完。地表落差和洞口数待[对照测试](#首测清单)。

### 为什么换成 FTA

原版村庄建在坡上时，农田的水可能顺坡淹村。旧方案 UltraTerraForged（UTG）用 Improved Village Placement（IVP）把村庄限制在平地。FTA 维护者称其地形生成会避开山地来放村庄等地表结构。12-08 用同一种子和相同的其余模组对比，村庄统计范围为出生点周围 1,000 格。[MC-140619](https://mojira.dev/MC-140619)

| 指标 | UTG + IVP | FTA 默认预设，无 IVP |
|---|---|---|
| 新世界首次启动 | 57–60 s | 134 s，之后重启 3 s |
| `/locate` 针叶林村庄 | 7.3 s | 1.0 s |
| Infinite Railways 首次规划 | 超过 1 小时未完成 | 97 s，152 站 |
| 村庄、被淹的村庄 | 1、0 | 10、0 |

这组耗时反映两套方案的整体表现，FTA 默认预设也更平缓。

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

单人和专服随探索分批规划，停服保存，不主动避开非村庄结构。联机以专服为准。`/railway build` 会阻塞主线程，不预建。0.3.1 缺 `bridge/stone_deck_diag.nbt` 和 `stone_railing_diag.nbt`，斜向石桥可能缺件，需实际试车。

要在旧实例采用新预设，退出游戏，备份单人存档和 `config/infiniterailways-common.toml`，再按表修改。它会影响所有单人世界后续规划；保留旧规则请另建实例。扫描面积降到原来的约 7%，不代表耗时同比下降。

**断轨**：日志出现 `Dropping segment after 600 retries … TRACK GAP HERE` 时，检查 `-Dcountryroads.deferAll=true`。专服安装器会补上，单人需手动加到启动器的 Java 参数。保留 `roadsInOldChunks=true` 供道路补绘。

内测服曾因后台区块等道路规划超过 600 次重试（约 10 分钟）而断轨，`/railway repair` 无效。`countryroads.waitCapMs` 的 2 秒放行不覆盖后台票据。启用 `deferAll` 后玩家靠近断口，轨道自行补齐。结论来自代码和线程转储，未找到对应公开 issue；路边营地另有等待，不受该参数控制。

## 卡顿

先看主线程是否在等区块生成，再查同机 CPU 和内存。服务端用 `/spark profiler`，客户端掉帧用 `/sparkc profiler`。Diorama 改用处理器绘图只影响客户端。

| 现象 | 怎么判断和处理 |
|---|---|
| 首次探索时 `Can't keep up` | 查 `NaturalSpawner` 或 `millager$findNearStructures` 是否同步调用 `Level.getChunk`。旧世界走出预生成区后最长落后 53.9 秒。Millager 曾触发 60 秒看门狗，`command_post_scan_radius` 已从 6 降到 2。对比同一路线首次和再次经过的日志。 |
| `SERVER_STALL` | 若此前出现 `Saving and pausing game...`，主线程停在 `waitUntilNextTick`，先确认是否所有玩家都暂停了。`pauseWhenAllPlayersPaused = true` 时属预期行为。首刻约 10 秒的蓝图扫描见[启动日志](#启动日志)。 |
| Chunky 进度停住 | 查看生成线程是否在 `RoadNetwork.plansNear` 等规划。曾等待约 4 分 36 秒后自行恢复。看 Chunky 区块计数，不用远景超时提示判断。 |
| `CountryRoads-scan` 持续满载 | 扫描反复调用 FTA 计算结构位置，结果不跨会话保存。默认占一半核心，玩家退出后也可能继续。专服用 `-Dcountryroads.scanThreads=3` 给区块生成留余量，代价是铺路变慢。不要关闭旧区块补绘。 |
| 开远景后服务器负载升高 | `DH-World Gen Thread` 会实际生成区块。专服 `config/DistantHorizons.toml` 把 `numberOfThreads` 从 6 降到 2，`maxGenerationRequestDistance` 从 4096 降到 512 区块（8192 格）。旧服需手改并重启。两人在线效果待测。 |

客户端远景和单人铁路默认自动分配线程。旧实例先退出并备份，在 `config/DistantHorizons.toml` 的 `[common.multiThreading]` 下删除 `numberOfThreads` 一行，将铁路配置 `[Performance]` 下的 `backgroundThreads` 设为 `0`。重启后用同一光影、视距和路线对比帧时间尖峰和远景补齐耗时。

<details>
<summary>性能对照数据（旧世界，不代表当前服表现）</summary>

- FTA 首次启动曾用 494 秒，主要耗在道路扫描；另一新世界耗时 27.6 秒。重启分别约 6 秒和 9 秒。
- 内测服 6 个扫描线程在玩家下线后仍跑满约 20 分钟。限制为 3 个后，两人在线期间扫描约占 3 核，未见 `Can't keep up`。本机单人副本关闭 `roadsInOldChunks` 后扫描在第 4 分钟停止，开启时 5 分钟仍未停，但关闭可能留下断路。
- 开启远景后，22 秒内 DH 生成线程合计消耗约 66 CPU 秒，道路扫描约 19.5 秒。另一次无人在线 10 小时，整个进程约占 0.3 核，没有观察到 DH 空转。在线时的内存增长仍待测。

</details>

## 选型与排除

- 沿用已定方案：地形 FTA，地图 Diorama 0.13.0，配方查看 REI 16.0.799，机械 Create 6.0.10，航空 Sable 2.0.6 及其附属。渲染用 Sodium 0.8.13、Iris 1.8.14-beta.1 和 Sodium Extra 0.9.5，三者的版本要求只在 Sodium 0.8.13 上重合。
- 优先从用户收藏中选装。端别、版本和前置以平台发行和 JAR 里的声明为准，问题查公开 issue 和发行说明。
- 单人玩家也要能玩到几乎全部内容。改地形、结构、战利品和玩法的模组装双端。Vouch 只用于专服，Heracles 和 REI 在专服用官方版、客户端用补丁版。平台标为「客户端不支持」的世界生成或数据类模组，联机时由专服运行，单人时由内置服务端运行。

### 选装取舍

<details>
<summary>玩法、物品、女仆和依赖</summary>

| 项目 | 决定 | 依据 |
|---|---|---|
| Quark Oddities 1.21.1 | 双端全开 | 收藏中已有 Oddities、Quark 和 Zeta。Oddities 要求安装 Quark，不限具体版本。使用 [Quark 4.1-490](https://modrinth.com/mod/qnQsVE2z/version/EAcIW3dC)、[Zeta 1.1-41](https://modrinth.com/mod/MVARlG2f/version/K1ud4eOu)（≥ 1 且 < 1.2）和 Quark 内嵌的 Biolith 3.0.14（≥ 3.0.0 且 < 3.1.0）。NeoForge 21.1.268 满足 Quark 和 Zeta 中较高的下限 21.1.252，无需另装库。 |
| Save My Shaky Network 1.4.5（双端） | 12-09 装上 | 拦截 Placebo、Aquamirae、Quark 的赞助者名单和更新检查请求，不影响正版验证、皮肤和连服。默认配置。1.4.4 配 Aquamirae 会崩（[#20](https://github.com/gizmo-ds/smsn-mod/issues/20)），1.4.5 已修。 |
| Keep Some Inventory 2.0.1 | 不装 | 加载时强制 `keepInventory=true` 并改写死亡掉落，已移出收藏。Curios 服务端 `keepCurios = "ON"` 保留饰品栏物品，其余掉落由 Quark 留存图腾按条件收纳。 |
| ItemPhysic 1.8.17（双端） | 已装 | 掉落物以平躺的 3D 模型显示。发行说明记录修复 Sable 性能和日志问题。复用 CreativeCore 2.13.58（要求 ≥2.13.48）。服务端用 `vanillaFlowBehavior=true`、`disableCactusDamage=false` 保留水流运物和仙人掌销毁物品，拾取保持原版。 |
| Sable: MaidRagdoll 2.3.3-beta-hotfix、RagdollLib 1.6-beta | 12-12 已移除 | 不再使用女仆布娃娃效果。其余模组未声明依赖这两个项目，保留 Sable、车万女仆和 `tlm_sablecompat`。 |
| Super Powers 1.72.1 | 12-11 移除 | 用户决定，已移出双端清单、内测服和收藏，并删除配套的 `kubejs/data` 命令回显规避脚本。 |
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
| ProjectE / Botania / Storage Drawers 13.11.4 / Pixelmon 9.4.3 | 不装 | 依次因为：专服崩溃；没有 1.21.1 版；压实抽屉吞物品；NPC 战斗崩溃。 |
| Crop Critters 1.5.0 | 12-10 移除 | 用户决定。它让作物种子能种在泥土、草方块等非耕地方块上（`VegetationBlockMixin` 放宽 `mayPlaceOn`，`CropBlockMixin` 让作物在泥土上不掉落），但不在耕地上的作物不会生长，配置里没有开关。它的杂草、作物小生物、灵魂耕地和种子球一起移除，已生成的这些方块和物品会消失。 |
| Touhou Little Maid: Spell 1.9.2 | 技术阻断 | 它的 coremod 改 Create 的 `AbstractContraptionEntity`，让 Sable 的 Mixin 注入失败，已复现。 |
| Goety 3.2.3、Goety Owned Fix | 技术阻断 | Goety 的 TOML 含未展开的 `${neo_version_range}`，加载器无法解析。 |
| Better Combat Particle、Even Better Enchants | 技术阻断 | 只有 Fabric 版，或必需前置只有 Fabric 版。 |
| Analog Audio 0.1.6（内嵌 AnalogLib 0.1.1、LampLib 0.1.0） | 双端移除 | 用户决定，已移出收藏。无其他模组依赖这两个库。内测服重启仅记录缺失，旧世界中该模组的方块和物品会消失。 |
| Create: Advanced Frequency Network 2.0.2、Touhou Maid: Steward 2.1.0 | 双端移除 | 用户决定，已移出收藏。内测服重启仅记录缺失，旧世界中 AFN 的方块和物品会消失。 |
| Create: Treadmill 1.17 | 不装 | 专服加载客户端类崩溃，[#11](https://github.com/gly091020/CreateTreadmill/issues/11) 未关闭。 |
| TLM Agent Tweaks 1.0.0-beta.1 | 不装 | 与已装的 maid_self_talk 重复，服务端会连 OpenAI 接口。 |
| Withering Heights | 不装 | 1.21.1 只有 2024-10 的 beta，Forge 专用，已移出收藏。 |

</details>

<details>
<summary>地形、道路和结构</summary>

| 项目 | 决定 | 依据 |
|---|---|---|
| 仅服务端改双端：FTA、Lithostitched、Abridged、Deeper Oceans、Formations 及 Formations Overworld、Moog's 结构库和 5 个结构包、More Fossils、Hopo Better Underwater Ruins、Better Chorus Trees、Village Spawn Point、Loot Integrations 及其 Hopo 附属、Civillis 两个兼容包 | 12-10 改为双端 | 用户要求单人也能体验完整内容。都是世界生成、战利品或数据类模组，联机时以服务端为准。FTA 0.0.36 的 `neoforge.mods.toml` 两端都声明，带建世界界面的客户端 Mixin；公开 issue 里 NeoForge 1.21.1 创建世界崩溃（#19、#39）已修或查明是其他模组，没有客户端专属的未关闭问题。单人建世界和进服未实测。 |
| FTA 0.0.37（双端） | 采用 | 沿用原预设，作者报告预生成加快，地形与 0.0.36 相同。见[地形](#地形)。 |
| Hopo Better Underwater Ruins 1.2.1b（双端） | 已装 | 新增 4 组水下遗迹，沉船间距从 24/4 改为 35/26，分布扩至海滩和河流。与现有文件无覆盖冲突。FTA 隔离服启停和重启无新增 `ERROR`，能定位水下城市、小遗迹和化石。对照中最近的沉船从 376 格变为 1,903 格。只影响新区块。 |
| Better Chorus Trees 1.1.0.0（双端） | 已装 | 替换 `minecraft:blocks/chorus_flower`，砍茎会掉紫颂花。无同表覆盖，与 Hopo 水下遗迹通过 FTA 隔离服启停测试。 |
| Create: Let The Adventure Begin 4.1.1（双端） | 12-09 加入 | 纯数据包，33 种 Create 风格结构和 1 个附魔，GPL-3.0。FTA 隔离服验证：加载、6 类结构 `/locate` 可定位、重启正常，新增错误只是远距离 `/locate` 引起的停顿诊断。只有英文和俄文。 |
| UltraTerraForged 1.0.4、Improved Village Placement 1.2.0 | 12-09 移除 | 地形换成 FTA。Lithostitched 仍被 Abridged 和 More Fossils 依赖，保留。 |
| FreeTerraForged 1.0.0 | 不装 | 2026-09-18 后没有稳定版，有未关闭的海岸断层 [#383](https://github.com/ETcodehome/FreeTerraForged/issues/383)、海洋替换 [#388](https://github.com/ETcodehome/FreeTerraForged/issues/388)、卡死 [#374](https://github.com/ETcodehome/FreeTerraForged/issues/374)。 |
| Terralith、Tectonic、Aero Islands | 不装 | 与地形模组同改主世界，没有兼容声明。 |
| RoadWeaver 2.3.2 | 不装 | 有专服崩溃报告，功能与 Country Roads 重复。 |
| Moog's Paths 1.2.0 | 移除 | 与 Country Roads 重复，路面和路灯不合原版风格。 |
| Better Trees 1.9.3 | 不装 | 与地形数据包有 14 个同名 `configured_feature`。 |

</details>

<details>
<summary>远景、性能和客户端工具</summary>

| 项目 | 决定 | 依据 |
|---|---|---|
| Distant Horizons 3.4.1（双端） | 12-09 加入，待首测 | 远景地形。FTA 的地形客户端按种子算不出来，所以服务端也装，由服务端真实生成区块后出远景，结果准确但更吃 CPU。新实例客户端默认不渲染，需要时自己打开。未关闭的风险：Iris 1.8.14-beta.1 配 DH 报 `DhApi$Delayed.configs` NPE 后禁用光影（[Iris #3346](https://github.com/IrisShaders/Iris/issues/3346)）；专服玩家全退出后 DH-IO 线程占约 10 核（[#1362](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1362)，可用 `generation.plan DISABLED` 规避）；专服堆增长（[#1365](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1365)，26.3 Fabric 报告）；飞行器在远处被 LOD 遮挡（[Sable #376](https://github.com/ryanhcode/sable/issues/376)）。已不成立的旧备注：Chunky 专服崩溃（[#1329](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1329)）已关闭；深度排序问题（[#1304](https://gitlab.com/distant-horizons-team/distant-horizons/-/work_items/1304)）由 DH 要求 SSRD 高于 1.8.6 处理，包内为 2.1.1-beta；空转忙等（#1352）3.4.0 已修。DH 生成的区块不带光照数据，BlueMap 可能缺块。以上均为公开报告，尚未实机复现。 |
| Turbo for Distant Horizons 1.6.4 | 12-10 移除 | 内测服启动自检时，它算的主世界高度与 FTA 实际地形 32 个采样点全部不符（`heights agree on 0 of 32`），主世界自动退回 DH 自带生成，Turbo 只接管下界、末地等少数维度，对本包没有实际收益。已移出清单、内测服和收藏。社区另有指其抄袭 DH SeedGen 的留言（[#1](https://github.com/Pocky-l/dhturbo/issues/1)），未附证据。 |
| Distant Horizons SeedGen 0.9.1 | 不装 | 2026-10-12 后未更新，未声明支持 DH 3.4。自述对自定义区块生成器"按设计不兼容"，FTA 属此类；多人要求服务端所有改地形的模组和数据包也装在客户端；12-10 起 FTA 和 Lithostitched 已双端，但地形预设数据包仍只在服务器世界里。ARR 许可。 |
| Separate Sable Render Distance 1.8.8 | 技术阻断 | 与 Immersive Aeronautics 1.1.4 的 `@Overwrite` 冲突，首次追踪实体时崩溃。 |
| Create Deep Seas / `irisflw` | 不装 | 与包内的 Colorwheel 冲突。Colorwheel 1.3.3 和 Colorwheel Patcher 1.0.5 已锁定为仅客户端。 |
| Fancy Block Particles Renewed 21.1.6.0 | 12-09 暂缓 | NeoForge 上有方块变黑（[#54](https://github.com/Hantonik/FancyBlockParticles/issues/54)）和渲染不安全导致崩溃（[#74](https://github.com/Hantonik/FancyBlockParticles/issues/74)）的未关闭报告，Sable 本身也改粒子。 |
| Server Browser 1.4.2 | 不装 | 默认从第三方拉服务器列表，私服用不上。 |
| Configured Defaults 21.1.3 | 已列入客户端清单 | 用于新实例的 `options.txt`、`config/DistantHorizons.toml` 和 `diorama/config.json` 预设，升级时是否保留玩家设置见首测清单。 |
| spark 1.10.124（双端） | 12-09 加入 | 帧率和卡顿诊断：客户端 `/sparkc profiler`，服务端 `/spark profiler`。GPL-3.0，NeoForge 1.21.1 最新版。 |
| ImmediatelyFast、EntityCulling、More Culling 等帧率模组 | 暂不装 | Liubai 已做实体、方块实体和粒子剔除，先用 spark 定位瓶颈再决定。 |

</details>

<details>
<summary>材质、界面和动作</summary>

| 项目 | 决定 | 依据 |
|---|---|---|
| Create Ultra 2.8 | 客户端默认启用 | 发行支持 1.21.1，已有的 Create、Iris 与 Colorwheel 满足渲染要求。2.8 修正工业铁窗和飞行器贴图错位。采用 LabPBR，飞行器和机械材质待实测。[发行说明](https://modrinth.com/resourcepack/create-ultra-pbr/version/JYLtWbwN) |
| [Vanilla Ultra 0.9](https://modrinth.com/resourcepack/vanilla-ultra-pbr/version/khI6BGOg) | 客户端默认启用 | Vanilla Ultra 支持 1.21.1，主要沿用原版底图，针对 Complementary 的 LabPBR 制作，可关闭 POM。方块法线和高光贴图中 2,211 张为 32×32。与 Create Ultra 2.8 有 10 张同名但内容不同的铜块和红石火把贴图，由上方的 Create Ultra 覆盖。项目页未列公开问题追踪器。 |
| [SPBR Legacy 261207](https://modrinth.com/resourcepack/spbr/version/btgV0mwV) | 低分辨率备选，未启用 | 支持 1.21.1 和 LabPBR，1,973 张方块法线和高光贴图中 1,957 张宽 16 像素，但另有灯笼和药水模型与现有包重叠。社区曾在 1.21.1、Iris 1.8.1 下报告[下界岩视差异常](https://github.com/ShulkerSakura/SPBR/issues/15)，该问题已关闭，本包关闭 POM，未实机复现。 |
| UltimaCraft PBR 1.9 | 暂不装 | 贴图按 UltimaCraft 主包绘制。和 Vanilla Ultra 叠加时，多处法线或高光会套在不同的底图上。1.9 支持 1.21.1，附带的 OptiFine 专用材质不会由 Iris 加载。[项目说明](https://modrinth.com/resourcepack/ultimacraft-pbr) |
| Mandala's GUI - Dark mode 2.1 | 12-09 不装 | 用户决定，已移出收藏。格式号 64 没写兼容范围，游戏标为不兼容；只改原版界面，模组界面仍是浅色。 |
| Pixlli V58 2D Foliage 128x（仅客户端） | 移除 | 实测帧率过低，已移出收藏。附属 Pixlli Emiores V2 未装。 |
| Fresh Animations 1.11.2 + Extensions 1.10.2 | 12-09 不装 | 用户决定，已移出收藏。要加 EMF 3.3.16 和 ETF 7.2.9（仅客户端）。EMF 有两个和本包相关的未关闭问题：玩家站在 Sable 物理结构上进入视距时动作冻结（[#552](https://github.com/Traben-0/Entity_Model_Features/issues/552)，最新 Sable 仍复现，触发条件是 Player Extensions），Create 仓库管理员帽子错位（[#541](https://github.com/Traben-0/Entity_Model_Features/issues/541)）。 |
| 3D Skin Layers 1.12.0（仅客户端） | 12-09 装上 | 替代 Fresh Animations，让玩家皮肤外层立体化，不需要 EMF。3D Skin Layers 有一个和 Sable 相关的未关闭问题：Sable Ragdolls 布娃娃状态下外层显示异常（[#330](https://github.com/tr7zw/3d-Skin-Layers/issues/330)），本包未安装该玩家布娃娃模组。Sable 的多个崩溃报告里出现 3D Skin Layers，但都不是它引起的。 |
| Wavey Capes 1.11.3 | 12-09 移除 | 用户决定，已移出收藏。 |
| Default Options 21.1.8（仅客户端） | 移除 | 用户反馈主菜单崩溃，日志有 NVIDIA Xid 31，时间与首次启用光影和 128x 材质重合，模组是否为主因未单独验证。已移除预置和收藏，Balm 留给 Waystones。 |
| Punchy! Compat Collection 资源包（[合集](https://modrinth.com/collection/GypBAs4y)） | 启用 6 个 | 只选不需额外模组的 Hyper Punchy、游泳修复、灯笼、药水、风弹、末影水晶，SHA-512 与 Modrinth 一致。动作底包只选一个，游泳修复与末影水晶的配置合并见[功能与资源重叠](#功能与资源重叠)。 |
| Punchy 备选包 | 不装 | zMezo's Punchy Tweaks 重复修改游泳动作，Charmsy 是饰品挂件。排除需 Modefite、EMF、CIT Resewn、Sinytra Connector 或 Puzzle 的包、缺少对应模组的联动、改变原版风格的材质和已弃用的修复。Whimscape 还会覆盖 Fresh Waystones，p1kl's 3D Items 与现有包大面积重叠。 |
| Modefite 1.0.1+1.21.1（仅客户端） | 待定 | 将 1.21.4 物品模型定义移植到 1.21.1，部分 3D 包依赖它。NeoForge 1.21.1 仅 2026-05-12 一版，无前置。手持物品渲染与 Punchy 修改同一处，未见该版本公开崩溃报告。作者提示部分包自带的核心着色器可能导致资源重载失败。 |
| Don't Punch My TACZ 0.5.3-beta.1 | 不装 | 自动把 Create 土豆加农炮、伸缩手、建造之杖等加进 Punchy 黑名单，beta 版。先实测这几样物品，出问题再在 Punchy（F8）里手动拉黑。 |
| Immersive Interfaces 0.8（[Modrinth](https://modrinth.com/resourcepack/3sV1gvyJ)，仅客户端） | 12-10 不装 | 用户决定，已移出收藏。0.8 是最后一个标 1.21.1 的版本，格式 15–97。重绘原版界面，模组界面不变，和 Mandala's GUI 不装的理由相同。它改写 `rendertype_text` 等核心着色器，并用 `zh_cn.json` 把箱子等容器标题换成私用区字形来画插图。GitHub 有 50 多个未关闭问题，其中 1.21.1 NeoForge 上容器里堆叠数字被物品图标挡住（[#95](https://github.com/Shrimpsnail/Immersive-Interfaces/issues/95)），箱子界面和其他模组冲突时错乱（[#96](https://github.com/Shrimpsnail/Immersive-Interfaces/issues/96)），开光影时文字出现条纹（[#85](https://github.com/Shrimpsnail/Immersive-Interfaces/issues/85)）。与现有包只有 Hyper Punchy 的外语文件和图集文件重叠，图集会合并。都是社区反馈，未实机复现。 |
| Slightly Improved Font 1.1.6（[CurseForge](https://www.curseforge.com/minecraft/texture-packs/slightly-improved-font)，仅客户端） | 12-10 不装 | 用户决定，已移出收藏。latvian.dev 制作。只替换 5 张字体贴图（英文、带重音字母、非拉丁欧洲文字、灾厄村民字母、附魔文字），格式 15–9999。中文字形不变，中英混排时英文会换成新字形。与现有资源包和模组无文件重叠。 |
| Better Lanterns、Ray's 3D Rails / Ladders 等 3D 资源包 | 未装 | Pixlli 已移除，可重新评估这些包。3D Crops 仍使用 1.21.4 格式，Better 3D Beds 仍需要 EMF。 |
| 3D Armor 0.9.4.2 | 不装 | beta 版，要 EMF。 |

</details>

<details>
<summary>汉化、视频和声音</summary>

| 项目 | 决定 | 依据 |
|---|---|---|
| Explorer's Compass 结构汉化 v3.3（仅客户端） | 启用 | 开启 `translateStructureNames`。本机模组和数据包中查到 284 个结构定义，现有语言资源覆盖 164 个，补充汉化补齐其余 120 个。按文件核对，不代表世界实际注册或生成的结构数。 |
| Translations for Sodium v9.3.0（仅客户端） | 替代钠汉化包 8.0 | Sodium 0.8.13 的 89 条英文键覆盖 88 条，旧包覆盖 73 条。旧包已移出清单和收藏。 |
| 机械动力附属汉化包 2.0.1（仅客户端） | 低优先级启用 | 给 Sable 等 6 个模组补 330 条中文。放在其他外置包下方可保留已有译名。 |
| YuelingsPack 1.1（汉化资源包） | 不装 | 59 MB 中大部分是所属整合包的菜单背景图，对本包有用的只有 Create: Things and Misc 的译文。这部分改为合并 Miracles-Journey-I18N 的译文并自行补译，放进补充汉化包。 |
| WebDisplaysTogether 1.08 + MCEF 2.1.6-1.21.1 | 12-11 暂不装 | 用户决定，改查替代方案。NeoForge 1.21.1 1.08 存在客户端启动崩溃（`OverlayMixin` 找不到 `Gui.screenWidth`）和放置键盘崩溃，公开问题 [#3](https://github.com/He-Horatio/WebDisplaysTogether/issues/3) 未修；专服需手动部署 `mods/mcef-libraries`、Xvfb 及系统库，并由服务端运行无头 Chromium 与 FFmpeg 软编码推流，负载高且无 macOS 编解码构建；另有无头服务端渲染进程崩溃白屏报告（[#1](https://github.com/He-Horatio/WebDisplaysTogether/issues/1)）。均未在收藏中。 |
| WaterFrames 3.0.0-alpha.2 + WATERMeDIA 3.0.4 + WATERMeDIA: Binaries 3.0.4 | 12-11 已收藏待正式版 | 多人看视频首选替代方案，已加入 Axolotl 收藏夹（主模组归 `Neoforge 1.21.1`，两项前置归 `lib`），等 WaterFrames 3.0 正式版再联测。双端装 WaterFrames 与 WATERMeDIA（专服仅跑轻量同步时钟，默认关闭文件服务器），仅客户端装 Binaries（约 152.5 MB，内置 FFmpeg 9.0.3，不再需要 VLC 或 CreativeCore，支持 Win/Linux x64 & ARM64/macOS）。原生支持 B 站（无 Cookie 480p，填 Cookie 最高 1080p/8K）、YouTube（按需下载校验 `yt-dlp`）、Twitch/Kick/直链与直播流；3.0.0-alpha.1 已修 Create 动态结构崩溃（[#294](https://github.com/SrRapero720/waterframes/issues/294)），3.0.0-alpha.2 补了 Sable 立体声兼容。风险：WaterFrames 3.0 仍为 alpha，NeoForge 1.21.1 有 3.x 无声（[#315](https://github.com/SrRapero720/waterframes/issues/315)）和空播放列表加链接崩溃（[#307](https://github.com/SrRapero720/waterframes/issues/307)）未关闭；与默认光影 Complementary Unbound r5.10.1 的显色/过曝及 Create/Sable 联动待实测。2.1.23 正式版依赖旧版 WATERMeDIA 2.1.x 与系统 VLC（Linux 沙盒不兼容、Windows D3D11VA 硬解易静默闪退、Create 列车装电视崩存档），不建议选。 |
| Block Cinema 0.3.0 / WebDisplays 1.21.1 社区移植 | 12-11 不推荐 | 多人看视频备选调研，未在收藏中。Block Cinema 0.3.0（仅 CurseForge、ARR 闭源，发布约 1 个月）支持 YouTube/Twitch/自建 Jellyfin/直链实时同步且专服免装 MCEF，但不支持 B 站且客户端仍依赖 MCEF 2.1.6。WebDisplays Fork 2.6.0（要求非官方 MCEF 2.2.0）与 WebDisplays REMASTER 2.1.0 无真正的多人进度同步；WebDisplay Improved 4.0.0 网页播放仅支持 Windows 64 位。 |
| Raise Sound Limit Simplified 1.1.18（客户端） | 按需联测 | NeoForge 1.21.1 无外置硬前置。提高并发声源上限，并把部分声音处理移出渲染线程。1.1.17 修过声音重载线程问题，1.1.18 调整了并发数据结构。社区曾报告 NeoForge 1.21.1 正常退出时崩溃（[#29](https://github.com/RelativityMC/raise-sound-limit-simplified/issues/29)）。只有密集音效下出现掉音或帧时间尖峰时再单独测，检查连续重载资源、退出游戏和女仆自定义语音。 |
| Dynamic Surroundings 0.4.9（OreCruncher，客户端） | 可选氛围模组 | 有 NeoForge 1.21.1 构建，无外置硬前置。环境音与 Ambient Environment 有重叠，脚步与 Presence Footsteps 有重叠。社区曾报告与本包同版本 Sable 2.0.6 的机械结构碰撞时卡顿（[#185](https://github.com/OreCruncher/DynamicSurroundingsFabric/issues/185)），作者称修复已随 0.4.7 发布，0.4.9 又限制了密集声源的空间计算。若试装，先用 Low 预设，关闭重复的环境音和脚步模块，并关闭 Enhanced Sound Processing 来隔离女仆语音测试，再以 Sable 碰撞场景比较帧时间。尚未在本包实测。 |

</details>

### 功能与资源重叠

12-12 静态核对：锁定清单 264 个文件的 SHA-256 各不相同。[Ponderer 1.12.3](https://modrinth.com/mod/voXQB5Hr/version/7ruBoDjP) 要求 [Ponderer Lib ≥ 0.1.4](https://modrinth.com/mod/ponderer-lib/version/Jo5plsee)，已切换到独立项目的 0.1.4。复用 Create 内嵌的 Ponder 和 Flywheel。[Satisfying Buttons 2.0.0](https://modrinth.com/mod/Zf8HMFM5/version/O49ffNlV) 仅装客户端，新增前置 [TxniLib 2.0.0](https://modrinth.com/mod/vBbPDuOs/version/tbo2cy4H) 按双端安装，满足 ≥ 2.0.0。Heracles 和 REI 官方版与补丁版分端使用。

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
- **按键冲突**：星野牧歌的表情轮盘和女仆语音聊天共用反引号键，待进世界检查是否同时触发。

### 已装但有风险

| 项目 | 待排除的风险 |
|---|---|
| Quark Oddities 1.21.1 | 其他整合包在 NeoForge 21.1.230 上报告过[关闭背包界面后丢物品](https://github.com/VazkiiMods/Quark/issues/5658)。另有[留存图腾离开区块后消失](https://github.com/VazkiiMods/Quark/issues/5372)的报告，原作者后来未再复现。两项均未在本包实测，先用普通物品联测。 |
| Quark 4.1-490 及前置 | 沿用 Zeta 1.1-41。社区报告过 [1.21.1 客户端注册按键时崩溃](https://github.com/VazkiiMods/Zeta/issues/83)，触发组合未定；内嵌的 [Biolith 3.0.14](https://github.com/TerraformersMC/Biolith/issues/73) 可能沿用上个单人世界的群系数据。需测试客户端启动和连续换图。 |
| Starfield Pastoral 0.7.0fix4 | 0.6.3fix2 的主线程在 `MutantBugLairService.ensureRewardChest` 同步取区块，旧测试触发过两次看门狗。新版未确认修复。[#19](https://github.com/ChangQingElysium/Starfield-Pastoral/issues/19) 是 Forge 1.20.1 上首次进入星露谷前的卡顿报告，不能据此认定与本服同因。 |
| Satisfying Buttons 2.0.0 | 旧版有第二次进世界时崩溃的报告，已关闭但未注明修复版本。[#7](https://github.com/txnitxnichopper/SatisfyingButtons/issues/7) |
| Spider Overhaul 0.1.0 | 声明 Minecraft `[1.21]`，能加载，内容待确认。 |
| More Fossils 3.0.1（双端） | 注入世界生成，与 FTA 的兼容待确认。 |
| Village Spawn Point 6.1 | 有历史卡顿报告 [#3876](https://github.com/Serilum/.issue-tracker/issues/3876)。 |
| Bigger Better Statue 1.0.0 | 引用客户端渲染类的 Mixin 放在通用段，专服放雕像时可能报 invalid dist。 |
| Liubai 1.0.3（仅客户端） | 剔除实体、方块实体和粒子渲染，要和 Create、Sodium、Iris 一起看画面。 |
| Punchy! 3.2c + Better Combat Punchy Fix 1.0.1（仅客户端） | 闭源，只在 Discord 收问题，3.2c 的发行说明只写了“常规修复”。待看与 Vintage Animations、Spyglass Improvements 同屏时手部动作是否冲突；Create 的土豆加农炮、伸缩手、建造之杖手持时是否错位；Better Combat 武器的攻击动作由谁接管。不要装 Hold My Items，Punchy 会报冲突。 |

## 已知问题与补丁

### 客户端显示和输入

- **PackMenu 7.0.4**：旧版预先创建了只含支持者文本的目录，导致模组跳过解包。现改用 KubeJS 提供文本、原版全景替代占位背景、关闭示例徽标。隔离客户端从空目录启动时成功加载 10 个按钮，截图确认不再缺图。
- **药水和风弹**：[客户端脚本](overrides/client/kubejs/client_scripts/compat_assets.js)只在启用对应资源包时修正 50 个饮用模型和 `wind_charge.json` 的非法角度，保留风弹纹理动画和更高优先级的用户覆盖。隔离启动不再出现这些模型的 `Invalid rotation`，手持和使用动作待实测。

- **客户端早期窗口卡住**：把 `earlyWindowControl` 设为 `false`，`.mrpack` 已预置。
- **IMBlocker 5.6.3**：5.6.2 在 NeoForge 1.21.1 上启动崩溃，5.6.3 已修（[#164](https://github.com/reserveword/IMBlocker/issues/164)）。Linux 下切换输入法的效果待确认。
- **Linux 客户端输入法**：启动脚本设置 `GTK_IM_MODULE=xim` 和 `XMODIFIERS=@im=ibus` 才能用 IBus 拼音。启动器升级后要复测。
- **Spyglass Improvements 1.5.7**：替换了 Just Zoom。只能用手持望远镜或按 `Z` 调用背包、腰带栏里的望远镜，支持滚轮调倍率。1.21.1 版停在 2024-08-16。有用户报告打开设置界面崩溃（[#57](https://github.com/juancarloscp52/spyglass-improvements/issues/57)、[#74](https://github.com/juancarloscp52/spyglass-improvements/issues/74)），崩了就直接改 `config/` 里的文件；连续观察一分钟后望远镜可能卡到副手（[#87](https://github.com/juancarloscp52/spyglass-improvements/issues/87)）。
- **Modded Swords x Punchy! 1.5.2**：包内 `vtaw_Longswords.json` 的大写字母不符合资源路径要求。客户端日志已确认这条兼容定义被跳过。保留锁定的原版 ZIP，其他剑的握持动作按首测清单确认。
- **配方书遮住 REI 提示**：REI 16.0.799 先画提示，原版配方书随后盖住文字。[客户端脚本](overrides/client/kubejs/client_scripts/rei_recipe_book.js)把背包和工作台右侧的提示延后绘制。背包「压缩盒」已实测，`node tests/test_rei_recipe_book.js` 模拟检查了切换界面和重复绘制，工作台待实测。旧版可收起配方书；若提示消失，退出后移出 `kubejs/client_scripts/rei_recipe_book.js`。
- **REI「标签」页显示 `Failed to resolve tags! No tag data`**：隔离专服复现了 [1.21.1 NeoForge 的联机问题](https://github.com/shedaniel/RoughlyEnoughItems/issues/1811)。REI 16.0.799 专服发送标签时加了分帧头，客户端漏了解帧，读取 `request_tags_s2c` 请求编号时只有 3 字节可读。首次查询失败后，铁板、原木和图腾都读不到共用的物品标签。单人直接读本地标签。
    - [本地补丁](tools/PatchReiTags.java)只给 `TagNodes$Client` 的接收器补上 `SplitPacketTransformer`，专服保留官方版。隔离联机首次进服和重连后，连续查询 `curios:charm`、`c:plates/iron`、`minecraft:logs` 均成功，图腾显示标签树。两次都能查到铁板冲压、黄铜混合搅拌、铁矿粉碎和箱子合成。内测服实际加工和配方填入待验证。[上游修复](https://github.com/shedaniel/RoughlyEnoughItems/pull/1979)针对 1.21.9，未包含在 16.0.799 中。
    - 复现构建：用 JDK 21 执行 `java -cp asm-9.10.1.jar tools/PatchReiTags.java RoughlyEnoughItems-16.0.799-neoforge.jar rei-tagfix1.jar`。输入必须是锁定的官方原包，输出路径必须不存在。测试时仅在客户端副本替换原包，不要同时加载两个 REI。
- **机械动力加工页**：Create 6.0.10 有铁锭冲压配方 `create:pressing/iron_ingot`，但没有对应的 REI 分类。双端已装 [REI Create Integration Fix 1.1.0（RCIF）](https://modrinth.com/mod/rei-create-integration-fix/version/L8myjqHL)，复用 Create 6.0.10（要求 ≥ 6.0.0）和 REI 16.0.799（要求 ≥ 15.0.0）。隔离客户端单人实测铁板能打开「冲压」页，黄铜锭能查混合搅拌，`create:crushed_raw_iron` 能查粉碎，箱子仍有普通合成。REI 登记了 23 个 `create` 分类，包括 14 条冲压、110 条粉碎、80 条混合搅拌。普通合成仍是 4,460 条。隔离专服正常启动、保存全部维度并退出。RCIF 不修复[加载失败的配方](#启动日志)。
- **替换查看器的对照测试**：隔离客户端移除 REI 和专用提示脚本，改用 [JEI 19.76.1.484](https://modrinth.com/mod/jei/version/Eynzc0hl) 和 [MezzConfig 0.7.3](https://modrinth.com/mod/mezzconfig/version/20M07wi0) 后能进入单人世界。Create 主插件完成配方注册，但中央厨房 2.6.2b 的 `CCKJeiPlugin` 提交了空分类列表，触发 `recipeCategories must not be empty`。未验证 JEI 铁板页，不据此认定所有机械动力配方都受影响。暂不切换。

### 联机和玩法

- **藏宝图闪退**：两份崩溃报告显示，Target Dummy Dependency Fix 1.5 注册的 `moonlight` 让 Civillis 2.0.1 误启用地图联动。处理 `ClientboundMapItemDataPacket` 时找不到 `CustomMapData$Type`。双端已移除训练假人和补丁，[旧实例需清理](#升级旧客户端)，待两人重连验证。
- **容器整理按钮重叠**：Tidy Pockets 1.3.0 已移除，改用 Quark。若仍有两个按钮，检查[旧文件和设置](#升级旧客户端)。
- **Heracles 2.0.3**（Odyssey Quests）官方客户端在同步任务时因 `Heracles.getRegistryAccess` 空指针断开。上游修复尚未发布。客户端用补丁版，只把 `HeraclesNeoForgeClient.class` 换为上游修复，专服仍用官方版。新版发布后换回官方版。[#292](https://github.com/terrarium-earth/Heracles/issues/292) · [上游提交 0f71ee8](https://github.com/terrarium-earth/Heracles/commit/0f71ee807a8e6fd1189a90085b0ff13995dc99bb)
- **Quark 背包**。只开 `oddities` 和 `Backpack` 不够，双端还要安装 [Quark Oddities 1.21.1](https://modrinth.com/mod/qeEEslrN/version/GKlsdzEg)。隔离服加装并重启后，配方管理器中有 `backpack`、无 `backpack_no_hide`。工作台左右两列各放 3 张皮革，中列从上到下放劫掠兽皮、木箱、铁锭。背包占胸甲栏，增加 27 格，清空后才能卸下。
- **矩阵附魔台**。隔离服实测 Easy Magic 21.1.4 会接管普通附魔台，也会替换直接放置的矩阵台。现用[无序配方](overrides/server/kubejs/data/wanzi/recipe/matrix_enchanter.json)将普通附魔台加 1 颗青金石做成矩阵台，并用[排除标签](overrides/server/kubejs/data/easymagic/tags/block/unaltered_enchanting_tables.json)保留矩阵台。复测配方产出 1 个 `quark:matrix_enchanter`，放置目标仍是 Quark 方块；普通台仍由 Easy Magic 接管。
- **树苗种下后掉落**：玩家在旧世界的原版草方块上遇到过。相同配装的隔离平坦世界中，金合欢、橡树、白桦树苗经命令放置和相邻更新后仍在；模拟玩家放置各消耗 1 个，约两秒后未掉落。尚未复现完整右键流程。请在原位置和新铺草方块上分别用主手种植，记录维度、坐标、消耗和掉落。
- **女仆语音被覆盖**：Promaid 1.4.0 内置日语语音会盖过自选语音。双端预置 `config/promaid-common.toml` 的 `jarPackEnabled=false`。联机由专服决定，修改后重启；单人仅在缺少配置时写入。没装语音包时使用车万女仆默认语音。
- **声音物理**：暂不装 Sound Physics Remastered 1.5.5，用户反馈仍有问题，具体触发条件待确认。Sound Physics Perfected 1.17.5 已移除，反编译确认它会包装位置音效，导致车万女仆在 `PlaySoundSourceEvent` 中无法通过原声音对象的 `ICustomSoundBuffer` 播放自定义语音。旧实例更新后可在 `mods/` 检查两款模组的 JAR 是否已移除。
- **Vouch 0.4.1 的 Tab 列表**已实机复现新玩家登录后仍不显示。`PreAuthManager.showInTabList` 只发 `ADD_PLAYER`，缺少 `UPDATE_LISTED`。专服已设 `ui.effects.hide_from_tab_list=false`，登录前仍由 `hide_from_others` 隐身。
- **Create Stuff 'N Additions 2.1.5a** 默认禁用踏云附魔效果。服务端预置 `config/create-stuff-additions.toml` 已设 `enableAboveCloudEnchant=true`，修改后要重启，服务器会同步配置。

### 启动日志

- **加载范围**：原客户端 243 个 JAR 和内测服 198 个预期模组均有加载记录。问题集中在移动判定、配方和资源解析。兼容版新增一个双端自有模组，不增加外部前置。
- **海兔黏液块**：Critters and Companions 2.7.1 与森罗酒馆：至臻 1.0 同时修改移动时的第一处水中判定。[Wanzi Compat 1.0.0](tools/wanzi_compat/) 在第一处依次判定水、岩浆爱好者和海兔黏液块，第二处保留 Critters 原逻辑。隔离双端不再报 `@Redirect conflict`。升级两模组或 NeoForge 前须重新核对调用点。实际速度和跳跃待测。
- **家具座椅**：Create/Sable Compat 5.0 跳过未安装的家具模组，但已登记 16 个 Quark 座椅方块。另有 `Contraption.moveBlock` 局部变量不匹配警告，不能据此断言座椅全部失效。
- **远景**：Chunky 1.4.23 预生成快于 Distant Horizons 3.4.1 处理时，远景可能出现空洞，当前未复现。单人和专服都在 `[common.worldGenerator]` 设置 `generatorPlan = "CHUNKS_ONLY"`、`chunkGeneratorMode = "PRE_EXISTING_ONLY"`，只从已有区块制作远景，未探索区可能暂时不可见。批量预生成前把 `generatorPlan` 设为 `DISABLED` 并重启，等 Chunky 完成、保存后再恢复上述设置并重启。客户端渲染[默认关闭](#按键和画面)。
- **Relics 0.12.13 和 Create Stuff 'N Additions 2.1.5a** 在隔离专服启动时各报一次 `invalid dist DEDICATED_SERVER`。Relics 尝试加载客户端 `Screen`，Create Stuff 'N Additions 尝试加载 `AbstractClientPlayer`。两处模组注入（Mixin）被跳过，专服仍到达 `Done`。
- **配方**：[双端数据覆盖](overrides/server/kubejs/data/)处理原先报错的 11 条配方。隔离服查注册表确认恢复 5 条：三种帆分别用紫珀块、星野牧歌神秘树木板和桃花心木板；飞天茅台用小麦和糙米，獺祭用大米，两种桶酿均保留水和空瓶。原版红树木板配方仍在。旧版红树联动、引用已删除产物的铜脚手架和座椅、缺少 Create Confectionery 的 3 条焦糖配方共 6 条按条件跳过。
- **战利品**：酒馆竹桶、6 个玩偶、两项进度奖励和 `create_sa:blocks/propeller_render_prop` 共 10 张表只在所需物品存在时加载，保留原奖池。隔离服启动和重载均未再报这 10 张表的解析错误。可选联动装齐后的实际掉落未测。
- **饰品**：Curios 报 `scroll`、`spellbook`、`cape` 槽位未注册，不能据此判断全部饰品失效。
- **女仆动作**：修复 Promaid 1.4.0 `bullet_angel` 表达式括号和车万女仆 1.5.4 不支持的 `ctrl.elytra_fly`。193 条表达式通过解析，隔离启动不再报该属性错误。以离地、不在水中且未乘骑近似飞行，跳跃、飞行与落地姿势待测。
- **首刻停顿**：StardewCraft 打印的 `SERVER_STALL` 堆栈指向 Promaid 1.4.0 的 `BlueprintFileIo.scanExternalBlueprints`。新世界三次启动均停约 10 秒，有无 BlueMap 一样，不能归因于星野牧歌。

### 道路补绘

- **Country Roads 1.0.0-beta.10 断路**：专服开启 `deferAll` 后，地形可能先于道路生成。模组只会[定期重查仍在延后列表里的区块](https://github.com/ProfetGit/country-roads/blob/b90b3c767315b1109c6ba9803825902991b9a9a2/src/main/java/io/github/profetgit/countryroads/retro/Retrofit.java#L110-L124)。如果区块已经加载，既没有处理记录也不在列表里，路面就可能一直缺一整段。
  - **整合包**：专服和单人世界共用[自动补绘脚本](overrides/server/kubejs/server_scripts/country_roads.js)。每 5 刻检查一行，轮流检查主世界出生点和玩家周围各 9×9 个区块，只把已加载且漏掉的区块交回模组。玩家无需执行命令或重进。保留 `roadsInOldChunks` 开关和模组对建筑、居住时间的检查，不强制加载区块。已有处理记录（含空记录）的地方不重画，也不延长原版村道。地形规划尚未完成时仍需等待。
  - **隔离服**：模拟丢失待办记录后，脚本自动补齐 16 行路面，两处高差 1 格，仍需跳跃。旧图副本两次补桥均有错位，北端约差 5 格、南端至少差 1.5 格，另一路段偏西 14 格。原因未确认，升级前请备份并在副本实看接头，不要只查标记。
  - **内测服**：石桥、村道及北坡、西坡、东南铁路桥旁三段已接通。存档回读相邻高差最大分别为 0.5625 和 0.5 格，未改轨道和方块实体。仍需按[首测第 9 项](#首测清单)双向步行，单人补绘也待测。
  - **待复查**：部署前 63,293 个完整区块中，52 个有道路标记、548 个处理后无路、62,657 个待规划，36 个既无记录也不在队列。后者已修 5 个，出生点外围 25 个和远处 6 个待玩家靠近、规划结束并保存后再查。这些区块不一定有路。
- **Country Roads 停服**：隔离服在建档后不久执行 `stop`，尚未完成的道路补绘任务报 `CancellationException: world closed`。首轮日志确认 13 个维度保存成功，并生成了非空的 `level.dat`。

### 网页地图

BlueMap 不随标准服安装。内测服另装一份，`map.p3l.me` 可访问。只有已保存的区块才会上图，预生成和新探索区域需等区域文件保存。

- **重启超时**：BlueMap 5.7、Country Roads 1.0.0-beta.10 和 FTA 0.0.36 的隔离服曾在 `Done` 后约 60 秒被看门狗终止，退出码 1。BlueMap 的 `onServerStarted` 同步存档，生成线程在 `RoadNetwork.plansNear` 等规划。5.4 至 5.6 也有同步存档逻辑。副本仅移除 BlueMap 后查询和保存退出正常。内测服后续带图启动成功，不能据此认定已修复。
- **为何 `deferAll` 仍会卡住**：已保存到洞穴雕刻阶段的区块可能绕过[延后登记](https://github.com/ProfetGit/country-roads/blob/b90b3c767315b1109c6ba9803825902991b9a9a2/src/main/java/io/github/profetgit/countryroads/mixin/ChunkGateMixin.java#L38-L44)，`ChunkMap.saveAllChunks` 又绕过 `ServerChunkCache` 的[两秒等待保护](https://github.com/ProfetGit/country-roads/blob/b90b3c767315b1109c6ba9803825902991b9a9a2/src/main/java/io/github/profetgit/countryroads/mixin/ChunkWaitMixin.java#L31-L65)。
- **BluemapCreateEntityAddon 1.3.0-5.7** 把整段弯轨或坡轨画在起点高清瓦片，起点离开加载范围后整段消失，调高 `hires-slider-default` 无效。内测服用 `createentityaddon-1.3.0-5.7-tileclip2.jar` 按瓦片分画。本地 225 块瓦片渲染耗时 25.8 秒（原版 25.7 秒），近景和斜视角均能看到完整双线。换 JAR 后重启专服，再用 `bluemap force-update <地图 ID>` 重画瓦片。修复已提交上游 [PR #16](https://github.com/BeneHenke/BluemapCreateEntityAddon/pull/16)（基于 1.4.0 分支重写，待合并），上游发布后换回官方版。[#15](https://github.com/BeneHenke/BluemapCreateEntityAddon/issues/15)

### 模组更新核查

2026-12-12 按 Minecraft 1.21.1 和 NeoForge 核对 Modrinth、CurseForge（CFWidget 交叉核对）和 Heracles 补丁。31 项有新版，采用 22 个正式版和 7 个测试版，新增双端前置 TxniLib。版本、地址和摘要见[锁定清单](pack.lock.json)。

- **发布包**：官网客户端、服务端 ZIP 和 Wanzi Compat 1.0.0 的 SHA-256 均与发布记录一致。官网客户端索引的 262 项已逐一比对本机文件的 SHA-512，离线包中的 805 条译文与本地构建一致。
- **客户端**：本机 Axolotl 和隔离实例均通过 244 个 JAR 和 18 个外置包校验。自有补丁和离线译文由本仓库构建，不作为第三方模组收藏。
- **内测服**：199 个标准 JAR 通过校验，另装 BlueMap。原世界启动成功，配方从 7,474 条增至 7,479 条。启动至 `Done` 的错误从 34 条降至 13 条，剩余为客户端类加载、Curios 槽位、酒馆提示与数据映射、远景检查更新超时。两条线路复测均返回协议 767，网页地图可访问。游戏列表可查不代表进服后不会超时。
- **隔离测试**：客户端进入中文主菜单。标准专服 199 个 JAR 通过校验，沿用隔离测试世界，启动和重载均加载 7,479 条配方。列表查询返回协议 767，所有维度保存后退出码为 0，`level.dat` 可读。未使用内测服存档。

- **客户端**：[Iceberg 1.3.3](https://modrinth.com/mod/5faXoLqX/version/fp4uVyPx) 修复部分堆叠数量超过 99 时的崩溃。同步更新 Punchy、3D Skin Layers、Satisfying Buttons 和 [Snappy Blocks 0.0.90](https://github.com/ProfetGit/snappy-blocks/blob/main/CHANGELOG.md)。
- **物品与交互**：[Quark 4.1-490](https://modrinth.com/mod/qnQsVE2z/version/EAcIW3dC) 修复[多附魔书丢出再捡起时提示失效](https://github.com/VazkiiMods/Quark/issues/5716)，沿用 Zeta、Quark Ponders 和 Lootr。内嵌 Biolith 3.0.14 仍有[连续换图后保留旧群系数据的报告](https://github.com/TerraformersMC/Biolith/issues/73)。[Critters and Companions 2.7.1](https://modrinth.com/mod/Yd4wb5wZ/version/zEJAY7PW) 允许未命名的水獭自然消失。同步更新 Glowing Torchflower、[Traveler's Lantern](https://github.com/ProfetGit/travelers-lantern/blob/main/CHANGELOG.md)、Jade、Waystones Sable 和 Create: Bitterballen。
- **世界生成**：[FTA 0.0.37](https://github.com/Vladeezyy/reterraforged/releases/tag/v0.0.37-1.21.1) 的作者报告 Chunky 预生成快 2%～5%，本包未测提速。Moog's 结构库和 6 个内容包一起更新。[下界结构 3.2.1](https://modrinth.com/mod/nGUXvjTa/version/heY9ASA2) 的 `config/moogs_structures.json` 中，`replace_nether_fortress` 新建配置实测为 `true`，旧实例和内测服保留 `false`，新生成区块仍用原版下界要塞。
- **农场与酒馆**：[星野牧歌 0.7.0fix4](https://modrinth.com/mod/starfield-pastoral/version/NEKjyv3o) 修复配偶前往无门农舍导致的服务端崩溃。0.7 系列调整背包和共享农场，旧存档的物品和归属待核对。Kaleidoscope Adventure、Lib 和 Mellow 的完整发行说明未能核实。JAR 显示 Mellow 原名 Tavern Decor，保留 `cocktail_decor` 标识，但移除了旧网络通道，客户端和服务端要一起升级。现有 Tavern 1.2.0 满足 `[1.2.0,1.3)`，Lib 1.4.0 满足两项附属共同要求的 ≥ 1.3.0。另更新 Collective、CreativeCore、Rhino、Ponderer 和 Ponderer Lib。

**测试版风险**：Waystones Sable 2.0.0-SNAPSHOT 更换了船上传送点的存档格式，未找到直接读取旧快照的代码。内测世界未发现旧快照文件，有船上传送点的其他存档可能需要重新绑定。Rhino 2101.2.8 改动了脚本引擎，启动和服务端脚本加载通过，仍要实测道路补绘。Jade 15.11.0 修复了 Create 蓝图提示报错。Create: Bitterballen 1.0.4-terra7 是活动用 alpha，进度根节点已改名。其余三个 beta 是 Mellow、Snappy Blocks 和 Traveler's Lantern。

**暂缓两项**：[Sodium 0.8.15](https://modrinth.com/mod/AANobbMI/version/npJ9iftz) 要求 Iceberg ≥ 1.3.3、Veil ≥ 4.5.3。Iceberg 已满足要求，但 [Sable 2.0.6 内嵌的 Veil 4.3.2](https://github.com/ryanhcode/sable/issues/1709) 仍会阻止启动。[Sodium Extra 0.9.7](https://modrinth.com/mod/PtjYWJkn/version/EFEzBx1v) 只接受 Sodium 0.8.15，因此保留 Sodium 0.8.13 和 Extra 0.9.5。

## 首测清单

本次升级先测 **3、8、19**，确认重连、旧存档和物品结算正常。用可丢弃的物品测试。以下除注明已验证的部分外，均待实机确认。专服启停另按[服务器维护](#服务器维护)验收。

1. **卡顿**：沿曾卡顿的路线探索，比较首次生成和再次经过时的 `Can't keep up` 与看门狗报告。
2. **铁路**：核对[铁路配置](#infinite-railways)，同机、同种子分别用新旧单人 FTA 预设开图。首次规划应更快、卡顿不增加。检查车站、轨道、斜向石桥完整，初始列车能到相邻站。
3. **两人联测**：已有玩家重连，打开普通地图和藏宝图，两人均不掉线。在 Sable 移动结构上按权限使用 Waystones，重连后目标正确。核对星野牧歌背包、共享农场归属、酒馆旧家具和 Bitterballen 配方，无丢失或重复。探索奖励箱附近不触发看门狗。
4. **地图和配方**：Diorama 能新建并显示路点；REI 能查找并填入箱子配方。工作台展开配方书，悬停右侧「压缩盒」，提示跨过分类标签和绿色按钮时完整且只出现一次。收起后检查 REI 和背包提示，移开鼠标即消失。
    - 对照[已恢复的配方](#启动日志)，用 REI 核对三种帆和两种桶酿的材料。三种帆每次各产出两张，飞天茅台和獺祭用各自原料酿成，不产出占位物。
    - 加工页：用官网新版客户端进服、重连，对铁板按 `R` 应显示「冲压」和铁锭输入，再实际用动力冲压机压出铁板。抽查粉碎、混合搅拌和箱子配方填入。
    - 联机标签：进服和重连后各查一次不死图腾的 `curios:charm` 和铁板的两项标签，均应能展开。右键查图腾用途，应能看到深海头饰和图腾灌注台。若仍报错，按查询时间对照两端日志中的 `request_tags_c2s` 和 `request_tags_s2c`。
5. **客户端外观**：逐个启用资源包和光影，核对光影设置及提示中文、望远镜缩放和遮罩、`Z` 键、设置界面及 SelectiveBounds 边界。Punchy 搭配 Better Combat、Vintage Animations 和望远镜时动作不重叠、不错位。3D Skin Layers 不闪烁、不穿模。ItemPhysic 掉落物在甲板、水流、传送带旁表现正常，能随水流进入收集口。
6. **改键**：Controlling 和 Raw's Visual Keybinder 均能打开、搜索和改键。
7. **结构包**：单人 FTA 世界重开后，Towers Regular、Hopo Better Ruined Portals 和 Panda Temple 仍启用，三类结构均能 `/locate`。隔离服已通过共同加载、重启、退出及高塔和熊猫神殿定位，待查废弃传送门。
8. **死亡结算**：两人同测 Ghost 1.4.0、PlayerRevive 2.1.3、Curios 和 Quark 留存图腾。倒地获救不生成图腾，非 PvP 最终死亡只结算一次，饰品、背包和内容物不丢不重。再测[他人领取、连续死亡及 PvP 例外](#功能与资源重叠)。
9. **村庄选址和道路**：检查出生点附近村庄的陡坡和农田水流。关闭自动跳跃，从山路（−486，960）走到桥对岸（−481，1052），再从村道（−476，967）走到桥上（−481，987）。两条路线都应能双向步行，不用跳跃或垫方块。重进后检查路面、护栏和照明。
   - 沿北坡（−554，847）到（−557，864）、西坡（−560，872）到（−577，905）、东南铁路桥旁（−360，1151）到（−352，1166）双向步行。关闭自动跳跃应能走过接头，重进后不出现平行断头路，桥旁轨道应保持原样。
   - 在新单人世界和专服分别到出生点以外的村庄附近探索。遇到按区块边界截断的路，在附近等规划结束，不重登、不运行命令。核对缺口是否接通、存档重进是否保留、已改建的路段是否原样保留。若仍断路，记录坐标和 `countryroads:road_columns` 是缺失、为空还是已有道路记录。
10. **兼容性**：连续进出两个单人世界再重连专服。检查群系和区块交界、提灯、按钮音效、超大堆叠和多附魔书丢出捡起后的提示、Jade 和 Ponderer 界面。逐项复核[功能重叠](#功能与资源重叠)和[已装风险](#已装但有风险)。
    - 在隔离新世界验证普通水中、干燥海兔黏液块上和「岩浆爱好者」生效时的移动与跳跃。对照组移除至臻时也要移除依赖它的 Wanzi Compat。用机械动力装配带 Quark 座椅的结构，移动时乘客不脱座，拆卸后座椅仍能坐。
11. **女仆与交互**：女仆能跟随登离 Sable 飞行器，无闪退。凿子制作放大雕像不报 `invalid dist`。Liubai 在 Create 机器和烟花附近不缺块，Stronger Farmland 耕地踩踏不退化。验证 MoreMaidTask 和 Maid Function Extension，后者需先在 TLM 配置开启函数调用。
12. **单人世界**：按[单人开图](#单人开图)创建世界，检查岛屿、576 格高度、Moog's 结构和水下遗迹定位。退出重进无报错，再进内测服无注册表冲突。
    - **平地对照**：新旧预设同种子、同坐标选至少 20 块 32×32 平原或草原，排除树木和建筑，比较每块地最高与最低地面。落差中位数下降、深沟和洞口总数不增加，河岸和山脚无明显断层才通过。
13. **首次启动与升级**：新导入实例按[默认值](#按键和画面)核对语言、帧率、视场角、界面尺寸、两条线路、资源包顺序和两个不兼容包的启用状态。检查游泳、末影水晶、灯笼、药水、风弹动作。改视频设置和按键后原地升级，`options.txt` 应保留改动。
    - 分别开关药水包和风弹包，喝药水、蜂蜜瓶和不祥之瓶，手持并使用风弹。启用后模型应完整、动作连续，重载日志不再报对应的 `Invalid rotation`。
14. **Distant Horizons**：
    - 用含 Colorwheel 的客户端开关 Complementary Unbound 三次并切换维度，无 `DhApi$Delayed.configs` 报错，远景无大洞。FTA 实地对照 20 个点，至少 18 个高度误差不超过 4 格。
    - 两人游玩 2 小时，内存不持续上涨。全员退出后观察 30 分钟，DH 线程应在 5 分钟后低于 1 核，否则改 `generation.plan DISABLED`。
    - 飞行器在 256 格外仍可见。Chunky 和 DH 先后生成均不崩溃，BlueMap 不缺块，记录公开线路首次进服的远景加载耗时。
15. **女仆语音**：选择 `felyne_cat`，互动时应播放猫叫。`034a0f3` 版玩家已确认，当前版待复测。
16. **汉化**：联机前检查钠「使用球形迷雾」、Punchy「第三人称」、PackMenu 支持者页、Heracles「任务入门」、Quark「饲料槽」。单人检查 Hexalia 创造栏、配方标签及指南针的「草药师小屋」「国王城堡」，无英文回退、裸键或格式错误。服务器资源包设为「询问」，进服和重连均不提示旧汉化。复查上述文字及 `block.create_things_and_misc.card_reader_on` 在单人和联机中是否一致。
    - 简体中文下打开 MCG 指南，检查「寻找寒冰迷宫」、海盗船专题和贝壳号角条目。联网更新、重启后仍应显示中文。打开《翠绿魔典》，从仪式台跳到仪式木堆，检查配方图和贤能吊坠说明；书页不截字、不重叠，也没有失效链接。
17. **键位和整理**：预设 167 项已与本机核对。新实例实测[默认按键](#按键和画面)，含两个任务界面。单人、联机分别开单箱和双箱，整理按钮仅显示 Quark「整理容器」，点击和中键排序正常，中键在世界里仍能选取方块。
18. **材质**：Create Ultra 位于 Vanilla Ultra 上方，LabPBR 开、POM 关。同一时段和路线预热后分别开关两包，对比帧时间、显存和反光。检查铜外壳、工业铁窗、传动轴、运行中的飞行器、木板、石材、铜块和红石火把，纹理对齐，无缺图、闪烁或明显卡顿增加。
19. **Quark Oddities**：隔离服七项已开启，[背包和附魔台配方](#联机和玩法)已核对。单人和联机分别测试：
    - REI 查背包并合成，穿戴后多 27 格。放入普通物品，反复开关背包和饰品界面，重连后物品仍在，清空后能卸下。
    - 普通台和矩阵台分别完成附魔，材料只扣一次，矩阵台内的物品[读档后仍在](https://github.com/VazkiiMods/Quark/issues/5520)。
    - 用板条箱、铜管道和磁铁存取、输送和移动物品，数量不变。放置并交互小土豆，重连后仍在。按第 8 项测试图腾，离开区块再返回仍能取物。
