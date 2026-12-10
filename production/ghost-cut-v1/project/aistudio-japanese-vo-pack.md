# Google AI Studio 日语旁白配音包（神崎凛 · 2038 叙事独白）

> **用途**：直接复制到 **Google AI Studio → Generate Speech (Gemini 2.5 Pro/Flash TTS)** 一次性生成全部 **13 段画外旁白 VO**（`L01`–`L03`, `L05`–`L06`, `L09`–`L10`, `L12`–`L15`, `L17`–`L18`）。
> **注意**：4 镜实景同步对白/军令（`G07`/`G12`/`G13`/`G27`）与 `G20` 新闻广播已由 Flow 原生生成验收通过，**不包含在下述旁白文本中**，切勿混录。

---

## 一、推荐音色（Google AI Studio Voice）
- **首选**：`Kore`（冷静沉稳女中低音，最贴合 `G13`/`G27` 实景女声）
- **备选**：`Autonoe`（成熟克制、略带低沉叙事质感）或 `Despina`（偏清冷细腻）
- **单人模式**：选择 **Single-speaker audio**（不要选 Multi-speaker）。

---

## 二、Style Instructions（直接整段复制到 AI Studio 的 Style instructions 框）

```text
Speak in native Japanese as a 32-year-old Japanese female military commander (Sakura Ando / Hikari Mitsushima cinematic realism — low-pitched alto, calm, austere, intimately close-mic, understated emotional restraint). Absolutely NO anime voice acting, NO dramatic shouting, NO cheerful cadence, NO robotic stiffness. Keep a slow, measured theatrical film-trailer pace with quiet natural breaths, slightly dropping pitch at sentence endings. Pause cleanly for about 2.5 full seconds of complete silence between every numbered paragraph so each line can be cleanly sliced in post-production. Subtle emotional arc: cold clinical detachment on lines 1-3; fragile restrained warmth and nostalgia on lines 4-5; grim ironic witness on lines 6-7; chilling grief and steel resolve on lines 8-9; razor-sharp quiet command authority on lines 10-12; exhausted, hushed elegiac softness on line 13.
```

---

## 三、配音正文（直接整段复制到 Text 框，已剔除所有编号与中英文注释，仅保留纯日语与呼吸停顿）

```text
神崎の家では、すべてが正確な寸法で動く。

チップを縮め、演算を数十倍に広げた。……戦線を押し返すために。

けれど、完璧な計算ほど……人の温度を嫌う。

工場が捨てた欠片を、彼は丸く削ってくれた。

あの黄昏だけが、戦争の外にあった。

二〇三五年、浮島沖、百二十キロ。……三つの陣営がぶつかり、海の下から隠された鋼鉄が現れた。

誰もが「負けていない」と叫び、真実だけを沈めた。

一人の技術者が消えても……生産ラインは、一秒も止まらなかった。

不完全な西区データ。……ならば、私の意志で檻になる。

二〇三八年。奴らは正面から押し潰す最適解を弾き出す。

……だが、引き金を引くのは、私だ。

やいばをかわし、一隻も残さず霧へ帰す。……それが、「幽霊」の戦い方だ。

機械の計算の中に……まだ、人の温度を残せるなら。
```

> **特别提醒**：倒数第二句我特意把 `刃をかわし` 写成了平假名 **`やいばをかわし`**，防止 TTS 像之前一样误读成 `はをかわし`，与 `G13` 实景台词保持 100% 读音统一！

---

## 四、13 段旁白 ↔ 粗剪镜号与时间码对照表（后期精准切片对轨用）

| 序号 | 脚本编号 | 对应镜头 | 大致落点 | 中文字幕 |
| :---: | :---: | :--- | :--- | :--- |
| 1 | `L01` | `G01` → `G02` | `00:01.6–00:08.4` | 在神崎家，一切都按精确的尺寸运转。 |
| 2 | `L02` | `G03` → `G04` | `00:11.2–00:20.4` | 缩小芯片，把算力推高数十倍——只为把战线推回去。 |
| 3 | `L03` | `G05` → `G06` | `00:24.8–00:30.6` | 可越是完美的计算——越厌恶人的温度。 |
| 4 | `L05` | `G09` → `G10` | `00:43.2–00:51.0` | 工厂淘汰的废片，他替我把棱角磨圆了。 |
| 5 | `L06` | `G11` | `00:52.6–00:56.0` | 只有那片黄昏，停留在战争之外。 |
| 6 | `L09` | `G15` → `G17` | `01:16.2–01:25.8` | 2035 年，浮岛外海一百二十公里。三方混战撞碎礁石，海下露出了被掩盖的钢铁。 |
| 7 | `L10` | `G18` | `01:27.4–01:30.6` | 所有人都在高喊“我们没有输”，只把真相沉入海底。 |
| 8 | `L12` | `G21` → `G22` | `01:41.0–01:48.5` | 哪怕一名工程师就此消失，生产线也没有停下一秒。 |
| 9 | `L13` | `G23` | `01:49.5–01:53.0` | 残缺的西区数据。——既然如此，便由我的意志成为牢笼。 |
| 10 | `L14` | `G25` | `01:59.0–02:03.4` | 2038 年。它总能算出正面碾碎一切的“最优解”。 |
| 11 | `L15` | `G26` | `02:06.6–02:09.6` | ——但扣下扳机的，是我。 |
| 12 | `L17` | `G29` | `02:21.8–02:26.4` | 避其锋芒，一舰不留地撤入海雾。这就是“幽灵”的战法。 |
| 13 | `L18` | `G30` | `02:27.8–02:32.2` | 只要机器的算式里，还能留住一点人的温度。 |
