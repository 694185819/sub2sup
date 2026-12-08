# 字幕转 SUP 工具（VobSub → Blu-ray PGS）

![界面截图](screenshot.png)

把 `.idx + .sub` 配套图形字幕（或单个 `.sub`）**无损**转换为蓝光 `.sup`（PGS），
并支持在转换前**按段删除**不想要的字幕，或对单段图片进行**裁切/擦除**，例如去掉字幕组信息、片头/片尾水印等。

- 程序位置：`D:\Sub2Sup\dist\Sub2Sup.exe`（双击运行，无需安装 Python）
- 当前版本：**v1.7.1**，支持中文 / English 界面实时切换（「视图 → 语言」或工具栏语言下拉框）
- 支持 **VobSub 无损转换** 与 **文本字幕（ASS / SSA / SRT / VTT / MicroDVD）重新渲染**
- 支持直接打开 **PGS `.sup`**，预览、按段删除、重新导出
- 支持可选的 **VSFilter 高级渲染**：调用本机 easyavs2bdnxml + VSFilterMod + AviSynth，
  渲染 `\p` 绘图、动画、旋转、卡拉OK等复杂 ASS 特效
- 支持 **UHD HDR** 输出：1080p PGS + HDR 字幕亮度预设（144 灰 / 自定义），可选试验性 4K PGS
- 支持把字幕文件 **拖进窗口**，或拖到 exe 图标上打开
- 支持**自动检查更新**：发现新版本可查看说明、直接下载并自动安装/重启；工具栏有「在线更新」按钮
- **只复制这一个 exe 就能用**：使用说明已内置在程序「帮助 → 使用说明」中（中英双语）；
  随附的 `使用说明.txt` / 本 README 是带封装 ISO 步骤的完整版，可选。
- 界面截图：`docs/screenshot-zh.png`、`docs/screenshot-en.png`、`docs/screenshot-text.png`（文本字幕）、`docs/screenshot-batch.png`（批量图像编辑）
- 演示字幕：`demo/demo.idx` + `demo/demo.sub`（自制的 4 段中英双语演示，无版权，可直接打开试用）；
  文本版 `demo/demo.ass`、`demo/demo.srt`，以及 VSFilter 生成的 `demo/demo.sup`
- 示例成品：`D:\Sub2Sup\examples\魔女宅急便 繁日双语 已删除片头字幕组信息.sup`
- 源码：`D:\Sub2Sup\src\sub2sup`
- 使用说明：本文件，也可在程序里点「帮助 → 使用说明」

---

## 1. 功能

- 读取 VobSub `.idx / .sub`（自动查找同名 `.sub`）
- 读取单独一个 VobSub `.sub`（缺少调色板信息时使用经典 VobSub 调色板，可在导出时选择画布尺寸）
- 读取文本字幕 `.ass / .ssa / .srt / .vtt` 与 MicroDVD `.sub`，重新渲染为 PGS
- 读取 PGS `.sup`，按段预览/删除/重新导出
- **图像编辑**：对单段进行精确框选裁切，或擦除水印/字幕组信息；保持原屏幕位置，可撤销/重置
- **批量图像编辑**：多选段后在左侧勾选图片，一次批量裁切/擦除，支持相对/绝对位置与批量撤销
- **合并重复句**：多选连续段右键合并时间轴，保留第一段图像，可撤销
- 鼠标左键按住上下拖动即可连续多选；无需 Ctrl/Shift
- 右下角「操作日志」记录加载、删除、编辑、合并、导出等历史操作
- 一键导出：默认/上次设置直接导出，不再弹设置窗；规格调整在「文件 → 导出设置…」
- 可选调用本机 VSFilter 渲染复杂 ASS，再回到本程序编辑
- 列表 + 大图预览：逐段查看字幕画面、时间、在原片中的位置
- 多选删除 / 恢复 / 撤销 / 全部恢复；按「顶部、整屏」等筛选
- 导出标准 PGS `.sup`：
  - VobSub：原始 **位图**（2-bit 调色板索引 1:1 转成 PGS RLE，不重新渲染、不缩放）
  - 文本：按目标分辨率重新排版渲染（4K 为原生重绘，不是放大）
  - 原始 **时间轴**（90 kHz 时间戳，起止时间与源字幕一致）
