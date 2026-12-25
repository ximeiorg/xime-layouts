# Xime 键盘布局合集

给 [Xime](https://github.com/ximeiorg/Xime)（Android 输入法，Rime 内核）做的键盘布局预设。每个目录是一份完整的 `xime.custom.yaml`，放进 Xime 的用户配置目录就能用；目录名即布局风格。

> Keyboard layout presets for Xime. Each folder holds one `xime.custom.yaml` that overrides the built-in layout by style (WeChat / Sogou / Gboard / Fcitx5).

![license](https://img.shields.io/badge/license-GPL--3.0-blue)

## 布局一览

| 目录 | 风格 | 覆盖范围 | 主色 |
|---|---|---|---|
| [`wetype/xime.custom.yaml`](wetype/xime.custom.yaml) | 微信输入法 | 26 键、九键、数字面板、通用符号；亮/暗双套配色 | 微信绿 `#07C160` |
| [`sougou/xime.custom.yaml`](sougou/xime.custom.yaml) | 搜狗输入法 | 26 键、九键、数字面板、通用符号；亮色按截图实测 | 搜狗橙 `#FB6D12` / 搜狗蓝 `#007AFD`（两套主题） |
| [`gboard/xime.custom.yaml`](gboard/xime.custom.yaml) | Gboard | 26 键、九键、？123 面板；几何按实机截图换算（圆角 6dp / 横缝 6.5dp / 竖缝 11.5dp、无阴影）；按键级外观把 `?123` 与换行做成圆键、换行用 `background: accent` 跟随主题强调色、字母键保留 Xime 的上滑/下滑；7 套 Gboard 主题（色值取自 APK 配色表） | 薄荷绿 `#4DB6AC` |
| [`colorful/xime.custom.yaml`](colorful/xime.custom.yaml) | 彩色斜向彩虹 | 26 键中英文、九键、笔画、手写、数字与常用符号面板；十种颜色沿斜向色带铺开（`q-a-z`、`w-s-x`、`e-d-c` …），亮暗两套配色与配套文字色 | 珊瑚红 `#FF8A80` → 玫红 `#F48FB1` |
| [`fcitx5/xime.custom.yaml`](fcitx5/xime.custom.yaml) | Fcitx5 for Android | 26 键（alt = 1-0 / `@*+-=/ #()` / `':"?!~\`）、5 列数字小键盘；圆角 4dp / 横缝 6dp / 竖缝 14dp、无阴影；6 套主题（来自 0.1.3 的 ThemePreset.kt） | Pixel 蓝 `#4285F4` |
| [`christmas/xime.custom.yaml`](christmas/xime.custom.yaml) | 圣诞颂 | 26 键中英文、数字、常用符号、九键、笔画、手写；奶油白键帽 + 圣诞红强调，亮暗双套配色；逗号与句号分离、回车键显示圣诞树 | 圣诞红 `#C40123` |
| [`pixel/xime.custom.yaml`](pixel/xime.custom.yaml) | 像素街机 | 26 键中英文、数字、常用符号、九键、笔画、手写；单色像素 SVG 候选栏图标与功能键图标（候选项/键盘图标由主题着色），XIME 像素 logo（右块跟随主题色），随包附带 Fusion Pixel 字体子集（`fonts/`，OFL-1.1，见 `fonts/OFL.txt`）；亮暗暖纸 / 深蓝双套配色 | 街机橙 `#D9480F` |
| [`newyear/xime.custom.yaml`](newyear/xime.custom.yaml) | 元旦 2027 | 独立红金新年主题：键盘底板使用 `themes/newyear/bg.png` / `bg_dark.png`（红底烟花、祥云、灯笼、梅花）；键帽使用 `key.9.png` / `key_dark.9.png` 九宫格背景图（红金双线边框 + 四角梅花，透明中心透出按键底色）；候选栏 logo 为创意「2027」数字标志（`0` 做成圆灯笼，数字鎏金渐变，亮暗双套）；18 个新年元素单色工具栏图标（灯笼福娃、春联卷轴、红包、祥云、毛笔、烟花等，随主题着色）；使用 Xime 默认字体；亮色中国红底 + 奶油键帽 + 鎏金强调键，暗色绛红底 + 深色键帽 + 暖金梅花；覆盖 26 键、九键、笔画、手写、数字与常用符号面板 | 中国红 `#C62828` |
| [`stitch/xime.custom.yaml`](stitch/xime.custom.yaml) | 十字绣 | 独立手作刺绣主题：随包附带 Hovden Stitch 十字绣字体（`fonts/HovdenStitch.ttf`，SIL OFL-1.1，补充 a-z → 大写字形映射适配英文小写键帽，见 `fonts/OFL.txt`）；键帽使用 `themes/stitch/key.9.png` / `key_dark.9.png` 九宫格背景（砖红绣线描边 + 金线内圈 + 四角十字绣 X，透明中心透出底色）；亚麻织物键盘底板 `bg.png` / `bg_dark.png`（织纹、虚线绣边、四角绣花）；候选栏为绣绷与针线 logo；亮色亚麻 / 米白绣布 + 砖红强调，暗色靛蓝绣布 + 深灰蓝键帽 + 暖金选中；顶部直角无大圆角 | 绣线砖红 `#A84338` |
| [`frizon/xime.custom.yaml`](frizon/xime.custom.yaml) | FRIZON | 独立几何科技主题：随包附带 FRIZON 字体（`fonts/Frizon.ttf`，原始 `Frizon-2.ttf`，署名见 `fonts/NOTICE.txt`），键面字母/数字/符号使用几何切割字形，中文回退系统字体；**简洁背景**（亮色浅灰蓝渐变 / 暗色深蓝黑渐变，无花纹背景图）；键帽使用 `themes/frizon/key.9.png` / `key_dark.9.png` 九宫格（细线边框 + 四角科技折角，透明中心透出底色）；候选栏为 FRIZON 字形绘制的 Xime 字标；亮色纯白键 + 电光蓝强调，暗色深灰蓝键 + 青色高亮；顶部直角无大圆角 | 电光蓝 `#2563EB` |
| [`versa/xime.custom.yaml`](versa/xime.custom.yaml) | VERSA | 独立黄黑复古工业主题：随包附带 Versa 粗体几何字体（`fonts/Versa.otf`，原始 `Versa-Versa-2.otf`，署名见 `fonts/NOTICE.txt`），中文回退系统字体；**底行逗号/句号分列空格键两侧** `[?123, 逗号, 空格, 句号, 中/英, 回车]`（中英文均生效）；简洁纯色底（亮色芥末黄 / 暗色暖墨黑，无花纹）；键帽使用 `themes/versa/key.9.png` / `key_dark.9.png` 九宫格（粗黄框 + 细橙/墨内框，透明中心透出底色）；反转型配色：亮色深炭键帽 + 焦橙强调，暗色奶油键帽 + 亮橙强调；候选栏为 VERSA 字形 Xime 字标；顶部直角无大圆角 | 焦橙 `#C93B12` |
| [`wind/xime.custom.yaml`](wind/xime.custom.yaml) | 清风 | 独立风感主题：随包附带 Facon 斜掠笔触字体（`fonts/Facon.ttf`，原始 `Facon-2.ttf`，Apache-2.0，见 `fonts/NOTICE.txt` / `LICENSE-APACHE-2.0.txt`），中文回退系统字体；键帽使用 `themes/wind/key.9.png` / `key_dark.9.png` 九宫格（柔和圆角 + 渐变天青描边 + 四角风纹，透明中心透出底色）；键盘底板 `bg.png` / `bg_dark.png` 风感背景图（斜向流风带、回旋风纹与飘散叶片）；候选栏为 Facon 字形 Xime 字标 + 风线；亮色晴空浅蓝 + 云白键帽 + 海青强调，暗色夜风深蓝 + 深蓝键帽 + 亮青强调；顶部直角无大圆角 | 海青 `#0E8FA3` |
| [`modernia/xime.custom.yaml`](modernia/xime.custom.yaml) | 翡翠摩登 | 独立装饰艺术绿金主题：随包附带 Modernia 粗体镂空几何字体（`fonts/Modernia.otf`，原始 `Modernia-Regular-2.otf`，SIL OFL-1.1，见 `fonts/OFL.txt` / `NOTICE.txt`），中文回退系统字体；键盘底板 `bg.png` / `bg_dark.png` 装饰艺术背景（四角扇形放射线、细金框与菱形饰件）；键帽使用 `themes/modernia/key.9.png` / `key_dark.9.png` 九宫格（八角切角双线框 + 四角菱形，透明中心透出底色）；候选栏为 Modernia 字形 Xime 字标 + 金线菱形；亮色香槟象牙底 + 暖白键帽 + 墨绿强调，暗色墨绿底 + 深绿键帽 + 鎏金强调；顶部直角无大圆角 | 墨绿 `#0F5B4F` |
| [`comma_period/xime.custom.yaml`](comma_period/xime.custom.yaml) | 逗号 / 句号分列 | 26 键；控制行改为 `?123 ， 空格 。 地球 回车`，逗号在空格左、句号在空格右（中英各一套） | 内置主题 |
| [`number_rows/xime.custom.yaml`](number_rows/xime.custom.yaml) | 顶部数字行 | 26 键；5 行布局，最上面多一行 1-0，点按上屏、长按出符号 | 内置主题 |
| [`no_bubble/xime.custom.yaml`](no_bubble/xime.custom.yaml) | 无气泡 | 完整键位表；关掉按压缩放气泡与上/下滑内容气泡，长按气泡保留 | 内置主题 |
| [`flypy/xime.custom.yaml`](flypy/xime.custom.yaml) | 小鹤双拼助记 | 26 键 compact；下滑直接显示小鹤韵母（iu / ei / …） | 内置主题 |
| [`msdouble/xime.custom.yaml`](msdouble/xime.custom.yaml) | 第二行加「；」 | 26 键；第二行 10 键（多一个「；」），下滑显示五笔字根 | 薰衣草紫 `#8F73E2` |
| [`wubi_compact/xime.custom.yaml`](wubi_compact/xime.custom.yaml) | 五笔紧凑 | 26 键 compact；下滑显示五笔字根，键帽留白更紧 | 内置主题 |
| [`piano/xime.custom.yaml`](piano/xime.custom.yaml) | 钢琴键盘 | 26 键中英文、九键、数字/常用符号面板、笔画、手写；26 个字母键按 C4–C#6 半音阶配钢琴音（白键象牙白、黑键深色），功能键低八度 C3–B3；附 `sounds/piano/` 33 个 OGG（随布局包安装到 `rime/sounds/piano/`）；浅色浅枫木、深色深胡桃木双套配色，不透明窄缝小圆角实体键帽 | 暖金 `#C79A5B` |

每份配置都只写「和内置 `xime.yaml` 不一样的部分」，没写的字段自动回退内置值。

gboard 那份额外带了一份 Gboard 主题库，在 Xime 的主题设置里直接选。色值全部来自
Gboard 18.5.9 APK 内的 `assets/theme/style_sheet_color_*.binarypb`（protobuf 配色表），
不是目测，并用 adb 截真实键盘逐点核对过：

| 主题 id | 名称 | 亮色 底 / 键 / 功能键 | 暗色 底 / 键 / 功能键 | 强调色 |
|---|---|---|---|---|
| `gboard` | 浅色 / 深色 | `#F0F4F9` / `#FFFFFF` / `#E4E7E9`，深灰字 | `#263238` / `#3B464C` / `#2E3A40`，白字 | 薄荷绿 `#4DB6AC` |
| `gboard_google` | Google 浅色 / 深色 | `#F0F4F9` / `#FFFFFF` / `#E4E7E9`，深灰字 | `#363B40` / `#565A5E` / `#454B50`，白字 | 蓝 `#1A73E8` |
| `gboard_blue` | 蓝 | `#1565C0` / `#3F80CB` / `#2771C4`，白字 | 与亮色相同 | `#2196F3` |
| `gboard_red` | 红 | `#C62828` / `#D04E4E` / `#CA3838`，白字 | 与亮色相同 | `#F44336` |
| `gboard_green` | 绿 | `#43A047` / `#64B168` / `#51A755`，白字 | 与亮色相同 | `#2D7D32` |
| `gboard_teal` | 蓝绿 | `#00695C` / `#2E8479` / `#147468`，白字 | 与亮色相同 | `#4DB6AC` |
| `gboard_cyan` | 浅蓝绿 | `#80DEEA` / `#ACE9F1` / `#99E4EE`，深灰字 | 与亮色相同 | `#00ACC1` |

Gboard 把「浅色 / 深色」摆成两个格子，是因为它的主题是固定色、要用户手动选；Xime 的同一套
scheme 自带 `_dark` 字段、会跟随系统切换，所以这里把两对合并成一个主题。彩色 5 套是固定色，
亮暗同款，与 Gboard 自身行为一致。默认主题就是 `gboard`（跟随系统）。

### Gboard 布局实机截图

（真机 1080×2412，主题 `gboard_google`；截图里的浮动小圆钮是 Xime 自带工具条，不是本布局的元素）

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

（真机 1080×2412；浅色浅枫木底板 / 深色深胡桃木底板，字母键按半音阶白键象牙白、升号黑键深色）

<table>
  <tr>
    <td align="center"><img src="piano/screenshots/full-light.png" width="240"><br><sub>26 键 · 浅色 · 钢琴</sub></td>
    <td align="center"><img src="piano/screenshots/full-dark.png" width="240"><br><sub>26 键 · 深色 · 钢琴</sub></td>
    <td align="center"><img src="piano/screenshots/t9-light.png" width="240"><br><sub>九键（T9）· 浅色 · 黑白交替</sub></td>
    <td align="center"><img src="piano/screenshots/number-light.png" width="240"><br><sub>数字面板 · 浅色 · 黑白交替</sub></td>
  </tr>
</table>

### Colorful 布局实机截图

（真机 1272×2800。同一套十色色带在亮色是柔和马卡龙色，在暗色是对比更深的宝石色；文字色也成对配置，避免浅底白字或暗底黑字）

<table>
  <tr>
    <td align="center"><img src="colorful/screenshots/full-light.png" width="240"><br><sub>26 键 · 亮色 · 斜向彩虹</sub></td>
    <td align="center"><img src="colorful/screenshots/full-dark.png" width="240"><br><sub>26 键 · 暗色 · 斜向彩虹</sub></td>
    <td align="center"><img src="colorful/screenshots/t9-dark.png" width="240"><br><sub>九键（T9）· 暗色</sub></td>
    <td align="center"><img src="colorful/screenshots/symbols-dark.png" width="240"><br><sub>常用符号面板 · 暗色</sub></td>
  </tr>
</table>

### Christmas / Pixel 布局实机截图

（真机 1272×2800）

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

（真机 1272×2800；键盘底板为新年烟花/祥云/灯笼背景图，键帽为梅花红金 `.9.png` 九宫格，候选栏为「2027」灯笼数字 logo）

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

（真机 1272×2800；键面字母/数字使用 Hovden Stitch 十字绣字形，中文回退系统字体，键帽与底板使用绣线/绣布 `.9.png` 与背景图，键盘顶部直角）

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

（真机 1272×2800；键面字母/数字使用 FRIZON 几何字形，中文回退系统字体；简洁渐变背景、细线 + 青色折角键帽、Xime 字标，键盘顶部直角）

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

（真机 1272×2800；键面字母/数字使用 Versa 粗体几何字形，中文回退系统字体；亮色芥末黄底深炭键 / 暗色暖墨黑底奶油键，逗号与句号分列空格两侧）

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

（真机 1272×2800；键面字母/数字使用 Facon 笔触字形，中文回退系统字体；晴空 / 夜风背景、天青渐变键帽框与四角风纹）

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

（真机 1272×2800；键面字母/数字使用 Modernia 镂空几何字形，中文回退系统字体；装饰艺术扇形背景与墨绿/鎏金八角键帽）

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

fcitx5 那份同样带一套主题库。色值来自 fcitx5-android **0.1.3（versionCode 114）** 源码
`data/theme/ThemePreset.kt` 里的 `Theme.Builtin` 常量 —— 这些颜色写在 Kotlin 代码里、
不在 `res/values`，所以只能读源码（APK 里的 dex）而不能 aapt 导出：

| 主题 id | 名称 | 亮色 底 / 键 / 功能键 | 暗色 底 / 键 / 功能键 | 强调色 |
|---|---|---|---|---|
| `fcitx5_pixel` | Pixel 浅色 / 深色（默认） | `#FAFAFA` / `#FFFFFF` / `#E1E1E1`，字 `#212121` | `#2D2D2D` / `#464646` / `#373737`，字 `#FAFAFA` | `#4285F4` |
| `fcitx5_material` | Material 浅色 / 深色 | `#ECEFF1` / `#FBFBFC` / `#DFE2E4`，字 `#37474F` | `#263238` / `#404A50` / `#313C42`，字 `#D9DBDC` | `#5CB5AB` |
| `fcitx5_nord` | Nord 浅色 / 深色 | `#ECEFF4` / `#ECEFF4` / `#E5E9F0`，字 `#2E3440` | `#2E3440` / `#4C566A` / `#3B4252`，字 `#ECEFF4` | `#5E81AC` |
| `fcitx5_deep_blue` | 深蓝 | `#1565C0` / `#3F80CB` / `#2771C4`，白字 | 与亮色相同 | `#2196F3` |
| `fcitx5_amoled` | 纯黑 | `#000000` / `#2E2E2E` / `#141414`，白字 | 与亮色相同 | `#80CBC4` |
| `fcitx5_monokai` | Monokai | `#272822` / `#33342C` / `#2D2E27`，字 `#D6D6D6` | 与亮色相同 | `#B05279` |

fcitx5 的 11 套内置主题里，`TransparentLight/Dark` 没有收录：它们的键盘底色是真透明
（`0x00000000`），而 Xime 的颜色解析会把 ≤ `0xFFFFFF` 的值补成不透明，写进去会变成纯黑键盘。
`MaterialLight/Dark`、`PixelLight/Dark`、`NordLight/Dark` 三对按上面的方式合并成一个 scheme；
正式版 fcitx5 的默认主题是 Pixel（`ThemePrefs` 里只有 debug 构建才用 Material），所以默认给
`fcitx5_pixel`。

## 安装

请到app 扩展商店->布局安装下载

## 发布

所有布局统一打成 `dist/<目录名>.xly`（zip 容器，专用后缀与方案包 `.zip/.tar.gz` 区分；根级放 `xime.custom.yaml`，带 `sounds/`、`themes/`、`fonts/` 资源时一并附上，导入时解压到 `rime/`）。
`screenshots/` 等预览素材不会打进布局包。

所有 `.xly` 都会作为 Release 附件上传。两种触发，没有定时任务：

| 触发 | 行为 |
|---|---|
| 手动运行（Actions → Run workflow） | tag 留空 = 当天日期 `YYYY.MM.DD`（如 `2026.11.07`，不带 `v` 前缀），也可以填任意 tag；同一天重复运行会覆盖同名附件 |
| 网页上手动创建 Release | 沿用原行为：只把 `.xly` 附件传上去，不改你写的标题和说明 |

几点细节：

- 日期固定用 `TZ=Asia/Shanghai` 生成，runner 是 UTC 也不会出现「差一天」的 tag。
- 同一个 tag 重复跑不会 422（`overwrite_files: true`），所以手动重试、当天补发都安全。
- Release 说明用 GitHub 自动生成的变更记录，比较基准是「上一个 release 的 tag」；手动创建的那个 release 不重新生成说明。
- 想每次 push 也自动发，在 `on:` 下加 `push: { branches: [main] }` —— 同一天多次 push 会更新同一个日期 tag。

## 许可证

[GPL-3.0](LICENSE)，与上游 Xime 一致。

```
Copyright (C) 2026 kingzcheung
```
