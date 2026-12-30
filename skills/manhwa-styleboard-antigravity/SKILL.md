---
name: manhwa-styleboard-antigravity
description: >-
  【反重力专版 · Antigravity Edition】漫画与条漫（韩漫/日漫）美术风格量化拆解、Midjourney 专属 --p 情绪板提炼及 9:16 单人立绘 / 16:9 三视图+特写角色设定卡闭环生成 Skill。Use when 用户要求复刻或提炼特定漫画画风、在 Midjourney 建立独立情绪板提取 P 值、或制作统一画风的 9:16 角色立绘与 16:9 角色三视图设定表时使用；不用于直接抓取受版权或成人限制的原漫章节。
metadata:
  edition: "antigravity"
  version: "1.0.0"
---

# Manhwa & Anime Styleboard Director（反重力专版 · Antigravity Edition）

本 Skill 用于将任意目标漫画/条漫的美术语言（人物骨相比例、线稿质感、赛璐璐/半厚涂光影与色彩配比）提炼为可复用的 **Midjourney 专属 `--p`（`--profile`）情绪板与角色设定资产管线**。

## 0. 进场必读与分层架构（「3 + 1」渐进式调用）

1. **进场先读独立审美与质检红线页（+1 层）**：动手采集样本、编写提示词或派发盲审前，先读取 [references/aesthetic-preferences.md](./references/aesthetic-preferences.md)，以客观挑错和量化测量为准绳，杜绝空洞赞美。
2. **按需查阅专业美术原语词典（L2 层）**：需要用科班术语激活特定线稿、皮肤次表面散射或发丝高光形态时，查阅 [references/terminology-lexicon.md](./references/terminology-lexicon.md)。
3. **直接复用已通过盲审认证的 `--p` 短码与万能模板（L3 层）**：若目标属于「韩系都市轻熟半厚涂」「日系高密度多层赛璐璐 CG」或「韩系高明度灵动职场/恋爱条漫」三大高频谱系，可直接查阅 [references/verified-moodboards-and-templates.md](./references/verified-moodboards-and-templates.md) 开箱即用。

---

## 核心六步闭环 SOP

### 第 1 步：建立量化《单一规格书》（`STYLE_SPEC.md`）
在项目根目录维护唯一一份 `STYLE_SPEC.md`，明确记录目标画风的五项物理维度与测量目标区间：
- **人物骨相与头身比**：东亚 2D 漫画五官结构，7~7.5 头身（日系/青春条漫）或 7.8~8.2 头身（都市轻熟韩漫）；
- **线稿特征**：色线融合暖棕细线 / G 笔压感闭塞线 / 游戏原画级等宽干净数码线；
- **光影与硬边/喷枪比（`cel_to_airbrush_ratio`）**：区分油润喷枪半厚涂（实测纯底设定约 `0.15 ~ 0.66`）与干脆多层赛璐璐色块（纯底设定约 `0.50 ~ 0.92`）；
- **色彩明度与有彩色饱和度（`fg_value_mean` & `fg_saturation_mean`）**：确保主体服饰包含高雅有彩色锚点（饱和度均值稳定在 `0.16 ~ 0.48`）。

### 第 2 步：原生语种纯净单人样本采集与联络表筛图
1. **原生语种检索准则**：在 Pinterest 等图库采集情绪板种子图时，按画风原产地使用原生语种精准命中单人干净立绘：
   - **日系精细赛璐璐**：使用日语 `アニメ塗り 立ち絵 キャラクターデザイン`（避免英文 `clean cel shading` 混入欧美扁平无描边矢量画）；
   - **韩系全彩条漫**：使用韩语 `웹툰 여자 캐릭터 스탠딩 일러스트` 或 `웹툰 캐릭터 시트 일러스트`（避免双人影视海报与封面大字干扰）；
   - 若用户提供本地参考图且需原创构图脱敏，运行 `python scripts/color_block_wash.py -i <输入图> -o <色块图.png>` 抽离为纯色块光影底图，再配合 `--p` 重新渲染。