- 导出后自动做结构自检，并可用 tsMuxeR / mkvmerge 直接封装。

## 2. 快速使用

1. 双击 `Sub2Sup.exe`；也可以把字幕文件拖到 exe 上，或直接拖进已打开的窗口，程序会自动打开。
2. 点「打开字幕文件…」，选择 `.idx`、VobSub `.sub`、`.ass`、`.ssa`、`.srt`、`.vtt`、
   MicroDVD `.sub` 或 PGS `.sup`。
   - 选择 `.idx` 时会自动找同目录同名的 `.sub`。
3. 左侧列表中浏览字幕段（缩略图是画面实际位置），点选后右侧显示整帧预览；
   - 点「细节 1:1」可放大查看字幕本身。
   - 找字幕组信息时，可把「筛选」设为「仅顶部」或「仅整屏」，通常片头/片尾的组信息就在这类位置。
4. 选中要删除的段：点「删除所选」（或按空格 / Delete / 双击）。
   - 只是标记删除，不会改动原文件；可随时「恢复」或「撤销」。
5. 若一段图片里同时有正文和字幕组信息/水印：选中该段 →「编辑图像…」，框选正文 →
   「裁剪到选区」；也可框选水印后「擦除选区」。编辑保持原屏幕位置，导出时生效；
   「重置为原始图像」可取消。编辑过的段序号后带 `*`。
   多选多段后同样点「编辑图像…」，会在左侧列出所选图片；勾选后点「批量裁剪到选区」/
   「批量擦除选区」即可统一处理。位置模式可选“图片内相对位置”或“屏幕绝对位置”。
6. 若相邻两段是同一句字幕：选中这两段或多段 → 右键「合并所选段（保留第一段）」。
   时间轴合并为最早开始到最晚结束，只保留第一段画面，其余标记删除；可撤销。
7. 点「导出为 SUP…」直接使用默认/上次设置导出；需要 UHD/4K/帧率等调整时点
   旁边的「导出设置…」（或「文件 → 导出设置…」）。右侧「每次设置」开关打开后，
   每次导出都会先显示设置窗。导出进度显示在底部，右下角日志保留历史；可在
   「文件 → 导出后打开输出文件夹」设置完成后自动打开文件夹。
8. 得到 `.sup` 后，用 tsMuxeR / mkvmerge 等封装进原盘 ISO（替换或新增字幕轨）。

快捷键：`Ctrl+O` 打开、`Ctrl+E` 一键导出、`Ctrl+Shift+E` 导出设置、`Ctrl+Z` 撤销、
`Ctrl+G` 跳转时间、`Ctrl+M` 合并所选、`Space` 删除/恢复当前段、`PgUp/PgDn` 上下翻 10 段、
`E` 编辑图像；列表内按住左键拖动可连续多选。

## 3. 单 `.sub` 文件的说明

VobSub 的调色板保存在 `.idx` 里，单独一个 `.sub` 不包含调色板，因此：

- 画布尺寸按字幕坐标自动推断（可在导出窗口改成 1920×1080 / 1280×720 / 720×480）
- 调色板使用经典 VobSub 默认 16 色（黑、白、灰……），如果原盘颜色特殊，
  显示效果可能和原片略有差异，但位图、时间轴仍然无损。
- 若有对应的 `.idx`，请直接打开 `.idx`，即可使用原始 16 色调色板。

## 4. 输出规格

- 容器：`.sup`（`PG` 头 + PTS/DTS(90 kHz, big-endian) + PGS 段）
- 段结构：PCS / WDS / PDS / ODS / END 显示集；每段结束处写入清屏显示集
- 每个字幕一个 epoch（composition_state = epoch start），对象 0，窗口 0
- 调色板：VobSub 通常 5 个条目（索引 0 透明 + 像素值 0..3 对应索引 1..4）；
  文本字幕最多 255 个条目（抗锯齿/颜色）
