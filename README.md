# Sub2Sup

**Windows 字幕工具：VobSub / ASS / SRT / SUP → Blu-ray PGS**

把图形字幕或文本字幕转换成蓝光 `.sup`（PGS），并在导出前逐段预览、删除、裁切和修整。

[![Latest release](https://img.shields.io/github/v/release/694185819/sub2sup?label=release)](https://github.com/694185819/sub2sup/releases/latest)
[![Build & tests](https://github.com/694185819/sub2sup/actions/workflows/tests.yml/badge.svg)](https://github.com/694185819/sub2sup/actions/workflows/tests.yml)
![Windows](https://img.shields.io/badge/platform-Windows-0078d4)
![中文 / English](https://img.shields.io/badge/UI-%E4%B8%AD%E6%96%87%20%2F%20English-2ea44f)

当前版本 **v1.7.2**，单文件 exe，无需安装 Python。

**[下载最新版 Sub2Sup.exe](https://github.com/694185819/sub2sup/releases/latest)** ·
[更新记录](CHANGELOG.md) ·
[使用说明](#使用说明) ·
[从源码构建](#从源码构建)

---

## 它解决什么问题

- **VobSub → PGS**：`.idx + .sub` 按原 2-bit 位图和时间轴无损转换为蓝光 PGS。
- **文本字幕 → PGS**：ASS / SSA / SRT / VTT / MicroDVD 按系统字体重新排版渲染。
- **SUP 再编辑**：直接打开 PGS `.sup`，逐段预览、删除、裁切、重新导出。
- **清理画面多余信息**：一段字幕里同时有正文和字幕组信息、Telegram、水印时，可以精确框选裁切，或把多余区域擦成透明。
- **整理重复句**：多选相邻重复段，右键合并时间轴，只保留第一段画面。
- **一步导出**：默认直接输出到源文件旁，不再反复弹设置窗口。

## 功能

### 输入

- VobSub `.idx / .sub`（自动查找同名 `.sub`）
- 单独一个 VobSub `.sub`（使用经典 16 色调色板，画布尺寸可在导出时确认）
- 文本字幕 `.ass / .ssa / .srt / .vtt / MicroDVD .sub`
- PGS `.sup`（BD / UHD 成品、avs2bdnxml / AssRocket / BDSup2Sub 输出）
- 支持拖放文件到窗口或 exe 图标

### 逐段编辑

- 列表 + 整帧预览：缩略图、起止时间、位置、尺寸
- 普通删除 / 恢复 / 撤销 / 全部恢复
- **鼠标左键按住上下拖动连续多选**，也支持 `Ctrl/Shift`
- **单段图像编辑**：精确框选裁切；或擦除选区使其透明
- **批量图像编辑**：多选多段后打开编辑，左侧勾选要处理的图片，一次批量裁切/擦除
  - 位置模式：每张图内的相对位置，或屏幕绝对位置
  - 支持批量恢复原图、撤销上次批量
- **重复句合并**：相邻多段合并起止时间，保留第一段画面，可撤销
- 编辑过的段序号带 `*`

### 输出与画质

- 标准 Blu-ray PGS `.sup`（PCS / WDS / PDS / ODS / END，90 kHz 时间戳）
- VobSub 路径：原始位图 1:1 转 PGS RLE，不重新渲染、不缩放
- 文本路径：按目标分辨率重新排版；4K 为原生重绘，不是位图放大
- 1080p SDR / UHD HDR（1080p PGS + 字幕亮度预设）/ 试验性 4K PGS
- 导出后自动做结构自检，并可用 tsMuxeR / mkvmerge 直接封装
- 大对象自动分片，导出采用流式写入，4K 大工程也不会把全部位图压在内存

### 使用体验

- 中文 / English 界面实时切换
- 右下角「操作日志」：加载、删除、编辑、合并、撤销、每次导出及自检摘要
- **上下堆叠的「导出设置…」/「导出为 SUP…」按钮**；旁边「每次设置」开关
  - 开关关闭：导出按钮按默认/上次设置直接导出
  - 开关打开：每次导出先显示设置窗
- 重名自动 `_1`、`_2`，不覆盖
- 自动检查更新；工具栏「在线更新」可下载、校验并自动替换重启
- 免安装单文件 exe，内置使用说明

## 界面

| 主界面 | 文本字幕 |
| --- | --- |
| ![主界面](docs/screenshot-zh.png) | ![文本字幕](docs/screenshot-text.png) |

| 批量图像编辑 |
| --- |
| ![批量图像编辑](docs/screenshot-batch.png) |

## 快速开始

1. 从 [Releases](https://github.com/694185819/sub2sup/releases/latest) 下载 `Sub2Sup.exe` 并运行。
2. 点「打开字幕文件…」，或把 `.idx`、`.sub`、`.ass`、`.srt`、`.vtt`、`.sup` 拖进窗口。
3. 在左侧列表浏览各段，点选后右侧显示整帧位置。
4. 删除不需要的段，或对含多余信息的段做图像裁切/擦除。
5. 点「导出为 SUP…」一键导出。
6. 用 tsMuxeR / mkvmerge 把生成的 `.sup` 封装进原盘 ISO 或 MKV。

## 使用说明

### 打开 `.idx`

选择 `.idx` 时程序会自动找同目录同名的 `.sub`。单独 `.sub` 缺少调色板信息，
会使用经典 VobSub 默认调色板；如果能找到原 `.idx`，建议直接打开 `.idx`。

### 删除与多选

- 在列表按住左键上下拖动即可连续多选，不必按 `Ctrl/Shift`
- `Ctrl/Shift` 多选仍然可用
- 点「删除所选」（或 `Space` / `Delete` / 双击）
- 删除只是标记，不改源文件；可「恢复所选」「撤销」或「全部恢复」

### 图像裁切 / 擦除

一段图片同时包含正文和水印时：

1. 选中该段，点「编辑图像…」，或按 `E`
2. 拖动框选要保留的正文
3. 点「裁剪到选区」；如果只想去掉角落水印，框选水印后点「擦除选区（变透明）」
4. 支持适应窗口 / 100% / 200% / 400% 缩放和坐标输入
5. 支持撤销、重置为原始图像

裁切保持字幕原来的屏幕位置；导出时生效。

### 批量图像编辑

1. 在列表多选多段（拖动或 `Ctrl/Shift`）
2. 点「编辑图像…」
3. 左侧红框面板列出所选图片，默认全部勾选；可单独取消或「全选/全不选」
4. 框选区域后点「批量裁剪到选区」或「批量擦除选区」
5. 可切换「图片内相对位置」/「屏幕绝对位置」
6. 支持「批量恢复原图」「撤销上次批量」

### 合并重复句

1. 选中连续的多个重复段
2. 右键 →「合并所选段（保留第一段）」，或 `Ctrl+M`
3. 起止时间合并为最早开始 → 最晚结束，保留第一段画面，其余标记删除
4. 「撤销」会同时恢复时间轴和被合并的段

### 导出

- **导出设置…**（上）：打开完整设置窗，可改输出路径、UHD/4K、帧率、HDR、偏移
- **导出为 SUP…**（下）：按默认/上次设置直接导出
- 旁边「每次设置」开关：
  - 关闭（默认）：保持一键导出
  - 打开：两个导出按钮和 `Ctrl+E` 都会先显示设置窗口
- 输出默认在源文件旁；重名自动加 `_1`、`_2`
- `文件 → 导出后打开输出文件夹`：可设置完成后自动打开文件夹
- 进度显示在底部状态栏，结果写入右下角操作日志

### 快捷键

| 操作 | 快捷键 |
| --- | --- |
| 打开 | `Ctrl+O` |
| 一键导出 | `Ctrl+E` |
| 导出设置 | `Ctrl+Shift+E` |
| 撤销 | `Ctrl+Z` |
| 跳转时间 | `Ctrl+G` |
| 合并所选 | `Ctrl+M` |
| 删除 / 恢复当前段 | `Space` |
| 编辑图像 | `E` |
| 上下翻 10 段 | `PgUp` / `PgDn` |
| 连续多选 | 鼠标左键拖动 |

## 版本历史

| 版本 | 主要变化 |
| --- | --- |
| **v1.7.2** | 导出按钮改为上下堆叠：「导出设置…」在上、「导出为 SUP…」在下 |
| v1.7.1 | 导出按钮拆分；新增「每次设置」开关 |
| v1.7.0 | 鼠标拖动连续多选；右下角操作日志；一键导出；导出后打开文件夹选项 |
| v1.6.x | 批量图像编辑：勾选多图、批量裁切/擦除、相对/绝对位置、批量撤销；修复绝对位置原点 |
| v1.5.0 | 相邻重复句合并时间轴；工具栏在线更新，下载后自动替换重启 |
| v1.4.0 | 单段图像编辑：框选裁切、擦除水印、缩放/坐标、撤销/重置 |
| v1.3.x | PGS `.sup` 输入；VSFilter 高级渲染；PGS 调色板/对象缓存、流式写入、QA/CI |
| v1.2.x | ASS/SSA/SRT/VTT/MicroDVD 文本字幕；4K 原生渲染；HDR 亮度；自动换行、`\clip`、`\blur` |
| v1.1.x | UHD HDR、试验性 4K、拖放打开、自动检查更新 |
| v1.0.x | VobSub `.idx/.sub` → PGS；逐段预览/删除/导出；中英双语 |

完整逐版本记录见 [CHANGELOG.md](CHANGELOG.md)。

## 输出规格

- 容器：`.sup`（`PG` 头 + PTS/DTS 90 kHz + PGS 段）
- 显示集：PCS / WDS / PDS / ODS / END；每段结束写入清屏显示集
- VobSub：2-bit 调色板位图 1:1 转 RLE，alpha 0–15 映射到 0–255
- 文本：按目标画布重新排版；调色板最多 255 个条目
- 帧率：BD 23.976 / 24 / 25 / 29.97 / 30 / 50 / 59.94 / 60；UHD 推荐 23.976 / 24 / 25 / 50 / 59.94 / 60
- UHD HDR：1080p PGS + 字幕白亮度压缩（推荐 144 灰，Y≈140）
- 4K PGS 为试验性输出，部分播放器/封装工具可能不支持

### 封装进原盘 ISO

1. 用 tsMuxeR 打开原盘 `BDMV`（或直接拖入 ISO 里的 `BDMV` 文件夹）
2. 添加字幕轨，选择本工具导出的 `.sup`，语言设为中文（`chi`）
3. 确认时间轴与正片对齐
4. Mux 输出 `BDMV` 文件夹，再用 ImgBurn / tsMuxeR 的 ISO 输出做成 ISO

mkvmerge 示例：

```bat
mkvmerge -o out.mkv 原视频.mkv --language 0:chi 字幕.sup
```

## 已知限制

- 文本字幕是重新渲染，不是无损转换；字体来自 Windows，缺失时回退到雅黑/黑体/Arial。
- 单独 `.sub` 没有原调色板，颜色可能与原盘略有差异。
- 内置 ASS 渲染不包含 `\p` 绘图、`\move` / `\t` 动画、旋转、卡拉 OK 变色等复杂特效；
  可另用「ASS 高级渲染（VSFilter）」功能。
- 极少数复杂逐帧多对象合成 PGS 的合成结果可能与硬件播放器略有差异。
- 4K PGS 仍是试验性路径。

## 从源码构建

环境：Windows + Python 3.13（Tk 8.6）。

```bat
py -3 -m pip install -r requirements-dev.txt
build.bat
```

生成 `dist\Sub2Sup.exe`。exe 已打包 Tk、tkinterdnd2 和 Pillow，运行时不需要 Python。

开发检查：

```bat
py -3 -m ruff check src tests
py -3 tests\run_all.py
```

`tests/run_all.py` 会运行 VobSub、文本、PGS 和位图编辑自检；GitHub Actions 在
Windows 上执行相同检查。

## 目录

```text
src/sub2sup/       核心与 GUI
demo/              自制中英双语演示字幕
docs/              界面截图
tests/             自检脚本
repo_stage/        GitHub 发布源
build.bat          构建单文件 exe
```

## 维护约定

每次发布新版本时，同步更新本页：

1. 顶部当前版本号与下载链接；
2. 新增/变化的功能条目；
3. 「版本历史」表格增加一行；
4. UI 有变化时更新 `docs/` 截图；
5. 同步更新 [CHANGELOG.md](CHANGELOG.md)。

CI 会检查 README 的当前版本和版本历史，未同步会阻止构建通过。

## 链接

- [Releases](https://github.com/694185819/sub2sup/releases)
- [CHANGELOG](CHANGELOG.md)
- [问题反馈](https://github.com/694185819/sub2sup/issues)
- [许可证](LICENSE)

---

如果这个工具对你有帮助，欢迎 Star，或在 Releases 页面下载试用。
