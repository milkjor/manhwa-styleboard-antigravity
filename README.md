# manhwa-styleboard-antigravity（反重力版本 · Antigravity Edition）

> **版本声明**：本仓库与 Skill 为 **反重力专版（Antigravity Edition）**，与 GPT Codex 版本完全独立隔离，内置完整实证检验的量化测量管线、三套已提纯的 Midjourney 15 图 `--p` 情绪板参数与「制作 + 无上下文独立盲审子代理（七维 ≥ 7.5 过线）」闭环 SOP。

将任意韩漫（Webtoon / Manhwa）或日系精细赛璐璐（Anime / Visual Novel CG）的美术风格拆解为客观视觉指标，构建纯净的 **Midjourney `--p`（Moodboard）情绪板**，并稳定产出商业级 **`9:16` 单人角色立绘** 与 **`16:9` 角色三视图 + 面部大特写设定卡**。

---

## 一键安装（支持 Antigravity / Claude Code / Universal Agents）

```bash
npx -y skills add milkjor/manhwa-styleboard-antigravity -g --all
```

或直接将 `skills/manhwa-styleboard-antigravity` 复制到本机 `~/.agents/skills/` 或 `~/.gemini/config/skills/` 目录即可自动发现。

---

## 解决的核心痛点

1. **告别眼估与原漫气泡污染**：内置 `measure_style.py` 与 `build_contact_sheet.py`，量化测量前景明度、饱和度、暖肤色温、线稿密度与硬边/喷枪渐变比，配合原生日语/韩语单人立绘检索准则，根除气泡框、粉框韩文乱码与欧美无描边矢量画污染。
2. **精准模型分流（实测防跑偏）**：
   - **韩系半厚涂油润喷枪风**（色线融合 + 暖蜜桃次表面柔化）→ 路由至 **`--v 8.2 --s 200`**；
   - **日系多层硬边赛璐璐 CG / 清爽高明度条漫** → 路由至 **`--niji 8 --s 220~250`**。
3. **挂 `--p` 极简减法 + 左三右一设定卡闭环**：遵循欧阳 M2 风格板减法原则与 `exact same` 跨视角服装闭环约束，彻底消除三视图「长袖变无袖、背面凭空长贝雷帽、切脚、鸡爪手」顽疾。
4. **独立盲审七维质检闭环**：制作 Agent 与零上下文盲审 Subagent 物理分离，7 维度单项全部 `≥ 7.5` 方准过线（内置标杆模板实测盲审均分 **`8.62 / 10`**，最高单项 **`9.07 / 10`**）。
5. **原创构图脱敏「色块洗图法」**：内置 `color_block_wash.py`，一键将参考构图抽象为纯色块光影底图，结合专属 `--p` 渲染 100% 原创高清成片。

---

## 内置已验证反重力专属 `--p` 短码速查

| 情绪板标识 | 美术风格定位 | 短码参数 | 推荐模型搭配 |
| :--- | :--- | :---: | :---: |
| `AGY-01-NOAH-UrbanGloss` | 韩系都市轻熟御姐 · 油润半厚涂赛璐璐 | `--p kf6xe7z` | `--v 8.2 --s 200` |
| `AGY-02-Anime-RefinedCel` | 日系高密度视觉小说 CG · 多层精细赛璐璐 | `--p lma9fn9` | `--niji 8 --s 220~250` |
| `AGY-03-QRQ-BrightWebtoon` | 韩系职场/恋爱喜剧 · 高明度清爽灵动条漫 | `--p kxdbi5i` | `--niji 8 --s 220~240` |

---

## 最短使用示例

在安装本 Skill 的 Agent 对话中直接输入：

```text
请调用 manhwa-styleboard-antigravity（反重力版），用韩系清爽职场条漫风（--p kxdbi5i）帮我设计一位戴细框眼镜的女性插画师角色，分别输出 9:16 全身定妆立绘与 16:9 三视图+面部特写设定卡提示词，并在生图后启动独立盲审子代理按七维 >=7.5 标准验收。
```

---

## 环境依赖

- Python 3.9+（仅依赖 `Pillow` 与 `numpy`：`pip install pillow numpy`）
- Midjourney Web（配合 `ego-browser` 自动化或手动粘贴提示词使用）
