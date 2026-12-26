# Xime 键盘布局合集

给 [Xime](https://github.com/ximeiorg/Xime) 做的键盘布局预设。每个目录是一份 `xime.custom.yaml`，目录名即布局名。

![license](https://img.shields.io/badge/license-GPL--3.0-blue)

## 布局

| 布局 | 说明 |
|---|---|
| [`wetype`](wetype/xime.custom.yaml) | 微信输入法 |
| [`sougou`](sougou/xime.custom.yaml) | 搜狗输入法 |
| [`gboard`](gboard/xime.custom.yaml) | Gboard 风格 · 7 套主题 |
| [`colorful`](colorful/xime.custom.yaml) | 斜向彩虹彩色键帽 |
| [`fcitx5`](fcitx5/xime.custom.yaml) | Fcitx5 for Android 风格 · 6 套主题 |
| [`christmas`](christmas/xime.custom.yaml) | 圣诞颂 · 圣诞红 / 奶油白 |
| [`pixel`](pixel/xime.custom.yaml) | 像素街机 · 像素字体与图标 |
| [`newyear`](newyear/xime.custom.yaml) | 元旦 2027 · 红金新年主题 |
| [`stitch`](stitch/xime.custom.yaml) | 十字绣 · 亚麻绣布 |
| [`frizon`](frizon/xime.custom.yaml) | FRIZON · 几何科技 |
| [`versa`](versa/xime.custom.yaml) | VERSA · 黄黑复古工业 |
| [`wind`](wind/xime.custom.yaml) | 清风 · 风感主题 |
| [`modernia`](modernia/xime.custom.yaml) | 翡翠摩登 · 装饰艺术绿金 |
| [`liquidglass`](liquidglass/xime.custom.yaml) | 液态玻璃 · 半透明键盘 |
| [`liquidglass-round`](liquidglass-round/xime.custom.yaml) | 液态玻璃 · 顶部大圆角 |
| [`adcd`](adcd/xime.custom.yaml) | 字母顺序布局 |
| [`comma_period`](comma_period/xime.custom.yaml) | 逗号 / 句号分列空格两侧 |
| [`number_rows`](number_rows/xime.custom.yaml) | 顶部数字行 |
| [`no_bubble`](no_bubble/xime.custom.yaml) | 无气泡 |
| [`flypy`](flypy/xime.custom.yaml) | 小鹤双拼助记 |
| [`msdouble`](msdouble/xime.custom.yaml) | 第二行加「；」 |
| [`wubi_compact`](wubi_compact/xime.custom.yaml) | 五笔紧凑 |
| [`piano`](piano/xime.custom.yaml) | 钢琴键盘 · 按键配钢琴音 |

每份配置只写与内置 `xime.yaml` 不同的部分，未写的字段自动回退内置值。

## 封面

<table>
  <tr>
    <td><img src="newyear/cover.jpg" width="220"></td>
    <td><img src="pixel/cover.jpg" width="220"></td>
    <td><img src="modernia/cover.jpg" width="220"></td>
    <td><img src="wind/cover.jpg" width="220"></td>
  </tr>
  <tr>
    <td><img src="stitch/cover.jpg" width="220"></td>
    <td><img src="frizon/cover.jpg" width="220"></td>
    <td><img src="versa/cover.jpg" width="220"></td>
    <td><img src="colorful/cover.jpg" width="220"></td>
  </tr>
  <tr>
    <td><img src="christmas/cover.jpg" width="220"></td>
    <td><img src="piano/cover.jpg" width="220"></td>
    <td><img src="wetype/cover.jpg" width="220"></td>
    <td><img src="sougou/cover.jpg" width="220"></td>
  </tr>
  <tr>
    <td><img src="gboard/cover.jpg" width="220"></td>
    <td><img src="adcd/cover.jpg" width="220"></td>
    <td><img src="comma_period/cover.jpg" width="220"></td>
    <td><img src="flypy/cover.jpg" width="220"></td>
  </tr>
  <tr>
    <td><img src="msdouble/cover.jpg" width="220"></td>
    <td><img src="no_bubble/cover.jpg" width="220"></td>
    <td><img src="number_rows/cover.jpg" width="220"></td>
    <td><img src="wubi_compact/cover.jpg" width="220"></td>
  </tr>
  <tr>
    <td><img src="liquidglass/cover.jpg" width="220"></td>
    <td><img src="liquidglass-round/cover.jpg" width="220"></td>
  </tr>
</table>

## 主题

### Gboard

默认主题 `gboard`（跟随系统），色值取自 Gboard 18.5.9 APK。

| 主题 id | 名称 | 亮色 底 / 键 / 功能键 | 暗色 底 / 键 / 功能键 | 强调色 |
|---|---|---|---|---|
| `gboard` | 浅色 / 深色 | `#F0F4F9` / `#FFFFFF` / `#E4E7E9`，深灰字 | `#263238` / `#3B464C` / `#2E3A40`，白字 | 薄荷绿 `#4DB6AC` |
| `gboard_google` | Google 浅色 / 深色 | `#F0F4F9` / `#FFFFFF` / `#E4E7E9`，深灰字 | `#363B40` / `#565A5E` / `#454B50`，白字 | 蓝 `#1A73E8` |
| `gboard_blue` | 蓝 | `#1565C0` / `#3F80CB` / `#2771C4`，白字 | 与亮色相同 | `#2196F3` |
| `gboard_red` | 红 | `#C62828` / `#D04E4E` / `#CA3838`，白字 | 与亮色相同 | `#F44336` |
| `gboard_green` | 绿 | `#43A047` / `#64B168` / `#51A755`，白字 | 与亮色相同 | `#2D7D32` |
| `gboard_teal` | 蓝绿 | `#00695C` / `#2E8479` / `#147468`，白字 | 与亮色相同 | `#4DB6AC` |
| `gboard_cyan` | 浅蓝绿 | `#80DEEA` / `#ACE9F1` / `#99E4EE`，深灰字 | 与亮色相同 | `#00ACC1` |

### Fcitx5

默认主题 `fcitx5_pixel`；`TransparentLight/Dark` 未收录（透明底在 Xime 中会变黑）。

| 主题 id | 名称 | 亮色 底 / 键 / 功能键 | 暗色 底 / 键 / 功能键 | 强调色 |
|---|---|---|---|---|
| `fcitx5_pixel` | Pixel 浅色 / 深色（默认） | `#FAFAFA` / `#FFFFFF` / `#E1E1E1`，字 `#212121` | `#2D2D2D` / `#464646` / `#373737`，字 `#FAFAFA` | `#4285F4` |
| `fcitx5_material` | Material 浅色 / 深色 | `#ECEFF1` / `#FBFBFC` / `#DFE2E4`，字 `#37474F` | `#263238` / `#404A50` / `#313C42`，字 `#D9DBDC` | `#5CB5AB` |
| `fcitx5_nord` | Nord 浅色 / 深色 | `#ECEFF4` / `#ECEFF4` / `#E5E9F0`，字 `#2E3440` | `#2E3440` / `#4C566A` / `#3B4252`，字 `#ECEFF4` | `#5E81AC` |
| `fcitx5_deep_blue` | 深蓝 | `#1565C0` / `#3F80CB` / `#2771C4`，白字 | 与亮色相同 | `#2196F3` |
| `fcitx5_amoled` | 纯黑 | `#000000` / `#2E2E2E` / `#141414`，白字 | 与亮色相同 | `#80CBC4` |
| `fcitx5_monokai` | Monokai | `#272822` / `#33342C` / `#2D2E27`，字 `#D6D6D6` | 与亮色相同 | `#B05279` |

## 实机截图

### Gboard 布局实机截图

<table>
  <tr>
    <td align="center"><img src="gboard/screenshots/0.jpg" width="240"><br><sub>26 键（中文，五笔拼音）</sub></td>
    <td align="center"><img src="gboard/screenshots/1.jpg" width="240"><br><sub>？123 符号面板</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="gboard/screenshots/2.jpg" width="240"><br><sub>数字面板</sub></td>
    <td align="center"><img src="gboard/screenshots/3.jpg" width="240"><br><sub>26 键（英文）</sub></td>
  </tr>
</table>

### Piano 布局实机截图

<table>
  <tr>
    <td align="center"><img src="piano/screenshots/full-light.png" width="240"><br><sub>26 键 · 浅色 · 钢琴</sub></td>
    <td align="center"><img src="piano/screenshots/full-dark.png" width="240"><br><sub>26 键 · 深色 · 钢琴</sub></td>
    <td align="center"><img src="piano/screenshots/t9-light.png" width="240"><br><sub>九键（T9）· 浅色 · 黑白交替</sub></td>
    <td align="center"><img src="piano/screenshots/number-light.png" width="240"><br><sub>数字面板 · 浅色 · 黑白交替</sub></td>
  </tr>
</table>

### Colorful 布局实机截图

<table>
  <tr>
    <td align="center"><img src="colorful/screenshots/full-light.png" width="240"><br><sub>26 键 · 亮色 · 斜向彩虹</sub></td>
    <td align="center"><img src="colorful/screenshots/full-dark.png" width="240"><br><sub>26 键 · 暗色 · 斜向彩虹</sub></td>
    <td align="center"><img src="colorful/screenshots/t9-dark.png" width="240"><br><sub>九键（T9）· 暗色</sub></td>
    <td align="center"><img src="colorful/screenshots/symbols-dark.png" width="240"><br><sub>常用符号面板 · 暗色</sub></td>
  </tr>
</table>

### Christmas / Pixel 布局实机截图

<table>
  <tr>
    <td align="center"><img src="christmas/screenshots/0.jpg" width="220"><br><sub>圣诞颂 · 亮色 · 26 键</sub></td>
    <td align="center"><img src="pixel/screenshots/0.jpg" width="220"><br><sub>像素街机 · 26 键中文</sub></td>
    <td align="center"><img src="pixel/screenshots/1.jpg" width="220"><br><sub>像素街机 · 26 键英文</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="pixel/screenshots/2.jpg" width="220"><br><sub>数字面板</sub></td>
    <td align="center"><img src="pixel/screenshots/3.jpg" width="220"><br><sub>常用符号面板</sub></td>
    <td align="center"><img src="pixel/screenshots/4.jpg" width="220"><br><sub>九键（T9）</sub></td>
  </tr>
</table>

### 元旦布局实机截图

<table>
  <tr>
    <td align="center"><img src="newyear/screenshots/0.jpg" width="220"><br><sub>元旦 2027 · 26 键中文</sub></td>
    <td align="center"><img src="newyear/screenshots/1.jpg" width="220"><br><sub>元旦 2027 · 26 键英文</sub></td>
    <td align="center"><img src="newyear/screenshots/5.jpg" width="220"><br><sub>元旦 2027 · 暗色 26 键</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="newyear/screenshots/2.jpg" width="220"><br><sub>数字面板</sub></td>
    <td align="center"><img src="newyear/screenshots/3.jpg" width="220"><br><sub>常用符号面板</sub></td>
    <td align="center"><img src="newyear/screenshots/4.jpg" width="220"><br><sub>九键（T9）</sub></td>
  </tr>
</table>

### 十字绣布局实机截图

<table>
  <tr>
    <td align="center"><img src="stitch/screenshots/0.jpg" width="220"><br><sub>十字绣 · 26 键中文</sub></td>
    <td align="center"><img src="stitch/screenshots/1.jpg" width="220"><br><sub>十字绣 · 26 键英文</sub></td>
    <td align="center"><img src="stitch/screenshots/5.jpg" width="220"><br><sub>十字绣 · 暗色 26 键</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="stitch/screenshots/2.jpg" width="220"><br><sub>数字面板</sub></td>
    <td align="center"><img src="stitch/screenshots/3.jpg" width="220"><br><sub>常用符号面板</sub></td>
    <td align="center"><img src="stitch/screenshots/4.jpg" width="220"><br><sub>九键（T9）</sub></td>
  </tr>
</table>

### FRIZON 布局实机截图

<table>
  <tr>
    <td align="center"><img src="frizon/screenshots/0.jpg" width="220"><br><sub>FRIZON · 26 键中文</sub></td>
    <td align="center"><img src="frizon/screenshots/1.jpg" width="220"><br><sub>FRIZON · 26 键英文</sub></td>
    <td align="center"><img src="frizon/screenshots/5.jpg" width="220"><br><sub>FRIZON · 暗色 26 键</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="frizon/screenshots/2.jpg" width="220"><br><sub>数字面板</sub></td>
    <td align="center"><img src="frizon/screenshots/3.jpg" width="220"><br><sub>常用符号面板</sub></td>
    <td align="center"><img src="frizon/screenshots/4.jpg" width="220"><br><sub>九键（T9）</sub></td>
  </tr>
</table>

### VERSA 布局实机截图

<table>
  <tr>
    <td align="center"><img src="versa/screenshots/0.jpg" width="220"><br><sub>VERSA · 26 键中文（亮色）</sub></td>
    <td align="center"><img src="versa/screenshots/1.jpg" width="220"><br><sub>VERSA · 26 键英文</sub></td>
    <td align="center"><img src="versa/screenshots/5.jpg" width="220"><br><sub>VERSA · 暗色 26 键</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="versa/screenshots/2.jpg" width="220"><br><sub>数字面板</sub></td>
    <td align="center"><img src="versa/screenshots/3.jpg" width="220"><br><sub>常用符号面板</sub></td>
    <td align="center"><img src="versa/screenshots/4.jpg" width="220"><br><sub>九键（T9）</sub></td>
  </tr>
</table>

### 清风布局实机截图

<table>
  <tr>
    <td align="center"><img src="wind/screenshots/0.jpg" width="220"><br><sub>清风 · 26 键中文（亮色）</sub></td>
    <td align="center"><img src="wind/screenshots/1.jpg" width="220"><br><sub>清风 · 26 键英文</sub></td>
    <td align="center"><img src="wind/screenshots/5.jpg" width="220"><br><sub>清风 · 暗色 26 键</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="wind/screenshots/2.jpg" width="220"><br><sub>数字面板</sub></td>
    <td align="center"><img src="wind/screenshots/3.jpg" width="220"><br><sub>常用符号面板</sub></td>
    <td align="center"><img src="wind/screenshots/4.jpg" width="220"><br><sub>九键（T9）</sub></td>
  </tr>
</table>

### 翡翠摩登布局实机截图

<table>
  <tr>
    <td align="center"><img src="modernia/screenshots/0.jpg" width="220"><br><sub>翡翠摩登 · 26 键中文（亮色）</sub></td>
    <td align="center"><img src="modernia/screenshots/1.jpg" width="220"><br><sub>翡翠摩登 · 26 键英文</sub></td>
    <td align="center"><img src="modernia/screenshots/5.jpg" width="220"><br><sub>翡翠摩登 · 暗色 26 键</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="modernia/screenshots/2.jpg" width="220"><br><sub>数字面板</sub></td>
    <td align="center"><img src="modernia/screenshots/3.jpg" width="220"><br><sub>常用符号面板</sub></td>
    <td align="center"><img src="modernia/screenshots/4.jpg" width="220"><br><sub>九键（T9）</sub></td>
  </tr>
</table>

## 安装

在 Xime「设置 → 扩展商店 → 布局」中安装。

## 发布

所有布局打包为 `dist/<目录名>.xly`（zip 容器，导入时解压到 `rime/`），作为 GitHub Release 附件上传。`screenshots/`、`cover.jpg` 等预览素材不打进包里。

| 触发 | 行为 |
|---|---|
| Actions → Run workflow | tag 留空使用当天日期 `YYYY.MM.DD`，可填任意 tag；同一天重复运行覆盖同名附件 |
| 手动创建 Release | 只上传 `.xly` 附件，不改标题和说明 |

- tag 由 `TZ=Asia/Shanghai` 生成。
- Release 说明按上一个 Release 自动生成。
- 想每次 push 自动发布，在 `on:` 下加 `push: { branches: [main] }`。

## 许可证

[GPL-3.0](LICENSE)，与上游 Xime 一致。

```
Copyright (C) 2026 kingzcheung
```
