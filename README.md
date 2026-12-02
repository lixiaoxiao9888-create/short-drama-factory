<img src="assets/banner-v6.0.svg" alt="Short-Drama Factory v6.0 · 抖音/红果爆款短剧工业化编剧超级系统" width="100%">

<p align="center">
<a href="#篇幅三档"><img src="https://img.shields.io/badge/version-v6.0-gold?style=for-the-badge" alt="version"></a>
<a href="#核心方法论"><img src="https://img.shields.io/badge/%E8%B5%9B%E9%81%93-48%E5%8F%8C%E8%BD%A8(%E5%9B%BD%E5%86%85%E7%B2%BE%E5%93%81%20%C3%97%20%E6%B5%B7%E5%A4%96%E4%BF%9D%E7%95%99)-ff69b4?style=for-the-badge" alt="genres"></a>
<a href="#核心方法论"><img src="https://img.shields.io/badge/%E5%90%88%E8%A7%84-2026--12%20%E4%B8%93%E9%A1%B9%E6%B2%BB%E7%90%86%E5%85%A8%E9%87%8F%E4%BA%BA%E5%AE%A1-8a2be2?style=for-the-badge" alt="compliance"></a>
<a href="#结构"><img src="https://img.shields.io/badge/%E6%9C%BA%E6%A3%80-E1~E27%20%2B%20E37~E43%20%2B%20S1~S8-2ea44f?style=for-the-badge" alt="validate"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=for-the-badge" alt="license"></a>
</p>

<h1 align="center">🎬 Short-Drama Factory v6.0</h1>
<p align="center"><b>抖音 / 红果 爆款短剧工业化编剧超级系统 · 纯剧本引擎（12.1 专项治理全量合规 · 50 赛道国内精品 × 海外双轨版）</b></p>

> **一句创意进，一部高过审、强留存的精品短剧剧本出。**
> **v6.0 全面对齐 2026-12-01 国家广播电视总局微短剧专项治理推进会八项举措与“微短剧精品创作传播计划”五个一批工程**：50 赛道实行**国内精品优先 / 国内去套路改造 / 海外保留｜国内限流**双轨分级，全量新增 **8 条政策扶持精品新赛道**；机检新增 **`E41~E43`**（同质片名低俗词、未成年人提级保护与反校霸、炫富旧套路扫描）并支持 `--market domestic|overseas`；全包采用**纯骨架零内置样章**设计，杜绝样章锚定对原创剧作的同质化干扰。
> **只产剧本层，不碰分镜 / 资产 / 视频制作。**

---

## 🏆 赞助商

感谢以下赞助商对本项目的支持：

