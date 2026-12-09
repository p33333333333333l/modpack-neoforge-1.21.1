# NeoForge 1.21.1 休闲生活服

Minecraft **1.21.1** · NeoForge **21.1.268** · Java **21**。原版风格、多人休闲生活向的整合包。本文件只记录现行配装、决定和待办。

## 当前状态

截至 2026-12-09：

- **配装**：[锁定清单](pack.lock.json) 共 267 条：双端 184 条、仅客户端 60 条（含 7 个资源包、1 个光影包和 3 个数据包）、仅服务端 23 条。客户端 233 个 JAR 和 11 个包、内测服 207 个 JAR 都通过校验。
- **地形**：12-09 从 UltraTerraForged（UTG）换成 ReTerraForged: From the Ashes（FTA），新开了世界，见 [地形](#地形)。
- **登录**：正版验证，另加 Vouch 0.4.1 的本服独立密码。
- **未解决**：出生点半径 1,500 格已预生成，走出这片区域仍可能卡顿，见 [卡顿](#卡顿)。Infinite Railways 的铁路只铺好一小部分。还有一批功能没联机验收，见 [首测清单](#首测清单)。

## 安装

在 [Releases](https://github.com/p33333333333333l/modpack-neoforge-1.21.1/releases/tag/latest) 下载最新构建：

- **客户端**：`.mrpack` 用 Axolotl Launcher、Prism Launcher 等启动器导入，启动器会按清单下载全部模组。包里有 CurseForge 下载地址，只能导入启动器，不能上传到 Modrinth 网站。
- **服务端**：解压 ZIP，运行 `python3 -B install_server.py /path/to/server`。脚本安装 NeoForge、下载服务端模组并校验 SHA-256，再复制配置和地形数据包。已有文件默认不覆盖，加 `--force` 才覆盖；加 `--accept-eula` 才写入 EULA。具体步骤见 Release 说明。
- **Heracles 补丁版**：同一个 Release 里附有客户端用的 `heracles-neoforge-1.21.1-2.0.3-patch1.jar`，MIT 许可证全文写在 Release 说明里。导入 `.mrpack` 时会自动下载，不用手动放。原因见 [已知问题](#已知问题与补丁)。

客户端 `.mrpack` 带 7 个资源包、1 个光影包和 3 个数据包。首次启动时，Default Options 21.1.8 会套用整合包的默认设置：启用全部资源包，打开 Complementary Unbound 光影，写入基础视频设置，并在多人游戏列表里预置国内和海外服务器。基础视频设置在 `config/defaultoptions/options.txt`：中文，视场角 90（`fov:0.5`，游戏按 70 + 40×值换算），渲染距离和模拟距离都是 10（与服务器一致），画质「高品质」，帧率上限 120，开垂直同步，Mipmap 4 级（Pixlli 是 128x 材质），关自动跳跃、强制 Unicode 字体、Realms 通知和首次进多人的提示。服务器列表在 `config/defaultoptions/servers.dat`，含「丸子星（国内线路）」`mc.p3l.me` 和「丸子星（海外线路）」`mc-global.p3l.me`。这两个文件只在实例里还没有 `options.txt`、`servers.dat` 时复制，启动器若抢先生成了这两个文件，这部分就不生效。资源包写在 `config/defaultoptions-common.toml` 的 `defaultResourcePacks`，光影来自 `config/defaultoptions/extra/config/iris.properties`。资源包只应用一次，记录写在实例根目录的 `defaultoptions.journal.json`；光影文件只在实例里还没有 `config/iris.properties` 时复制。之后玩家改的设置不会被更新覆盖。从旧版本更新的实例也会应用一次资源包，但已有的光影设置不变。

默认启用顺序从下到上：模组自带的包（Collective 汉化、Critters and Companions、Lootr、Punchy 等）、机械动力附属汉化（垫底，只补缺的译名）、Pixlli、Modded Swords x Punchy!、Itemed arrows、Waystones 材质、I18n 汉化包、钠汉化、Explorer's Compass 结构汉化。最后这个包的格式号是旧版，游戏会标为不兼容，但它只含语言文件，能正常用。

| 包 | 版本 | 用途 |
|---|---|---|
| [Pixlli](https://modrinth.com/resourcepack/E8fGzGhh/version/kUrziPiM) | V58 2D Foliage，128x | 材质包，带光影用的法线和高光贴图 |
| [Itemed arrows](https://modrinth.com/resourcepack/7ZutAWfU/version/vz0L4dTc) | 2 | 射出的箭显示成物品图标的样子 |
| [Fresh Waystones](https://modrinth.com/resourcepack/BcyGAwlg/version/p9SyNNXU) | 3.4 | Waystones 外观 |
| [Modded Swords x Punchy!](https://modrinth.com/resourcepack/dJ0eaUH6/version/uAIEPgpB) | 1.5.2 | 模组剑的 Punchy 握持动作 |
| [Translations for Sodium](https://modrinth.com/resourcepack/yfDziwn1/version/TIpF6VOz) | v9.3.0 | Sodium 0.8.13 的 89 条英文键里覆盖 88 条 |
| [Explorer's Compass 结构汉化](https://modrinth.com/resourcepack/nphazg3u/version/Qhg472r3) | v3.3 | 探险家指南针里 152 个模组结构的中文名 |
| [机械动力附属汉化包](https://modrinth.com/resourcepack/b1AN6IrD/version/6IpPawOQ) | 2.0.1 | 给 Sable 等 6 个模组补 330 条中文 |
| [Complementary Unbound](https://modrinth.com/shader/R6NEzAwj/version/6R8q1g3h)（光影） | r5.10.1 | 需要 Iris |

| [Towers of the Wild: Reworked](https://modrinth.com/datapack/iqOgCgNa/version/ZX6y4Poc)（数据包） | 4.4.4 Regular | 野外高塔 |
| [Hopo Better Ruined Portals](https://modrinth.com/datapack/hIpLSyga/version/LPzbrvx2)（数据包） | 1.4.4b | 废弃传送门改版 |
| [Panda Temple](https://modrinth.com/datapack/z0qJSbtP/version/iH5FicSI)（数据包） | V1-1.21+ | 竹林熊猫神殿 |

3 个数据包放在实例根目录的 `datapacks/`，游戏不会自动加载。单人新建世界时，在「创建世界 → 更多 → 数据包」里把这些 ZIP 拖进去启用；已有世界只在新生成的区块里出现这些结构。服务器要放进世界目录的 `datapacks/`。12-09 在 FTA 地形的隔离测试服里加载 3 个包：启动和重启都正常退出，`locate` 能找到高塔和熊猫神殿，日志里没有这 3 个包的报错。

### 校验已有实例

在仓库根目录运行，把参数换成实例目录。脚本核对 `mods/` 下顶层 JAR 的文件名和 SHA-256；客户端还核对清单里的资源包、光影包和数据包是否存在、SHA-256 是否一致，不管其他自加的包。脚本不改动任何文件。

```sh
python3 -B verify_pack.py pack.lock.json client "$CLIENT_INSTANCE"
python3 -B verify_pack.py pack.lock.json server "$SERVER_INSTANCE"
```

## 构建与发布

- 推送到 `main` 且改了 `pack.lock.json`、`overrides/`、`licenses/`、`tools/` 或 `verify_pack.py` 时，GitHub Actions 重新构建并更新滚动的 `latest` Release。推送 `v*` 标签会生成对应版本的 Release，也可以手动触发。
- 本地构建用 `python3 -B tools/build_release.py`，产物在 `dist/`。
- Release 附件只有客户端 `.mrpack`、服务端 ZIP 和 Heracles 补丁版，说明写在 Release 正文里，其余模组都引用官方下载地址。Modrinth 条目核对了官方 SHA-1 和 SHA-512。CurseForge 不提供官方哈希，清单记录文件 ID、CDN 地址和下载样本的 SHA-512。
- Heracles 补丁版的下载地址指向 `latest` Release 里的那个文件，构建时从那里下载、校验后再上传回去。所以不要删除 `latest` Release；万一删了，要先手动把这个 JAR 传回 `latest`，构建才能通过。
- `overrides/client/` 和 `overrides/server/` 按实例根目录的相对路径放预置文件：客户端的 `config/fml.toml`（`earlyWindowControl=false`），服务端的 Infinite Railways、Millager 配置和 FTA 预设数据包。
- CurseForge 文件优先用 `edge.forgecdn.net`。Spice of Life: Carrot Edition 在 `mediafilez.forgecdn.net/files/7374/098/` 返回 403，`edge.forgecdn.net/files/7374/98/`（去掉文件 ID 后半段的前导零）可以下载。

## 服务器维护

- 改配装前先冷备世界和 Vouch 数据。
- rcon 平时关闭，需要时临时打开，用完关闭并重启。
- 启动成功的标准：到达 `Done`、进程存活、状态查询有响应、`stop` 后正常保存退出。数据加载阶段已有 `Unknown registry key` 一类 `ERROR`，不算启动失败。

## 地形

主世界用 ReTerraForged: From the Ashes（FTA）0.0.36，只装在服务端，客户端不用装。预设是 [fta-isles-v2](presets/reterraforged/fta-isles-v2.json)，世界高度 576（Y-64 到 Y511）。

- **预设只在世界第一次启动前生效**：把数据包 [reterraforged-preset-1.21.1.zip](overrides/server/world/datapacks/reterraforged-preset-1.21.1.zip) 放进世界的 `datapacks/`，`level-type` 保持 `minecraft:normal`。
- **首次启动慢**：新世界第一次启动到 `Done` 用了 494 秒，主要是 Country Roads 扫描道路时调用 FTA 的地形计算。之后重启约 6 秒。
- **Millager**：`command_post_scan_radius` 从 6 改为 2。它在主线程同步取区块，FTA 测试服上触发过 60 秒看门狗崩溃。

### 为什么换成 FTA

UTG 山地多，原版村庄建在坡上时农田的水会顺坡流下（[MC-140619](https://mojira.dev/MC-140619)），之前要靠 Improved Village Placement（IVP）把村庄限制在平地上。FTA 的维护者声明不把村庄等地表结构放在山上。12-08 用同一种子、同一套服务端模组并排测试，统计出生点周围半径 1,000 格：

| 指标 | UTG + IVP | FTA 默认预设，无 IVP |
|---|---|---|
| 新世界首次启动 | 57–60 s | 134 s，之后重启 3 s |
| `/locate` 针叶林村庄 | 7.3 s | 1.0 s |
| Infinite Railways 首次规划 | 超过 1 小时未完成 | 97 s，152 站 |
| 村庄、被淹的村庄 | 1、0 | 10、0 |

FTA 默认预设比 UTG 预设平缓得多，地形差异和模组差异混在一起，速度数据不能全算在模组上。

之后按“建筑要平地、探索要岛屿和高山”的要求调了岛屿预设。fta-isles-v2 相对 FTA 默认值：大陆尺度 3000 改为 2000，开启群岛（大小 330、密度 0.8），山地权重 7、垂直缩放 3.2，平原权重 3，雪线 Y300，出生点在大陆中心的平地上。同一范围内陆地占 71%，最高处 Y351，7 个村庄中 1 个在海边低地被淹（待进游戏确认）。

改世界高度要同步改生成好的文件：`dimension_type/overworld.json` 和 `noise_settings/overworld.json` 的高度，`density_function/overworld/depth.json` 的梯度终点，以及洞穴 `noodle.json`、`spaghetti_2d.json` 的上限。专服不能导出预设，要用客户端预设界面的 Export As Datapack。

## Infinite Railways

Create: Infinite Railways 0.3.1 和前置 Railways Untold 1.2.2 装在两端，满足它对 Create `[6.0.10,7)` 和 Railways Untold `[1.2.2,1.3)` 的要求。项目只有 Discord，没有公开 issue 区。服务端配置在 [overrides](overrides/server/config/infiniterailways-common.toml)：

| 选项 | 值 | 原因 |
|---|---|---|
| `precomputeRadius` | 8000 | 默认 30000 时首次扫描要好几个小时。 |
| `useMainLines` | false | 主干线按半径 30000 设计，缩到 8000 后一条都规划不出来。关闭后相邻车站直连。 |
| `maxConnectDist` | 4000 | 相邻车站直连的最远距离。 |
| `avoidStructures` | false | 开启后要逐个核对约 9 万个结构，预计 6 小时以上。 |

- 规划在后台线程运行，结果随停服存盘，重启不用重扫。
- `/railway build` 预建会卡主线程，用户决定不预建。轨道等玩家走到附近、区块加载时由模组自己铺。
- 0.3.1 缺两个斜向桥梁结构文件（`bridge/stone_deck_diag.nbt`、`stone_railing_diag.nbt`），斜向石桥可能缺桥面或栏杆。

## 卡顿

12-08 玩家进服时，主线程 3 分钟内停了 3 次，最长 52 秒。原因：

- 主线程在等新区块生成，服务器机器的 CPU 和内存又被同机其他进程占用。
- 有一次线程转储停在 Millager 0.7.7 的 `millager$findNearStructures`，它在主线程同步调用 `Level.getChunk`。

处理：12-09 无人在线时用 Chunky 预生成了出生点周围半径 1,500 格，共 35,721 个区块，用时 43 分钟。期间有 3 次 `Can't keep up`，最长落后 19 秒，都在预生成过程中。玩家在这片区域内不会再触发临场生成，进服后的表现见 [首测清单](#首测清单) 第 1 项。

客户端提示「Diorama 已恢复使用处理器绘制地图」与卡顿无关：Diorama 的 GPU 烘焙结果有细微色差，改用 CPU 画地图，只可能让客户端帧率略降。

## 选型与排除

- 沿用已定方案：地形 FTA，地图 Diorama 0.13.0，配方查看 REI 16.0.799，机械 Create 6.0.10，航空 Sable 2.0.6 及其附属。渲染用 Sodium 0.8.13、Iris 1.8.14-beta.1 和 Sodium Extra 0.9.5，三者的版本要求只在 Sodium 0.8.13 上重合。
- 优先从用户收藏中选装。端别、版本和前置以平台发行和 JAR 里的声明为准，问题查公开 issue 和发行说明。

### 选装取舍

| 项目 | 决定 | 依据 |
|---|---|---|
| 暮色森林、领地类模组 | 不装 | 用户决定。 |
| Do a Barrel Roll 3.8.2 | 12-08 移除 | 试用后发现鞘翅飞行更难操作。 |
| Slots Machine 1.1.8 | 12-08 移除 | 试玩后认为用处不大。 |
| Touhou Little Maid：BetterGap 1.3.3 | 12-09 移除 | 在服务器上按 G 打开女仆终端必定掉线：`OpenTerminalPacket` 用 `StreamCodec.unit` 编码，客户端每次新建对象又没写 `equals`，报 `Failed to encode packet 'serverbound/minecraft:custom_payload'`。1.3.3 是最新版，上游没有相关 issue，实机复现。用户决定删除。 |
| The Bumblezone 7.20.2 | 12-09 移除 | 用户决定。前置 Resourceful Lib 仍被 Enderman Overhaul、Golem Overhaul、Heracles 依赖，保留。 |
| UltraTerraForged 1.0.4、Improved Village Placement 1.2.0 | 12-09 移除 | 地形换成 FTA。Lithostitched 仍被 Abridged 和 More Fossils 依赖，保留。 |
| FTA 0.0.36（仅服务端） | 12-09 采用 | 见 [地形](#地形)。0.0.36 只改了河流水流（装 Streams Reflowing 才生效）和地形缓存内存上限，地形与 0.0.35 相同。 |
| FreeTerraForged 1.0.0 | 不装 | 2026-09-18 后没有稳定版，有未关闭的海岸断层 [#383](https://github.com/ETcodehome/FreeTerraForged/issues/383)、海洋替换 [#388](https://github.com/ETcodehome/FreeTerraForged/issues/388)、卡死 [#374](https://github.com/ETcodehome/FreeTerraForged/issues/374)。 |
| Terralith、Tectonic、Aero Islands | 不装 | 与地形模组同改主世界，没有兼容声明。 |
| Save My Shaky Network 1.4.5（双端） | 12-09 装上 | 拦截 Placebo、Aquamirae、Quark 的赞助者名单和更新检查请求，不影响正版验证、皮肤和连服。默认配置。1.4.4 配 Aquamirae 会崩（[#20](https://github.com/gizmo-ds/smsn-mod/issues/20)），1.4.5 已修。 |
| ProjectE / Botania / Storage Drawers 13.11.4 / Pixelmon 9.4.3 | 不装 | 依次因为：专服崩溃；没有 1.21.1 版；压实抽屉吞物品；NPC 战斗崩溃。 |
| RoadWeaver 2.3.2 | 不装 | 有专服崩溃报告，功能与 Country Roads 重复。 |
| Moog's Paths 1.2.0 | 移除 | 与 Country Roads 重复，路面和路灯不合原版风格。 |
| Distant Horizons 3.4.0 + Turbo 1.6.4 | 暂缓 | 有与 Chunky 不兼容、与 Sable 深度排序冲突、专服空载 CPU 偏高的报告。 |
| Touhou Little Maid: Spell 1.9.2 | 技术阻断 | 它的 coremod 改 Create 的 `AbstractContraptionEntity`，让 Sable 的 Mixin 注入失败，已复现。 |
| Separate Sable Render Distance 1.8.8 | 技术阻断 | 与 Immersive Aeronautics 1.1.4 的 `@Overwrite` 冲突，首次追踪实体时崩溃。 |
| Goety 3.2.3、Goety Owned Fix | 技术阻断 | Goety 的 TOML 含未展开的 `${neo_version_range}`，加载器无法解析。 |
| Better Combat Particle、Even Better Enchants | 技术阻断 | 只有 Fabric 版，或必需前置只有 Fabric 版。 |
| Colorwheel | 技术阻断 | 与 Create Deep Seas 需要的 `irisflw` 冲突。 |
| Better Trees 1.9.3 | 不装 | 与地形数据包有 14 个同名 `configured_feature`。 |
| Keep Some Inventory 2.0.1 | 不装 | 加载时强制 `keepInventory=true` 并改写死亡掉落。 |
| Mandala's GUI - Dark mode 2.1 | 12-09 不装 | 用户决定，已移出收藏。格式号 64 没写兼容范围，游戏标为不兼容；只改原版界面，模组界面仍是浅色。 |
| Pixlli Emiores V2 | 不装 | 覆盖 Pixlli 的 18 条矿石纹理。 |
| Explorer's Compass 结构汉化 v3.3（仅客户端） | 12-09 装上 | 探险家指南针开着 `translateStructureNames`，按 `structure.<命名空间>.<路径>` 查译名。内测服 247 个结构里它能翻译 152 个（Moog's、Formations、Explorify、Hopo、Aquamirae 等），现有语言包只翻了其中 1 个。 |
| Translations for Sodium v9.3.0（仅客户端） | 12-09 装上，替换钠汉化包 8.0 | Sodium 0.8.13 有 89 条英文键，它覆盖 88 条，钠汉化包 8.0 覆盖 73 条。钠汉化包已移出清单和收藏。 |
| 机械动力附属汉化包 2.0.1（仅客户端） | 12-09 装上，排在最下面 | 115 个命名空间里本包装了 9 个，能补 330 条现在缺的中文：Sable 119、Simulated Coasters 109、Aerophysics Gantry 44、Climbable Ropes 26、Create Bic Bit 21、Linear Bearing 11。它也带 Aeroworks、Sodium 等已有译名，放在下层才不会盖掉现有译名。没有源码仓库。 |
| Hopo Better Underwater Ruins 1.2.1b（仅服务端） | 12-09 装上 | 新增 4 组水下遗迹，并改写原版沉船：间距从 24/4 改成 35/26，生成范围扩到海洋、海滩和河流。内测服没有其他模组改这几个文件。12-09 FTA 隔离服（种子 731822617）对照测试：启动、重启都正常退出，没有新增 `ERROR`；`locate` 找到水下城市（722 格）、小遗迹（51 格）和化石（975 格），最近的沉船从 376 格变成 1,903 格。现有世界只在新生成的区块里出现。 |
| Better Chorus Trees 1.1.0.0（仅服务端） | 12-09 装上 | 只替换 `minecraft:blocks/chorus_flower` 战利品表，砍茎时紫颂花一起掉落。内测服没有其他模组改这张表，和 Hopo 水下遗迹一起过了 FTA 隔离服测试。 |
| Fresh Animations 1.11.2 + Extensions 1.10.2 | 12-09 不装 | 用户决定，已移出收藏。要加 EMF 3.3.16 和 ETF 7.2.9（仅客户端）。EMF 有两个和本包相关的未关闭问题：玩家站在 Sable 物理结构上进入视距时动作冻结（[#552](https://github.com/Traben-0/Entity_Model_Features/issues/552)，最新 Sable 仍复现，触发条件是 Player Extensions），Create 仓库管理员帽子错位（[#541](https://github.com/Traben-0/Entity_Model_Features/issues/541)）。 |
| 3D Skin Layers 1.11.4（仅客户端） | 12-09 装上 | 替代 Fresh Animations，让玩家皮肤外层立体化，不需要 EMF。3D Skin Layers 有一个和 Sable 相关的未关闭问题：Sable Ragdolls 布娃娃状态下外层显示异常（[#330](https://github.com/tr7zw/3d-Skin-Layers/issues/330)），本包没装玩家布娃娃，只装了女仆布娃娃。Sable 的多个崩溃报告里出现 3D Skin Layers，但都不是它引起的。 |
| Wavey Capes 1.11.3 | 12-09 移除 | 用户决定，已移出收藏。 |
| Default Options 21.1.8（仅客户端） | 12-09 加装 | 用户要求默认启用资源包和光影。YOSBR 没有 NeoForge 1.21.1 版本。21.1.7 起新增独立的 `defaultResourcePacks`，不依赖实例里是否已有 `options.txt`；这是为了绕开 Modrinth App 会预先生成 `options.txt` 的问题（[#100](https://github.com/TwelveIterations/DefaultOptions/issues/100)、[#101](https://github.com/TwelveIterations/DefaultOptions/issues/101)）。前置 Balm 要求 21.0.39 以上，现有 21.0.68 满足。注意：`defaultResourcePacks` 会替换整个启用列表，所以列表里也写了模组自带的包（lootr、punchy、fragmentum、moonlight），以后增减带资源包的模组要同步改这里。已加入收藏的 Neoforge 1.21.1 分组。 |
| Analog Audio 0.1.6（内嵌 AnalogLib 0.1.1、LampLib 0.1.0） | 12-09 移除 | 用户决定，双端都删了，已移出收藏。两个库只内嵌在它里面，没有其他模组依赖。删除前备份了内测服世界，重启后日志只记录这三个模组缺失。世界里已放下的 Analog Audio 方块和物品会消失。 |
| Create: Advanced Frequency Network 2.0.2、Touhou Maid: Steward 2.1.0 | 12-09 移除 | 用户决定，双端都删了，已移出收藏。删除前备份了内测服世界，重启后日志只记录这两个模组缺失，没有报错。世界里已放下的 AFN 方块和物品会消失。 |
| ItemPhysic 1.8.17（双端） | 12-09 装上 | 掉落物平躺在地上、按 3D 模型显示。1.8.17 的更新说明修了看 Sable 结构时的性能和日志问题，仓库只有 1 个未关闭 issue，与本包无关。前置 CreativeCore 2.13.57 已装（要求 2.13.48 以上）。默认配置会改掉落物在水里的漂流规则、让仙人掌不再销毁物品，会影响 Create 和农场的水流运物、仙人掌垃圾桶，所以服务端配置把 `vanillaFlowBehavior` 设为 `true`、`disableCactusDamage` 设为 `false`。拾取方式保持原版。 |
| 3D 资源包（Better Lanterns、Ray's 3D Rails / Ladders、3D Crops、Better 3D Beds 等） | 12-09 不装 | 都自带 16x 贴图，盖掉 Pixlli 的 128x 贴图和光影用的法线、高光贴图；3D Crops 用的是 1.21.4 的格式，Better 3D Beds 要 EMF。 |
| Fancy Block Particles Renewed 21.1.6.0 | 12-09 暂缓 | NeoForge 上有方块变黑（[#54](https://github.com/Hantonik/FancyBlockParticles/issues/54)）和渲染不安全导致崩溃（[#74](https://github.com/Hantonik/FancyBlockParticles/issues/74)）的未关闭报告，Sable 本身也改粒子。 |
| 3D Armor 0.9.4.2 | 不装 | beta 版，要 EMF。 |
| Create: Treadmill 1.17 | 不装 | 专服加载客户端类崩溃，[#11](https://github.com/gly091020/CreateTreadmill/issues/11) 未关闭。 |
| TLM Agent Tweaks 1.0.0-beta.1 | 不装 | 与已装的 maid_self_talk 重复，服务端会连 OpenAI 接口。 |
| Server Browser 1.4.2 | 不装 | 默认从第三方拉服务器列表，私服用不上。 |
| Configured Defaults 21.1.3 | 可选 | 本包 `defaultconfigs/` 里只有 biolith，装了基本没用。 |

### 已装但有风险

| 项目 | 待排除的风险 |
|---|---|
| Starfield Pastoral 0.6.3fix2 | 主线程在 `MutantBugLairService.ensureRewardChest` 同步取区块，旧测试触发过两次看门狗，[#19](https://github.com/ChangQingElysium/Starfield-Pastoral/issues/19) 未修。 |
| Satisfying Buttons 1.1.2 | [#7](https://github.com/nthxny/SatisfyingButtons/issues/7) 报告第二次进世界崩溃，已关闭但没注明修复版本。 |
| Spider Overhaul 0.1.0 | 声明 Minecraft `[1.21]`，能加载，内容待确认。 |
| More Fossils 3.0.1（仅服务端） | 注入世界生成，与 FTA 的兼容待确认。 |
| Village Spawn Point 6.1 | 有历史卡顿报告 [#3876](https://github.com/Serilum/.issue-tracker/issues/3876)。 |
| Sable: MaidRagdoll 2.3.3-beta-hotfix + RagdollLib 1.6-beta | 和 tlm_sablecompat 都改女仆实体，beta 两天三版。RagdollLib 的 Jade 插件在专服报一条加载客户端类的错误，不影响运行。 |
| Bigger Better Statue 1.0.0 | 引用客户端渲染类的 Mixin 放在通用段，专服放雕像时可能报 invalid dist。 |
| Liubai 1.0.3（仅客户端） | 剔除实体、方块实体和粒子渲染，要和 Create、Sodium、Iris 一起看画面。 |
| Punchy! 3.2b + Better Combat Punchy Fix 1.0.1（仅客户端） | 闭源，只在 Discord 收问题。待看与 Vintage Animations、Spyglass Improvements 同屏时手部动作是否冲突。 |

## 已知问题与补丁

- **Heracles 2.0.3**（任务模组，平台上叫 Odyssey Quests）：官方版客户端同步任务时在 `Heracles.getRegistryAccess` 抛空指针，进服后立即断开（[#292](https://github.com/terrarium-earth/Heracles/issues/292)）。上游已修（[0f71ee8](https://github.com/terrarium-earth/Heracles/commit/0f71ee807a8e6fd1189a90085b0ff13995dc99bb)），但还没发新版。客户端用补丁版，服务端用官方版。补丁版只替换了 `HeraclesNeoForgeClient.class`，内容对应 0f71ee8，其余文件与官方 2.0.3 相同。上游发新版后换回官方版。
- **Vouch 0.4.1**：在原版聊天框输入注册或登录命令时，客户端可能把含明文密码的命令存进本地历史。联测只用一次性密码，正式上线前再评估。
- **Vouch 0.4.1 Tab 列表**：开着 `ui.effects.hide_from_tab_list` 时，玩家登录前会从其他在线玩家的 Tab 列表里移除，登录后只发 `ADD_PLAYER`，没有发 `UPDATE_LISTED`，所以已在线的人按 Tab 看不到他，但游戏里能看到人。12-09 实机复现，原因见上游 `PreAuthManager.showInTabList`。服务端已把这一项改成 `false`，登录前的玩家仍由 `hide_from_others` 隐身。
- **IMBlocker 5.6.3**：5.6.2 在 NeoForge 1.21.1 上启动崩溃，5.6.3 已修（[#164](https://github.com/reserveword/IMBlocker/issues/164)）。Linux 下切换输入法的效果待确认。
- **Linux 客户端输入法**：启动脚本设置 `GTK_IM_MODULE=xim` 和 `XMODIFIERS=@im=ibus` 才能用 IBus 拼音。启动器升级后要复测。
- **客户端早期窗口卡住**：把 `earlyWindowControl` 设为 `false`，`.mrpack` 已预置。
- **Spyglass Improvements 1.5.7**：替换了 Just Zoom。只能用手持望远镜或按 `Z` 调用背包、腰带栏里的望远镜，支持滚轮调倍率。1.21.1 版停在 2024-08-16。有用户报告打开设置界面崩溃（[#57](https://github.com/juancarloscp52/spyglass-improvements/issues/57)、[#74](https://github.com/juancarloscp52/spyglass-improvements/issues/74)），崩了就直接改 `config/` 里的文件；连续观察一分钟后望远镜可能卡到副手（[#87](https://github.com/juancarloscp52/spyglass-improvements/issues/87)）。

### 暂不升级

- **Sodium 0.8.14**：要求 Iceberg 1.3.3 和 Veil 4.3.3 以上，否则拒绝启动。1.21.1 的 Iceberg 最新只到 1.3.2（[sodium#4017](https://github.com/CaffeineMC/sodium/issues/4017)），Sable 2.0.6 内嵌 Veil 4.3.2（[Sable#1709](https://github.com/ryanhcode/sable/issues/1709)）。
- **StardewCraft 0.7.0fix3**：内容大改，背包格位规则也变了，作者要求先备份世界。要先在世界副本上试。
- **Jade 15.11.0、Rhino 2101.2.8、Sodium Extra 0.9.6、Waystones Sable 2.0.0-SNAPSHOT**：新版都是 beta，现装的是正式版。

## 首测清单

以下还没实机验收。专服冒烟测试的通过条件：到达 `Done`，`stop` 后正常退出，各维度都保存，`level.dat` 非空，日志里没有新增 `ERROR` 或 `FATAL`。

1. **卡顿**：预生成后进服，在出生点半径 1,500 格内移动，不再出现 `Can't keep up` 或看门狗报告。
2. **铁路**：出生点附近的车站和轨道完整，斜向石桥不缺件，初始列车能开到相邻车站。
3. **两人联测**：Simple Voice Chat 互相能听到，Waystones 能传送且权限正确，保存后重连正常。
4. **地图和配方**：Diorama 能新建并显示路点；REI 能找到原版箱子配方，材料齐全时能填入工作台。
5. **客户端外观**：逐个启用资源包和 Complementary Unbound 光影；Spyglass Improvements 的缩放、遮罩、`Z` 键和设置界面；SelectiveBounds 的边界显示；Punchy 与 Better Combat、Vintage Animations、望远镜同用时动作不重复、不错位。3D Skin Layers 开着光影时不闪烁、不穿模；ItemPhysic 的掉落物在 Sable 飞行器甲板上、水流里和 Create 传送带旁表现正常，水流仍能把物品冲进收集口。
6. **改键界面**：Controlling 和 Raw's Visual Keybinder 都能打开、搜索和改键。
7. **数据包**：Towers Regular、Hopo Better Ruined Portals、Panda Temple 导入同一个 FTA 世界后都能启用，`/locate` 能找到结构，重开后仍启用。
8. **死亡流程**：Ghost 1.4.0 和 PlayerRevive 2.1.3 都监听 `LivingDeathEvent`。验证图腾和倒地的触发顺序、救援过程，死亡掉落只结算一次。
9. **村庄选址**：`/locate structure` 找出生点附近的村庄，确认没建在陡坡上、没被农田的水淹。
10. **[已装但有风险](#已装但有风险)** 表里各项。
11. **女仆和其他新装模组**：女仆在 Sable 物理结构上被推、坠落、死亡时布娃娃正常；用凿子做放大雕像，专服不报 invalid dist；Liubai 在 Create 机器和烟花附近画面不缺块；Stronger Farmland 的耕地被踩不退化；MoreMaidTask、Maid Function Extension 可用（后者要在 TLM 配置里开启函数调用）。
12. **默认资源包和光影**：在启动器里把新包导入成新实例，首次进入主菜单后，资源包页显示上述顺序且全部启用，视频设置里光影是 Complementary Unbound；日志有 `Loaded default options for resource-packs`，没有 `Could not apply default resource pack`；多人游戏列表里有丸子星的国内线路和海外线路，视场角是 90，视频设置的渲染距离是 10，语言是中文；手动关掉一个资源包后重启，不会被重新打开。
