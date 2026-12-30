# manhwa-styleboard-antigravity（反重力公开版 · Antigravity Edition v1.0.0）

[![Edition](https://img.shields.io/badge/Edition-Antigravity_%E5%8F%8D%E9%87%8D%E5%8A%9B%E4%B8%93%E7%89%88-7c5cff)](https://github.com/milkjor/manhwa-styleboard-antigravity)
[![Release](https://img.shields.io/badge/Release-v1.0.0_Public-2dd4bf)](https://github.com/milkjor/manhwa-styleboard-antigravity/releases/tag/v1.0.0)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

> **公开版声明**：本仓库为 **反重力公开版（Antigravity Edition · Public Release）**，与 GPT Codex 版本完全独立区分。任何人均可通过下方 `npx` 命令一键安装本 Skill，并在 Midjourney 中直接调用本仓库提纯验证的三套公开 `--p` 情绪板短码。

将任意韩漫（Webtoon / Manhwa）或日系精细赛璐璐（Anime / Visual Novel CG）的美术风格拆解为客观视觉指标，构建纯净的 **Midjourney `--p`（Moodboard）情绪板**，并稳定产出商业级 **`9:16` 单人角色立绘** 与 **`16:9` 角色三视图 + 面部大特写设定卡**。

---

## 一键安装（公开版 · 支持 Antigravity / Claude Code / Universal Agents）

```bash
npx -y skills add milkjor/manhwa-styleboard-antigravity -g --all
```

或下载 [Releases v1.0.0](https://github.com/milkjor/manhwa-styleboard-antigravity/releases/tag/v1.0.0) 源码包，将 `skills/manhwa-styleboard-antigravity` 复制到本机 `~/.agents/skills/` 或 `~/.gemini/config/skills/` 目录即可自动加载。

---

## 三套公开 `--p` 情绪板与三轮独立盲审认证成片预览（6/6 PASS · 均分 8.62/10）

> 任何 Midjourney 用户均可直接在提示词末尾粘贴以下 `--p` 短码复刻对应画风：

### 1. `AGY-01-NOAH-UrbanGloss` —— 韩系都市轻熟御姐 · 油润半厚涂赛璐璐
- **公开短码**：`--p kf6xe7z` ｜ **最佳模型配比**：`--v 8.2 --s 200`
- **美术特征**：极细暖棕「色线融合」、暖蜜桃次表面喷枪柔肤、水光唇釉、丝绸感线性长发高光。

| `9:16` 单人定妆立绘（盲审 `8.53` PASS） | `16:9` 商业三视图 + 大特写设定卡（盲审 `8.23` PASS） |
| :---: | :---: |
| <img src="./docs/showcase/01_NOAH_9x16.jpg" width="240" /> | <img src="./docs/showcase/01_NOAH_16x9.jpg" width="560" /> |

### 2. `AGY-02-Anime-RefinedCel` —— 日系高密度商业视觉小说 CG · 多层精细赛璐璐
- **公开短码**：`--p lma9fn9` ｜ **最佳模型配比**：`--niji 8 --s 220~250`
- **美术特征**：G 笔压感勾线、底色+一影+二影干脆硬边分色、标志性**双层锯齿天使环发丝高光**。

| `9:16` 单人全身立绘（盲审 `8.67` PASS） | `16:9` 商业三视图 + 大特写设定卡（盲审 `9.07` 全场最高标杆） |
| :---: | :---: |
| <img src="./docs/showcase/02_Anime_9x16.jpg" width="240" /> | <img src="./docs/showcase/02_Anime_16x9.jpg" width="560" /> |

### 3. `AGY-03-QRQ-BrightWebtoon` —— 韩系现代职场/恋爱喜剧 · 高明度清爽灵动条漫
- **公开短码**：`--p kxdbi5i` ｜ **最佳模型配比**：`--niji 8 --s 220~240`
- **美术特征**：游戏原画级干净等宽数码勾线、高调明快通透分色、极具亲和力的鲜活表情与扎实穿搭结构。

| `9:16` 单人全身立绘（盲审 `8.50` PASS） | `16:9` 商业三视图 + 大特写设定卡（盲审 `8.74` PASS） |
| :---: | :---: |
| <img src="./docs/showcase/03_QRQ_9x16.jpg" width="240" /> | <img src="./docs/showcase/03_QRQ_16x9.jpg" width="560" /> |

---

## 核心工程方法论

1. **测量驱动，告别眼估**：内置 `measure_style.py` 与 `build_contact_sheet.py`，量化测量前景明度、有彩色饱和度、暖肤色温、线稿密度与硬边/喷枪比，配合原生日语（`アニメ塗り 立ち絵 キャラクターデザイン`）/ 韩语（`웹툰 여자 캐릭터 스탠딩 일러스트`）单人立绘检索准则，剔除气泡框与欧美扁平矢量污染。
2. **挂 `--p` 提示词减法 + 左三右一设定卡闭环**：挂载 15 图 `--p` 后只写角色造型、有彩色穿搭与版式结构词，通过 `wearing the exact same ... in every view` 与除伪字负向词根除跨视角无袖突变、背面多帽、韩文粉框乱码。
3. **无上下文独立盲审七维质检**：制作 Agent 与零上下文盲审 Subagent 物理分离，7 个维度单项全部 `≥ 7.5` 方可封板，未过线图仅做外科手术单点精修。
4. **原创构图脱敏「色块洗图法」**：内置 `color_block_wash.py`，一键将参考构图洗成纯大色块底图，配合专属 `--p` 渲染 100% 原创成片。

---

## 最短使用示例

```text
请调用 manhwa-styleboard-antigravity（反重力版），用韩系清爽职场条漫风（--p kxdbi5i）帮我设计一位戴细框眼镜的女性插画师角色，分别输出 9:16 全身定妆立绘与 16:9 三视图+面部特写设定卡提示词，并在生图后启动独立盲审子代理按七维 >=7.5 标准验收。
```

## 环境依赖与开源协议

- Python 3.9+（`pip install pillow numpy`）
- Midjourney Web（手动粘贴提示词或配合 `ego-browser` 自动化调用）
- [MIT License](./LICENSE)