| LOGO | 类型 | 赞助商名称 | 说明 | 网站 |
|---|---|---|---|---|
| <img src="assets/omniboard.jpg" width="120" alt="OmniBoard"> | 企业 | **OmniBoard** | 字字动画旗下专业漫剧创作画布工具，从剧本到发行变现全链路一站式，新手可用 H3 模型五分钱一秒 | [omniboard.tv/register?ref=GITHUBADD7DZ](https://omniboard.tv/register?ref=GITHUBADD7DZ) |
| <img src="assets/himadrama.png" width="120" alt="浮瑞万相AI"> | 企业 | **浮瑞万相AI** | 浮瑞万相AI旗下喜马抓马AI 视听全链路综合服务平台，HimaStudio 多模态AI 视听创作平台及线上OPC 社区 · 深度适配漫剧老李Skill | [himadrama.com](https://himadrama.com) |
| <img src="assets/dianzhong.png" width="120" alt="点众"> | 企业 | **点众** | 开放全IP 库，超创与公司自制权限相同，可看到典藏版、爆款剧、精品剧的IP | 点众开放IP 库 |
| （LOGO 占位） | — | **虚位以待** | 赞助位开放中——让你的产品出现在众多 AI 短剧创作者面前 | 联系我们 |

> 💡 **招商说明**：赞助位对模型渠道、算力平台、API 服务商及创作团队开放。合作请联系：邮箱 `lixiaoxiao9888@gmail.com` · 微信 `lisenlin998`

---

## v6.0 四大核心升级（2026-12-02）

1. **50 赛道国内精品 × 海外双轨分级（`references/genre-map.md`）**：
   - `🔴 海外保留｜国内限流`：保留战神龙王、万亿神豪、重生虐渣、闪婚霸总等传统高转化赛道供海外剧发行，国内项目禁止默认推荐；
   - `🟡 国内去套路改造`：剥离炫富、狗血、校霸与纯迷信旧壳，保留强情绪结构；
   - `🟢 国内精品优先`：全面强化平台优先鼓励的 **玄幻修仙、古代言情、新武侠、游戏/电竞冒险、正向男频**（正向宏大叙事、减少无脑爽文套路），并全量新增 **新武侠、游戏冒险 + 8 条政策扶持蓝海赛道**——**人间烟火/社区市井群像、职业写实/行业微光、实用科普/消费与医疗防坑、地方美食/城市文旅轻喜剧、中式科幻/硬核科技畅想、历史切片/经典名著新解、银发新生活/养老与代际和解、跨文化碰撞/讲好中国故事（出海双轨）**。
2. **12.1 专项治理全量合规与自动机检 `E41~E43`（`validate_episode.py`）**：
   - 新增 `--market domestic|overseas`（默认 `domestic` 国内专用）；
   - `E41`（WARN·国内）：片名/集名命中被严控的“霸总/龙王/神豪/重生/逆袭/甜宠/穿越”或低俗吸睛词告警；
   - `E42`（FAIL·全市场）：未成年人提级保护与反“校霸”/校园霸凌红线拦截；
   - `E43`（WARN·国内）：拜金炫富（武装直升机/九龙令/黑卡）与极端肢体羞辱（泔水桶/钻胯下）旧套路扫描。
3. **开篇钩子库换血 + 取消“看剧送现金”留存适配**：
   - `references/golden-3s-hook-library.md` 新增 **母型 7【现实烟火/职业突发反差型】**，旧式炫富钩子标为海外保留；
   - 适应年底取消“看剧送现金”，立项重心全面向 **30~60 集精品档与长档（150~195s）强故事留存** 倾斜。
4. **纯骨架零样章防干扰**：移除内置剧本样章目录，仅保留戏剧骨架、规则与自动化机检，避免固定桥段锚定导致创作同质化。

---

## 篇幅三档

| 档位 | 单集时长 | 正文体量 | 单集拍数 | 全剧集数档 |
|---|---|---|---|---|
| **标准档（默认）** | 90～120 秒 | 480～850 字 | 1 拍（内含 15s 四挡推进） | 30～60（精品主推） / 60 / 80 / 100 |
| **长档** | 150～195 秒 | 820～1400 字 | 双回合 + 中段小钩 | 30 / 40 / 50 |
| **漫剧档** | 60～90 秒 | 330～620 字 | 1 拍 | 60 / 80 / 100 |

---

## 核心方法论

- 🎯 **情绪契约单元链 × L1~L4 四级圈层**：单矛盾硬帽 20～30 集必闭环（长档 10～15 集），沿 `L1 内宅/基层 ➔ L2 行业/城际 ➔ L3 权贵/名流 ➔ L4 中枢/天下` 升维，绝不原地注水；
- ⚡ **第 1 集极速进场五步法 + 女频 A/B 双轨**：`0~3s` 视觉砸脸 ➔ 前 5 句挑明算盘 ➔ 半场必亮首张反制牌；
- 🛡️ **视听可拍性四门禁（`E37~E40`）+ 新政合规三门禁（`E41~E43`）**：不越界写分镜，同时守住可拍性与全量人审红线；
- 🔁 **长剧防崩与三态交付终检**：`rolling_checkpoint.py` 滚动状态包 + `final_qc.py`（`PASS(0)` / `BLOCKED(1)` / `INCOMPLETE(3)`）+ `extract_world_rules.py` 优化路径消歧 + `export_script_json.py` 结构化 JSON 导出。

---

## 交互模式（10 个）

`/立项大纲` · `/全剧大纲` · `/长档大纲 40集` · `/分集规划` · `/写剧本 第N集` · `/写长档 第N集` · `/剧本医生` · `/剧本优化` · `/极速短剧` · `/合规审核` · `/连写 N-M` · `/终检`

---

## 快速开始

```bash
# 命令按 Windows 写 python；macOS / Linux 用 python3

# 1. 一键跑完全套 6 个脚本引擎自检
python scripts/run_all_checks.py

# 2. 单集机检（默认 --market domestic 国内专用；海外剧加 --market overseas）
python scripts/validate_episode.py <单集剧本.md> --format standard --market domestic
python scripts/validate_episode.py <单集剧本.md> --format long --market overseas

# 3. 剧本优化起手式：从已有草稿自动反填世界规则卡（不反问用户）
python scripts/extract_world_rules.py <已有剧本.md或目录> -o world-rules.json

# 4. 批量连写每 5~10 集生成滚动状态包 & 交付前终检（PASS=0 / BLOCKED=1 / INCOMPLETE=3）
python scripts/rolling_checkpoint.py <剧本目录> --out rolling-state.md
python scripts/final_qc.py <剧本目录> --ledger <台账.md> --out 终检报告.md

# 5. 结构化 JSON 导出（对接下游分镜/平台）
python scripts/export_script_json.py <单集剧本.md> -o ep01.json
```

---

## 结构

```text
short-drama-factory/
├── .github/workflows/ci.yml             # GitHub Actions 自动全检 CI
├── .sosoclaw-market.json                # 技能市场元数据（v6.0）
├── SKILL.md                             # 入口：市场双轨 + 档位表 + 10 交互模式 + 按需挂载矩阵 + 12 红线 + 全文件索引
├── README.md                            # 项目总览 + 赞助商 + 快速开始
├── CHANGELOG.md                         # 完整版本演进日志（v3.0 ~ v6.0）
├── LICENSE                              # MIT License
├── assets/                              # Banner (v6.0) 与赞助商 LOGO
├── references/                          # 18 个权威参考库（50 双轨赛道 / 12.1 专项治理合规 / 七母型钩子 / 情绪流 / 工艺等）
├── templates/                           # 台账空表 + 单集标准/长档排版模板 + 一页式逻辑交接自检表
└── scripts/                             # 6 大自动化脚本 + 统一自检入口（E1~E27 + E37~E43 + S1~S8）
```

MIT License · 纯剧本层 · 国内精品专用 × 海外双轨兼容 · 面向红果 / 抖音与海外微短剧生态
