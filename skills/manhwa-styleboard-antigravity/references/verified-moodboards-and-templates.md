# 已通过三轮独立盲审认证的情绪板 `--p` 代码与万能模板库（反重力专版）

以下三套 Midjourney 15 图情绪板及配套提示词模板均经 `measure_style.py` 量化核验与无上下文独立盲审子代理三轮实测验收（**6/6 全员 `PASS`，42 项评分 100% ≥ 7.6，整体七维平均分 `8.62 / 10`**）。

## 1. 情绪板与最优模型路由表

| 情绪板标识（反重力专版） | 美术谱系定位 | 7位短码 | 等价完整参数 | 实测最佳模型 | 盲审通过均分 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`AGY-01-NOAH-UrbanGloss`** | 韩系都市轻熟御姐 · 油润半厚涂赛璐璐 | `--p kf6xe7z` | `--profile m7537168002714974517` | `--v 8.2 --s 200` | `8.53` (9:16) / `8.23` (16:9) |
| **`AGY-02-Anime-RefinedCel`** | 日系高密度商业视觉小说 CG · 多层精细赛璐璐 | `--p lma9fn9` | `--profile m7537170869886138817` | `--niji 8 --s 220~250` | `8.67` (9:16) / `9.07` (16:9) |
| **`AGY-03-QRQ-BrightWebtoon`** | 韩系现代职场/恋爱喜剧 · 高明度清爽灵动条漫 | `--p kxdbi5i` | `--profile m7537171346316077675` | `--niji 8 --s 220~240` | `8.50` (9:16) / `8.74` (16:9) |

---

## 2. 开箱即用万能提示词模板（只换角色发型与有彩色穿搭即可）

### A. 韩系都市轻熟御姐半厚涂（`--v 8.2` + `--p kf6xe7z`）
- **`9:16` 单人立绘**：
  ```text
  2D Korean webtoon character illustration, wide full-length head-to-toe fashion portrait on clean solid warm off-white studio background with generous empty margin above head crown and below heels, elegant Korean young woman with [发型发色, e.g. long silky dark chestnut wavy hair], warm peach skin blush and glossy tinted lips, wearing [有彩色高雅穿搭, e.g. a rich burgundy long-sleeve silk collared blouse tucked into a warm camel high-waisted midi pencil skirt and camel pointed-toe heels], bare legs, graceful relaxed five-fingered hands clearly visible, complete high-heel shoes fully visible --ar 9:16 --v 8.2 --s 200 --p kf6xe7z --no text, typography, speech bubble, watermark, stockings, cropped feet, cast shadow
  ```
- **`16:9` 三视图 + 面部大特写设定卡**：
  ```text
  2D character turnaround reference sheet on pure solid light warm-gray background, on the left three full-length head-to-toe standing views side by side (front view, side profile view, back view) with complete heels visible and generous margin top and bottom, on the right one single large close-up face and shoulders portrait, elegant East Asian young woman with [发型发色] and glossy lips wearing the exact same [长袖有彩色上衣与下装] with bare legs in every view --ar 16:9 --v 8.2 --s 200 --p kf6xe7z --no text, typography, labels, speech bubble, watermark, cast shadow, wall shadow, sleeveless, bare shoulders, handbag, hat, cropped feet
  ```

### B. 日系高密度精细赛璐璐 CG（`--niji 8` + `--p lma9fn9`）
- **`9:16` 单人立绘**：
  ```text
  full-length head-to-toe Japanese visual novel character standing sprite on pure solid white background with generous white margin above head crown and below shoes, young girl with [发型发色] featuring pronounced dual-layer anime halo hair highlights, clear [瞳色] gradient eyes and rosy oval cheek blush, wearing [明亮有彩色学院/轻礼装穿搭], white knee socks and brown loafers completely visible, natural relaxed five-fingered hands --ar 9:16 --niji 8 --s 250 --p lma9fn9 --no text, Japanese text, speech bubble, watermark, cropped feet, hat
  ```
- **`16:9` 三视图 + 面部大特写设定卡（9.07 分标杆结构）**：
  ```text
  clean anime character turnaround reference sheet on pure solid white background, on the left three full-length head-to-toe standing views evenly spaced (front view, side profile view, back view) with complete shoes visible and white margin top and bottom, on the right one single large close-up facial expression bust portrait, young girl with [对称高辨识发型发色] featuring pronounced dual-layer anime halo hair highlight and rosy cheek blush, wearing the exact same [长袖明亮有彩色服装与鞋袜] in every view --ar 16:9 --niji 8 --s 220 --p lma9fn9 --no text, Japanese text, typography, labels, callout boxes, hat, beret, sleeveless, extra heads, comic panel, watermark, cropped feet
  ```

### C. 韩系高明度清爽灵动条漫（`--niji 8` + `--p kxdbi5i`）
- **`9:16` 单人立绘**：
  ```text
  wide zoomed-out full-body standing character portrait centered on pure solid off-white background with generous empty white margin space above hair crown and below sneakers, complete head-to-toe view, lively young East Asian woman with [发型发色], bright expressive smiling eyes and rosy blush, wearing [清爽有彩色职场/都市日常穿搭, e.g. a clean white high crew-neck t-shirt tucked into light blue slim denim jeans under a coral-peach rolled-sleeve casual blazer], white chunky sneakers fully visible, one hand resting confidently on hip and the other hand lightly holding blazer lapel --ar 9:16 --niji 8 --s 230 --p kxdbi5i --no cropped head, cropped ponytail, cropped feet, black border, frame line, comic panel, text, Hangul, watermark, cleavage, deformed hands
  ```
- **`16:9` 三视图 + 面部大特写设定卡**：
  ```text
  clean 2D character turnaround reference sheet on pure solid off-white background, on the left three full-length head-to-toe standing views evenly spaced (front view, side profile view, back view) with complete white sneakers visible and generous margin top and bottom, on the right one single large expressive smiling close-up bust portrait, lively young East Asian woman with [发型发色] wearing the exact same [具体有彩色外套+塞腰圆领内搭+下装] in every view --ar 16:9 --niji 8 --s 220 --p kxdbi5i --no text, Hangul, Korean, letters, typography, labels, callout boxes, pink boxes, badge, comic panel, inset, speech bubble, watermark, cast shadow, hat, sleeveless, cropped feet
  ```
