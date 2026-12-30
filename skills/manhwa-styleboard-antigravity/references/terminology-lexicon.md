# L2 漫画/条漫角色美术专业原语词典（Terminology Lexicon · 反重力专版）

> **用途**：破除大模型“只写 anime style / manhwa style 导致泛化 AI 味”的惯性。在**无 `--p` 种子生图/筛图阶段**用精确科班原语锁定美术参数；在**挂 `--p` 极简出图阶段**仅保留【构图与角色结构原语】。

## 一、 线稿与轮廓原语（Lineart & Ink）

| 中文专业术语 | 英文激活原语 | 物理/视觉作用（一句话解释） | 适用谱系 |
| :--- | :--- | :--- | :---: |
| **色线融合（色トレス）** | `color-traced delicate lineart, warm brown inner lines` | 皮肤与发丝内侧线稿随固有色染成暖棕/酒红，消除死黑割裂感，令肤质更柔嫩通透 | 谱系 A / B |
| **G笔压感闭塞线** | `variable-weight crisp anime ink lineart, subtle line occlusion` | 在衣褶交汇与发丝重叠根部微加粗形成闭塞暗点，增强纯 2D 平面的体积层次 | 谱系 B |
| **等宽利落数码勾线** | `clean uniform digital ink linework, crisp structural contours` | 线条粗细均匀流畅，极其清晰地交代领口、袖口、配饰折角等游戏原画级结构 | 谱系 C |

## 二、 上色、阴影与皮肤光影原语（Shading & SSS）

| 中文专业术语 | 英文激活原语 | 物理/视觉作用（一句话解释） | 适用谱系 |
| :--- | :--- | :--- | :---: |
| **半厚涂油润喷枪过渡** | `soft cel-shading with smooth warm peach airbrush transitions` | 在二分硬阴影边缘晕开一层暖蜜桃色次表面散射（SSS），营造韩漫御姐皮肤水润光泽 | 谱系 A |
| **多层硬边赛璐璐分色** | `multi-layer crisp cel shading, distinct 1st and 2nd shadow shapes` | 不用模糊涂抹，直接以干净利落的几何色块切出底色、一影与深二影，画面极度清脆 | 谱系 B |
| **高调明快环境反弹光** | `high-key bright webtoon cel shading, soft lavender ambient bounce light` | 整体拉高受光明度，暗部注入清爽的浅紫/暖粉环境反光，彻底告别脏暗油腻感 | 谱系 C |
| **后期撮影逆光弥散** | `subtle anime compositing rim light, soft bloom on hair edges` | 模拟日本商业动画后期“撮影（Satsuei）”工序的边缘空气感辉光 | 谱系 B / C |

## 三、 发丝与五官高光原语（Hair & Facial Specular）

| 中文专业术语 | 英文激活原语 | 物理/视觉作用（一句话解释） | 适用谱系 |
| :--- | :--- | :--- | :---: |
| **丝绸线性高光带** | `silky grouped hair strands with sharp linear specular sheen` | 沿长卷发曲率走出的细长丝缎反光，凸显都市成熟女性发质高级感 | 谱系 A |
| **双层天使环锯齿高光** | `dual-tone anime hair halo highlight, translucent hair tips` | 横跨头顶弧线的日系标志性锯齿高光环配合发梢透光渐变 | 谱系 B |
| **水润唇釉与关节微红** | `glossy tinted lips with pinpoint specular highlight, subtle blush` | 用单点高白反光与暖粉红晕提升面部近景特写的生动呼吸感 | 谱系 A / C |

## 四、 角色设定图与画幅排版原语（Layout & Sheet Tokens）

> **注**：以下结构排版原语在**挂载 `--p` 情绪板后依然保留**（它们控制构图排版，不干扰 `--p` 的画风色彩权重）：

- **`9:16` 单人全身立绘**：
  `full-body standing character portrait, head-to-toe visible, clean plain studio background --ar 9:16`
- **`9:16` 单人七分身/半身立绘**：
  `medium full shot character portrait, expressive pose, clean minimal background --ar 9:16`
- **`16:9` 商业三视图 + 面部特写设定卡**：
  `character design reference sheet, full-body turnaround showing front view, side view, and back view on the left, large close-up facial expression portrait on the right, consistent outfit, flat neutral light gray background --ar 16:9 --no text, speech bubble, comic panels, watermark`