- 帧率代码：UHD 模式 23.976 / 24 / 25 / 50 / 59.94 / 60；BD 模式另含 29.97 / 30
  （默认 23.976，与常见 Blu-ray 电影一致）

## 4.1 封装进原盘 ISO

1. 用 tsMuxeR 打开原盘 `BDMV`（或直接拖入 ISO 里的 `BDMV` 文件夹）。
2. 添加字幕轨，选择本工具导出的 `.sup`，语言设为中文（`chi`）。
3. 确认时间轴与正片对齐（本工具的 sup 直接沿用 `.idx` 的正片时间戳，无需延迟）。
4. Mux 输出 `BDMV` 文件夹，再用 ImgBurn / tsMuxeR 的 ISO 输出做成 ISO。
   - 帧率代码保持与视频一致（电影通常 23.976）。
   - 若原盘已有同语言字幕轨，可先移除旧轨再添加，避免播放器默认选中错轨。

mkvmerge 也可以直接封装：`mkvmerge -o out.mkv 原视频.mkv --language 0:chi 字幕.sup`。

## 4.2 UHD / HDR 输出

UHD 原盘通常使用 **1920×1080 PGS**，由播放器放大到 4K；工具里选择「UHD HDR」即可：

- 画布保持 1920×1080，不缩放位图/坐标
- 帧率限制为 23.976 / 24 / 25 / 50 / 59.94 / 60（与视频一致）
- HDR 字幕亮度：建议 **144 灰（Y≈140）**；HDR 下 SDR 白会偏亮。
  可选 235（原白）/ 140 / 153 / 171 / 自定义 Y，只压缩亮度、不改色相
- 「4K PGS」（3840×2160）为试验性输出：位图与坐标按 2× nearest 放大，
  部分播放器/封装工具可能不支持
- PGS 不带 HDR 元数据，调色板仍是 SDR BT.709 limited；HDR10 的
  MaxCLL / MaxFALL / Mastering display 在视频里，封装时保持视频流直通

HDR10 视频（如 2160p 23.976 / HEVC 10-bit / BT.2020 PQ）封装后，建议用 MediaInfo
确认 HDR 元数据仍在，并用电视检查 144 灰预设的字幕亮度是否合适。

## 4.3 自动检查更新

- 启动后最多每 24 小时静默检查一次 GitHub Release；发现新版本时工具栏右侧出现
  「发现新版本 vX，点击更新」，也可用「帮助 → 检查更新…」手动检查。
- 更新窗口显示当前/最新版本与更新说明，可打开 Release 页面，或点「下载并更新」；
  下载完成后会自动退出、替换 exe 并重启，不需要手动操作文件。
- 下载会校验文件大小；GitHub API 提供 SHA256 时会一并校验。
- exe 版下载完成后可「立即安装并重启」：程序退出后由批处理替换并启动新版；
  源码运行时只下载并打开所在文件夹。
- API 限流时自动回退到 `releases/latest` 页面重定向，只访问 GitHub。

## 4.4 文本字幕（ASS / SSA / SRT / VTT / MicroDVD）

文本字幕没有位图，工具会按系统字体**重新排版渲染**成 PGS；因此这一路径不是无损转换，
但同样支持预览、按段删除、时间轴、UHD/HDR 与 4K。

- 支持 ASS 常用样式：字体、字号、粗体/斜体/下划线/删除线、主色/描边色/阴影色、
  描边宽度、阴影、对齐、边距、字距 Spacing / `\fsp`、`\pos` / `\an`、`\N` 换行、
  `\h` 空格、矩形 `\clip` / `\iclip`、`\blur` / `\be` 边缘模糊、内联颜色等。
- SRT / VTT / MicroDVD 长行按画面宽度自动换行（中文按字、英文按单词）。
- SRT / VTT：基础 `<b> <i> <u> <font color>` 标签、`{\an8}`、VTT `align/line` 设置。
- MicroDVD：自动读取帧率头，`{Y:i}` 等基础样式；默认 23.976 fps。
- 重叠字幕按时间区间合成到同一画面；逐段删除仍然有效。
- **不支持**：`\p` 绘图、`\move` / `\t` 动画、旋转、卡拉OK变色、复杂字体变形；
  遇到会在提示栏说明并忽略，不会中断导出。