2. **量化测量与编号联络表初筛**：
   ```bash
   python scripts/measure_style.py <候选图目录> --out metrics/candidates.json
   python scripts/build_contact_sheet.py --folder <候选图目录> --metrics metrics/candidates.json --out metrics/contact_sheet.jpg
   ```
   读取 `contact_sheet.jpg` 逐格目检，精选 **15 张**无对话框气泡、无平台水印、无 3D 写实偏置且画风高度聚焦的单人立绘/半身/特写图。

### 第 3 步：构建独立命名 Midjourney Moodboard 提取 `--p` 值
1. 在浏览器独立任务空间中打开 `https://www.midjourney.com/moodboards`，新建并显式命名为 `AGY-<编号>-<画风英文标识>`（与其他并行任务物理隔离）。
2. 上传精选的 15 张纯净样本图，复制完整的 `--profile m<ID>` 代码；首次出图后同步记录任务卡生成的 7 位短码 `--p <短码>`。

### 第 4 步：分谱系模型路由与「挂 `--p` 提示词减法」生图
挂载 `--p` 情绪板后，**生图提示词保持精炼结构化**（仅写明景别留白、角色外貌、有彩色穿搭、稳定手部动作与纯净背景，不堆砌冗余画风形容词以免削弱 `--p` 权重）：

1. **模型分流准则**：
   - **韩系半厚涂油润喷枪风（色线融合 + 柔和肤质过渡）**：路由至 **`--v 8.2 --s 200`**；
   - **日系多层硬边赛璐璐 CG / 清爽高明度韩漫条漫**：路由至 **`--niji 8 --s 220~250`**。
2. **双标准画幅排版契约**：
   - **`9:16` 单人定妆立绘**：显式声明头顶与鞋底留白（`wide full-length head-to-toe standing portrait on clean solid studio background with generous empty margin above head and below shoes, complete shoes fully visible`），手部采用有明确支撑的稳定姿态（如一手叉腰、一手轻扶西装驳领），并配置有彩色主服饰；
   - **`16:9` 商业三视图 + 面部大特写设定卡**：采用「左三右一 + 单一服装闭环」句式（`on the left three full-length head-to-toe standing views evenly spaced (front view, side profile view, back view) with complete shoes visible and margin top and bottom, on the right one single large close-up facial expression bust portrait, wearing the exact same [长袖/七分袖具体有彩色服饰] in every view`）。挂载韩漫 `--p` 出设定卡时，正文中不写国籍标签词或胸牌工牌词，并在 `--no` 中排除 `text, Hangul, Japanese text, labels, callout boxes, comic panel, inset, cast shadow, hat, beret, sleeveless, cropped feet`。

### 第 5 步：无上下文独立盲审 Subagent 七维打分闭环
每次生成候选成片后，先运行 `scripts/measure_style.py` 核验客观数值，再派发**全新的、不包含任何制作过程上下文的独立盲审子代理**，仅向其传入「成片路径 + `STYLE_SPEC.md` + `aesthetic-preferences.md` + 测量 JSON」，按以下七个维度打分（**0~10 分，7 个单项全部 ≥ 7.5 分方可判定 `PASS`**）：
- `D1` 风格还原度 ｜ `D2` 上色与光影质感 ｜ `D3` 人物造型与神韵比例 ｜ `D4` 画幅与构图留白规范 ｜ `D5` 服饰细节与跨视角一致性 ｜ `D6` 画面纯净度与手部解剖完成度 ｜ `D7` 客观测量指标吻合度。

### 第 6 步：外科手术式单点精修与规格书回写
- **锁死已过线资产**：已获 `PASS` 的成片立即归档锁定，不重复重抽；
- **单点外科手术**：仅针对 `< 7.5` 的未过线图片，按盲审员指出的具体视觉证据原地微调对应结构词或负向词进行下一轮迭代，直至全员 7 项 ≥ 7.5 分；
- **实测校准回写**：将每轮发现的模型特性与实测数值边界增量回写至项目 `STYLE_SPEC.md`。