- 字体来自 Windows 系统；找不到时回退到微软雅黑 / 黑体 / Arial。
- 选择 4K PGS 时按 3840×2160 原生重新渲染文字，边缘比放大 1080p 位图更清晰。

## 4.5 SUP 输入与 VSFilter 高级渲染

### 打开 SUP

`.sup`（PGS）可直接拖入或从「打开字幕文件…」打开；程序会解析每个显示集为位图段，
可预览、按段删除、重新导出。这样也能编辑 avs2bdnxml / AssRocket / BDSup2Sub 等工具生成的成品。

### 高级 ASS 渲染（可选）

内置渲染器不支持 `\p` 绘图、`\move` / `\t` 动画、旋转、卡拉OK变色等复杂特效。
如果你的电脑装有 **AviSynth + VSFilterMod + easyavs2bdnxml**：

1. 菜单「文件 → ASS 高级渲染（VSFilter）…」
2. 选择源 ASS、输出 SUP，并指定 `avs2bdnxml.exe` 与 `VSFilterMod.dll`
   （可点「自动检测」；路径会记住）
3. 开始渲染。复杂特效由 VSFilter 完整处理，输出 1920×1080 SUP
4. 渲染完成后自动载入 SUP，可继续预览、删除、导出（包括 UHD HDR / 4K）

注意：高级渲染依赖外部程序，不再是纯单文件；1080p 输出，4K 需要后续用本程序放大导出；
动画/移动会按帧拆成较多段，渲染时间也比内置模式长。

## 5. 已验证

- 示例：魔女宅急便 繁日双语 / 简日双语 / 日文轨，1920×1080，1089 段
  - 全量导出：约 25 MB，1089 段写入 2177 个显示集（每段含一个结束清屏集）
  - 逐段比对：位图行 0 错误、几何位置 0 错误、时间戳 0 错误、调色板最大误差 1
  - `mkvmerge --identify` 识别为 `PGSSUP / HDMV PGS`
  - `ffprobe` 正确解出 `hdmv_pgs_subtitle 1920x1080` 与每个显示集
  - `ffmpeg` 解码渲染与源 VobSub 在抽测时刻逐像素一致（PSNR ∞）
- 大对象（RLE 数据 > 60 KB）自动分片写入 ODS 序列，已通过解码校验
- UHD 模式：1088 段全量导出，PCS 1920×1080、帧率 0x10、峰值调色板 Y=133（≤140）、
  无对象越界、时间戳不变
- 4K 模式（试验）：8 段 2× 输出，位图逐像素等于源位图 2× 复制、坐标 ×2、
  PCS 3840×2160，通过解码校验
- 单独 VobSub `.sub` 模式（无 `.idx`）已测试：可正常导出、时间轴正确
- 文本字幕：
  - ASS（含内联颜色、粗体/斜体、`\pos`/`\an`、重叠合成）、SRT、WebVTT、MicroDVD
    均已导出并用 ffmpeg 解码检查
  - 200 段双行 SRT：1080p 导出约 2.1 秒，5.5 MB，结构自检通过
  - 4K ASS：PCS 3840×2160，文字按 4K 原生渲染，ODS 自动分片
- SUP 输入：外部 VSFilter 生成的 1920×1080 PGS 可解析、预览、删除、重新导出；
  `tests\sup_selftest.py` 通过
- VSFilter 高级渲染：用本机 easyavs2bdnxml + VSFilterMod + AviSynth 渲染含
  `\p` 绘图、`\move`、`\frz`、`\k` 卡拉OK的测试 ASS，生成 77 段 SUP，
  可正常回读和预览
- 示例成品：`D:\Sub2Sup\examples\魔女宅急便 繁日双语 已删除片头字幕组信息.sup`
  （已删除第 0 段片头的「諸神字幕組 www.kamigami.org」，其余 1088 段完整保留）

## 6. 已知限制

- 极少数 DVD 字幕在一个 SPU 内带多帧动画（本工具会检测并提示「只保留第一帧」）；
  普通 VobSub 提取件通常没有这种情况。
- `.idx` 里的 `custom colors`、`scale`、`org` 等非常规字段不支持，载入时会提示。
- 画布尺寸来自 `.idx` 的 `size:`；如果 `.idx` 标注与实际片子不符，请自行确认。
- 输出的是 **PGS 图形字幕**，不是文本字幕；不能在播放器里改字体/字号。
- 文本字幕是重新渲染，非无损；ASS 绘图/动画/旋转/卡拉 OK 变色等复杂特效不支持，
  可改用「ASS 高级渲染（VSFilter）」；
- SRT 长行已自动换行；若排版仍不理想，可调小字号或手动换行。
- 高级渲染需要 AviSynth + VSFilterMod + avs2bdnxml，输出 1920×1080，
  且动画/移动会拆成较多段；它不是纯单文件模式。
- SUP 输入当前按每段单对象/多对象合成读取；极少数使用动态调色板更新的 PGS
  可能按段静态显示。

## 7. 命令行（可选）

需要 Python 3.11+：

```bat
cd /d D:\Sub2Sup
set PYTHONPATH=src
py -3 -m sub2sup --cli "影片.idx" --list
py -3 -m sub2sup --cli "影片.idx" --out "影片.sup" --drop 0,1088
py -3 -m sub2sup --cli "影片.idx" --out "影片.sup" --keep 10-20 --verify
py -3 -m sub2sup --cli "字幕.sub" --out "字幕.sup" --canvas 1920x1080
py -3 -m sub2sup --cli "影片.idx" --out "影片-uhd.sup" --profile uhd --hdr-target 140
py -3 -m sub2sup --cli "影片.idx" --out "影片-4k.sup" --profile 4k --limit 20
py -3 -m sub2sup --cli "字幕.ass" --out "字幕.sup" --verify
py -3 -m sub2sup --cli "字幕.srt" --out "字幕-4k.sup" --profile 4k --limit 5
py -3 -m sub2sup --cli "字幕.ass" --vsrender --out "字幕.vs.sup"
py -3 -m sub2sup --cli "字幕.sup" --list
```

参数：`--drop 0,5,10-12` 删除指定段；`--keep` 只保留指定段；`--fps`；
`--offset-ms` 时间平移；`--profile bluray|uhd|4k`；`--hdr-target 16..235`（UHD 默认 140）；
`--dump 目录` 导出每段预览 PNG；`--verify` 自检。

## 8. 从源码构建 exe

```bat
cd /d D:\Sub2Sup
py -3 -m pip install pyinstaller tkinterdnd2 pillow
build.bat
```

生成 `dist\Sub2Sup.exe`。exe 已打包 Tk、tkinterdnd2 和 Pillow，运行时不需要安装 Python。

## 8.1 开发与测试

```bat
py -3 -m pip install -r requirements-dev.txt
py -3 -m ruff check src tests
py -3 tests\run_all.py
```

`tests/run_all.py` 依次运行 VobSub、文本渲染和 PGS 输入自检。
GitHub Actions 会在 Windows 上执行同一套检查；变更记录见 `CHANGELOG.md`。

## 9. 文件结构

```
D:\Sub2Sup\
  dist\Sub2Sup.exe          成品程序
  dist\使用说明.txt          本说明
  src\sub2sup\vobsub.py     VobSub/SPU 解析与位图解码
  src\sub2sup\pgs.py        PGS 调色板/RLE/显示集写入
  src\sub2sup\textsub.py    文本字幕解析与 Pillow 渲染
  src\sub2sup\supread.py    PGS SUP 输入解析
  src\sub2sup\vsrender.py   可选 VSFilter 高级渲染桥
  src\sub2sup\formats.py    按扩展名/内容选择字幕后端
  src\sub2sup\render.py     PNG/预览渲染
  src\sub2sup\gui.py        图形界面
  src\sub2sup\cli.py        命令行
  src\sub2sup\updater.py    自动更新
  src\sub2sup\icon_data.py  内嵌图标
  assets\app.ico            程序图标
  dev\                      开发与验证脚本（可选保留）
  tests\                    自检脚本
```
