"""Tiny two-language layer for the GUI (zh / en)."""
from __future__ import annotations

import json
import os
from pathlib import Path

LANG_CHOICES = [('zh', '中文'), ('en', 'English')]

_lang = 'zh'
_pref_file = Path(os.environ.get('APPDATA') or Path.home()) / 'Sub2Sup' / 'settings.json'

# Static UI strings: Chinese -> English.  Dynamic templates use the exact
# Chinese template as the key and the GUI calls T(template).format(...).
EN: dict[str, str] = {
    # window / menu
    '字幕转 SUP 工具  v{version}': 'Sub2Sup  v{version}',
    '字幕转 SUP 工具  v{version}  —  {name}': 'Sub2Sup  v{version}  —  {name}',
    '文件': 'File',
    '编辑': 'Edit',
    '视图': 'View',
    '帮助': 'Help',
    '打开字幕文件 (idx/sub)…': 'Open subtitle file (idx/sub)…',
    '导出为 SUP…': 'Export to SUP…',
    '打开文件所在文件夹': 'Open containing folder',
    '退出': 'Exit',
    '删除所选段落 (Delete)': 'Remove selected segment(s) (Delete)',
    '恢复所选段落': 'Restore selected segment(s)',
    '全部恢复': 'Restore all',
    '撤销上一次删除': 'Undo last removal',
    '显示缩略图': 'Show thumbnails',
    '跳转到时间…': 'Jump to time…',
    '语言': 'Language',
    '使用说明': 'Help',
    '关于': 'About',
    # toolbar
    '打开字幕文件…': 'Open subtitle file…',
    '删除所选': 'Remove selected',
    '恢复所选': 'Restore selected',
    '撤销': 'Undo',
    '筛选：': 'Filter: ',
    '跳转时间…': 'Jump to time…',
    '语言轨：': 'Language track: ',
    '语言：': 'Language: ',
    # columns / zones / filters
    '缩略图': 'Thumbnail',
    '序号': '#',
    '开始': 'Start',
    '结束': 'End',
    '时长': 'Duration',
    '位置': 'Position',
    '尺寸': 'Size',
    '顶部': 'Top',
    '中部': 'Middle',
    '底部': 'Bottom',
    '整屏': 'Full',
    '全部': 'All',
    '未删除': 'Kept',
    '已删除': 'Removed',
    '仅顶部': 'Top only',
    '仅整屏': 'Full-screen only',
    '筛选：{mode}': 'Filter: {mode}',
    # preview
    '打开字幕文件后在这里预览\n\n(黑底位置与原片一致)':
        'Open a subtitle file to preview\n\n(black frame matches the original subtitle position)',
    '打开字幕文件后在这里预览\n\n(黑底位置与原片一致)\n\n也可以把 .idx / .sub 文件拖进窗口':
        'Open a subtitle file to preview\n\n(black frame matches the original subtitle position)'
        '\n\nYou can also drop a .idx / .sub file into this window',
    '拖入的文件不是字幕': 'Not a subtitle file',
    '请拖入 .idx 或 .sub 文件。': 'Please drop a .idx or .sub file.',
    '请拖入 .idx / .sub / .ass / .ssa / .srt / .vtt 文件。':
        'Please drop a .idx / .sub / .ass / .ssa / .srt / .vtt file.',
    '请拖入 .idx / .sub / .ass / .ssa / .srt / .vtt / .sup 文件。':
        'Please drop a .idx / .sub / .ass / .ssa / .srt / .vtt / .sup file.',
    '打开字幕文件（VobSub / ASS / SRT / VTT / SUP）':
        'Open subtitle (VobSub / ASS / SRT / VTT / SUP)',
    '字幕文件': 'Subtitle files',
    '文本字幕将按目标分辨率重新渲染（4K 为原生渲染，不是放大）。':
        'Text subtitles are re-rendered at the target resolution (native 4K, not upscaled).',
    '◀ 上一段': '◀ Previous',
    '下一段 ▶': 'Next ▶',
    '删除此段 (Space)': 'Remove this segment (Space)',
    '恢复此段 (Space)': 'Restore this segment (Space)',
    '细节 1:1': 'Zoom 1:1',
    '整帧预览': 'Frame view',
    '预览失败：{exc}': 'Preview failed: {exc}',
    '#{index:04d}    {start} → {end}    {dur:.3f} 秒    位置 ({x}, {y})    {w}×{h}':
        '#{index:04d}    {start} → {end}    {dur:.3f} s    at ({x}, {y})    {w}×{h}',
    '{done} / {total} 段': '{done} / {total}',
    # status
    '未打开文件': 'No file open',
    '共 {total} 段   保留 {kept} 段   已删除 {removed} 段':
        '{total} segments · {kept} kept · {removed} removed',
    '显示 {shown} / {total} 段': 'Showing {shown} / {total}',
    '共 {total} 段': '{total} segments',
    # load dialog
    '正在读取字幕': 'Loading subtitles',
    '正在解析：{name}': 'Parsing: {name}',
    '准备中…': 'Preparing…',
    '取消': 'Cancel',
    '正在取消…': 'Cancelling…',
    '打开失败': 'Open failed',
    '单 .sub 文件：调色板使用经典 VobSub 默认值，画布尺寸请按原片在导出时确认。':
        'Lone .sub file: using the classic VobSub default palette; '
        'please confirm the canvas size when exporting.',
    # file dialogs
    '打开 VobSub 字幕（.idx 会自动找同名 .sub）':
        'Open VobSub subtitle (.idx finds the matching .sub automatically)',
    'VobSub 字幕': 'VobSub subtitle',
    '所有文件': 'All files',
    '保存 SUP 文件': 'Save SUP file',
    'Blu-ray 字幕': 'Blu-ray subtitle',
    # export dialog
    '导出为 Blu-ray SUP (PGS)': 'Export Blu-ray SUP (PGS)',
    '将导出 {kept} 段（已删除 {removed} 段）':
        'Will export {kept} segment(s) ({removed} removed)',
    '输出文件：': 'Output file: ',
    '浏览…': 'Browse…',
    '画布尺寸：': 'Canvas size: ',
    '帧率代码：': 'Frame rate code: ',
    '时间偏移 (ms)：': 'Time offset (ms): ',
    '提示：输出为 1920×1080 时按 BT.709 转换调色板，颜色误差 ≤1/255；':
        'Note: 1080p output converts the palette with BT.709 (colour error ≤1/255); ',
    '位图与时间轴完全保留。': 'bitmaps and timing are preserved exactly.',
    '开始导出': 'Start export',
    '参数错误': 'Invalid parameters',
    '输出路径为空': 'Output path is empty',
    '覆盖文件': 'Overwrite file',
    '文件已存在：\n{path}\n\n是否覆盖？':
        'File already exists:\n{path}\n\nOverwrite?',
    '导出失败': 'Export failed',
    '解码 {done}/{total} 段': 'Decoding {done}/{total}',
    '写入 {done}/{total} 段': 'Writing {done}/{total}',
    '完成': 'Done',
    '导出成功': 'Export complete',
    '导出成功！\n\n{path}\n\n{count} 段，{size:.2f} MB\n{check}':
        'Export complete!\n\n{path}\n\n{count} segments, {size:.2f} MB\n{check}',
    '\n\n是否打开所在文件夹？': '\n\nOpen the containing folder?',
    '结构自检通过：{segments} 个段 / {sets} 个显示集':
        'Structure check passed: {segments} segments / {sets} display sets',
    '结构自检异常：{error}': 'Structure check failed: {error}',
    '没有可导出的段落': 'Nothing to export',
    '所有段落都被删除了。': 'All segments have been removed.',
    # jump dialog
    '跳转到时间': 'Jump to time',
    '输入时间（如 00:03:26.5 或 206.5 秒）：':
        'Enter a time (e.g. 00:03:26.5 or 206.5 s):',
    '时间格式错误': 'Invalid time',
    '请输入 mm:ss 或 hh:mm:ss.mmm': 'Enter mm:ss or hh:mm:ss.mmm',
    '跳转': 'Jump',
    # misc
    '关闭': 'Close',
    # frame rate choices
    '23.976 (Blu-ray)': '23.976 (Blu-ray)',
    '25 (PAL)': '25 (PAL)',
    '29.97 (NTSC)': '29.97 (NTSC)',
    # UHD / HDR profile
    '输出规格：': 'Output profile: ',
    'Blu-ray 1080p (SDR)': 'Blu-ray 1080p (SDR)',
    'UHD HDR (1080p PGS，推荐)': 'UHD HDR (1080p PGS, recommended)',
    '4K PGS（试验性）': '4K PGS (experimental)',
    'HDR 字幕亮度：': 'HDR subtitle brightness: ',
    '保留原白 (Y=235)': 'Keep original white (Y=235)',
    'UHD 灰 144 (Y≈140，推荐)': 'UHD grey 144 (Y≈140, recommended)',
    '灰 160 (Y≈153)': 'Grey 160 (Y≈153)',
    '灰 180 (Y≈171)': 'Grey 180 (Y≈171)',
    '自定义 Y：': 'Custom Y: ',
    '自定义 Y': 'Custom Y',
    'UHD 推荐：保持 1920×1080 PGS（播放器放大到 4K），HDR 下降低字幕白亮度。':
        'UHD recommended: keep 1920×1080 PGS (the player upscales to 4K) and lower '
        'the subtitle white level for HDR.',
    '4K PGS 为试验性输出：部分播放器/封装工具可能不支持。':
        '4K PGS is experimental: some players and muxers may not support it.',
    '画布将由播放器放大到 4K；字幕亮度已按 HDR 预设调整。':
        'The player will upscale the 1080p graphics to 4K; the palette luma follows the HDR preset.',
    '当前源画布 {sw}×{sh}，目标 {tw}×{th}，缩放 {sx:.3f}×{sy:.3f}（非整数缩放会有 1px 取整偏差）。':
        'Source canvas {sw}×{sh}, target {tw}×{th}, scale {sx:.3f}×{sy:.3f} '
        '(non-integer scaling can shift geometry by 1 px).',
    '调色板峰值 Y：{y}': 'Peak palette Y: {y}',
    '校验问题：{issues}': 'Validation issues: {issues}',
    'UHD 帧率建议 23.976 / 24 / 25 / 50 / 59.94 / 60。':
        'UHD frame rates: 23.976 / 24 / 25 / 50 / 59.94 / 60.',
    # updates
    '检查更新…': 'Check for updates…',
    '检查更新': 'Check for updates',
    '发现新版本 {tag}，点击更新': 'New version {tag} available — click to update',
    '已是最新版本 v{version}': 'You are up to date (v{version})',
    '检查更新失败：{error}': 'Update check failed: {error}',
    '软件更新': 'Software update',
    '当前版本：v{current}': 'Current version: v{current}',
    '最新版本：v{latest}': 'Latest version: v{latest}',
    '更新说明': 'Release notes',
    '（该 Release 没有更新说明，请打开 Release 页面查看。）':
        '(No release notes in this release; open the release page for details.)',
    '打开 Release 页面': 'Open release page',
    '下载并安装': 'Download and install',
    '下载中：{done} / {total} MB': 'Downloading: {done} / {total} MB',
    '下载完成': 'Download complete',
    '立即安装并重启': 'Install and restart',
    '打开下载位置': 'Open download folder',
    '下载失败：{error}': 'Download failed: {error}',
    '无法自动安装：目标目录不可写。\\n文件已下载到：\\n{path}':
        'Cannot install automatically: target folder is not writable.\\nDownloaded to:\\n{path}',
    '安装程序将在本程序退出后替换并重启。是否继续？':
        'The updater will replace this program after it exits and restart it. Continue?',
    '已取消下载': 'Download cancelled',
    '取消下载': 'Cancel download',
    # VSFilter advanced render / SUP input
    'ASS 高级渲染（VSFilter）…': 'Advanced ASS render (VSFilter)…',
    '高级渲染需要 AviSynth + VSFilterMod + avs2bdnxml；输出 1920×1080 SUP，完成后可在本程序预览/删除/导出。':
        'Advanced rendering needs AviSynth + VSFilterMod + avs2bdnxml. It outputs a '
        '1920×1080 SUP which you can preview/delete/export in this app.',
    '源 ASS/SSA：': 'Source ASS/SSA: ',
    '输出 SUP：': 'Output SUP: ',
    'avs2bdnxml.exe：': 'avs2bdnxml.exe: ',
    'VSFilterMod.dll：': 'VSFilterMod.dll: ',
    '自动检测': 'Auto-detect',
    '开始渲染': 'Start rendering',
    '渲染中…': 'Rendering…',
    '取消渲染': 'Cancel render',
    '选择 ASS/SSA 字幕': 'Choose ASS/SSA subtitle',
    '选择输出 SUP': 'Choose output SUP',
    '选择 avs2bdnxml.exe': 'Choose avs2bdnxml.exe',
    '选择 VSFilterMod.dll': 'Choose VSFilterMod.dll',
    '未找到所需组件：需要 AviSynth、VSFilterMod.dll 和 avs2bdnxml.exe。':
        'Required components not found: AviSynth, VSFilterMod.dll and avs2bdnxml.exe.',
    '检测结果：{avs}': 'Detect result: {avs}',
    'AviSynth 已安装': 'AviSynth installed',
    'AviSynth 未安装': 'AviSynth not installed',
    '高级渲染完成：{count} 段。是否打开生成的 SUP？':
        'Advanced render complete: {count} segments. Open the generated SUP?',
    '帧率：': 'Frame rate: ',
    '高级渲染失败：{error}': 'Advanced render failed: {error}',
    '高级渲染失败': 'Advanced render failed',
    'SUP 字幕': 'PGS subtitle',
    'SUP 输入：可直接预览、删除、重新导出 PGS 字幕。':
        'SUP input: preview, delete and re-export PGS subtitles directly.',
    '高级渲染已取消': 'Advanced render cancelled',
    '渲染进度：{done}/{total}': 'Render progress: {done}/{total}',
    '打开 SUP 字幕…': 'Open SUP subtitle…',
    # image editor
    '图像编辑': 'Image editor',
    '编辑图像…': 'Edit image…',
    '编辑此段图像 (E)': 'Edit image (E)',
    '拖动框选要保留的区域；裁剪后字幕保持原来的屏幕位置。':
        'Drag a box around the part to keep; cropping preserves the on-screen position.',
    '缩放：': 'Zoom: ',
    '适应': 'Fit',
    '选区（相对当前图像，单位像素）':
        'Selection (relative to this image, pixels)',
    '按坐标选中': 'Use coordinates',
    '裁剪到选区': 'Crop to selection',
    '擦除选区（变透明）': 'Erase selection (transparent)',
    '全选': 'Select all',
    '撤销 (Ctrl+Z)': 'Undo (Ctrl+Z)',
    '重置为原始图像': 'Reset to original',
    '提示：擦除适合去掉角落水印；裁剪适合只保留正文。':
        'Tip: erase for corner watermarks; crop to keep only the body text.',
    '当前图像：{w}×{h} 像素\n屏幕位置：({x}, {y})\n缩放：{z:.0%}':
        'Image: {w}×{h} px\nScreen position: ({x}, {y})\nZoom: {z:.0%}',
    '已修改，点击“确定”应用到该段':
        'Modified — click OK to apply to this segment',
    '未修改': 'Not modified',
    '坐标必须是数字': 'Coordinates must be numbers',
    '选区无效': 'Invalid selection',
    '请先在图像上框选一个区域': 'Select an area on the image first',
    '图像已全部透明，无法保存；请撤销或重置':
        'The image is fully transparent; undo or reset before saving',
    '该段没有可编辑的位图': 'This segment has no editable bitmap',
    '已应用图像编辑：{count} 段':
        'Image edits applied: {count} segment(s)',
    '恢复原始图像': 'Restore original image',
    '已恢复段 #{index:04d} 的原始图像':
        'Restored original image for segment #{index:04d}',
    '编辑图像提示': 'Image editing',
    '提示': 'Notice',
    '请先选择一个字幕段': 'Select a subtitle segment first',
    '编辑后会重新量化颜色，通常只有很小误差。':
        'Editing re-quantizes colors; the error is normally very small.',
    '请只选择一段进行图像编辑':
        'Select only one segment for image editing',
    '共 {total} 段   保留 {kept} 段   已删除 {removed} 段   已编辑 {edited} 段':
        'Total {total}   kept {kept}   removed {removed}   edited {edited}',
    # merge / online update
    '在线更新': 'Check for updates',
    '合并所选…': 'Merge selected…',
    '合并字幕段': 'Merge subtitle segments',
    '合并所选段（保留第一段）': 'Merge selected (keep first)',
    '请选择至少两段相同字幕进行合并':
        'Select at least two identical subtitle segments to merge',
    '所选段中包含已删除段，请先恢复再合并':
        'The selection contains removed segments; restore them first',
    '请选择连续的字幕段（中间不要跳过段落）':
        'Select consecutive segments without skipping any in between',
    '下载并更新': 'Download and update',
    '下载完成，正在安装并重启…': 'Download complete; installing and restarting…',
    '正在安装…': 'Installing…',
    # batch image editing
    '（{count} 段）': ' ({count} segments)',
    '批量选择的图片': 'Batch selection',
    '已勾选 {count} 段': '{count} checked',
    '全不选': 'Check none',
    '批量操作': 'Batch operation',
    '位置模式：': 'Position mode: ',
    '图片内相对位置': 'Same position in each image',
    '屏幕绝对位置': 'Same absolute screen area',
    '批量裁剪到选区': 'Batch crop to selection',
    '批量擦除选区': 'Batch erase selection',
    '批量恢复原图': 'Batch reset to original',
    '撤销上次批量': 'Undo last batch',
    '批量操作会应用到左侧勾选的图片。':
        'Batch actions apply to the checked images on the left.',
    '整图选区': 'Whole image',
    '请先勾选要处理的图片': 'Check the images to process first',
    '没有可处理的图片': 'No images could be processed',
    '已批量处理 {count} 段': 'Batch processed {count} segment(s)',
    '跳过 {count} 段': 'skipped {count}',
    '将所选 {count} 段恢复为原始图像？':
        'Reset the selected {count} segment(s) to their original images?',
    '已恢复 {count} 段原图': 'Reset {count} segment(s) to original',
    '已撤销上次批量操作': 'Undid the last batch operation',
    '请先选择一个未删除的字幕段':
        'Select a non-removed subtitle segment first',
    '有 {count} 段处理失败': '{count} segment(s) failed',
    # log / quick export
    '操作日志': 'Activity log',
    '就绪': 'Ready',
    '已加载 {count} 段：{name}': 'Loaded {count} segment(s): {name}',
    '打开失败：{error}': 'Open failed: {error}',
    '删除 {count} 段': 'Removed {count} segment(s)',
    '恢复 {count} 段': 'Restored {count} segment(s)',
    '撤销操作': 'Undo',
    '合并 {count} 段为 #{keep:04d}：{start} → {end}':
        'Merged {count} segment(s) into #{keep:04d}: {start} → {end}',
    '编辑图像 #{index:04d}': 'Edited image #{index:04d}',
    '批量编辑 {count} 段': 'Batch edited {count} segment(s)',
    '导出设置…': 'Export settings…',
    '每次设置': 'Always show settings',
    '导出后打开输出文件夹': 'Open output folder after export',
    '导出中：{name}': 'Exporting: {name}',
    '开始导出：{path}': 'Export started: {path}',
    '导出完成：{name}（{count} 段，{size:.2f} MB）':
        'Export complete: {name} ({count} segment(s), {size:.2f} MB)',
    '导出失败：{error}': 'Export failed: {error}',
    '，峰值 Y {y}': ', peak Y {y}',
    '；校验问题：{issues}': '; check issues: {issues}',
}

HELP_ZH = r"""字幕转 SUP 工具 使用说明

一、打开字幕
  1. 点「打开字幕文件…」选择 .idx（程序会自动找同名 .sub），或文本字幕
     .ass / .ssa / .srt / .vtt / MicroDVD .sub，也可以直接打开 PGS .sup。
  2. 也可以直接把字幕文件拖进程序窗口，或拖到 Sub2Sup.exe 图标上。
  3. 单独一个 VobSub `.sub` 也能打开（缺调色板信息，使用经典默认调色板）。
  4. 文本字幕会按系统字体重新渲染成位图（非无损），仍可逐段预览、删除、导出。
  5. SUP 输入按位图逐段读取，可预览、删除、重新导出。

二、预览与删除段落
  * 左侧列表显示每段的缩略图、开始/结束时间、位置和尺寸；“位置”指该段在原片
    画面中的位置（顶部/中部/底部/整屏）。点某一段，右侧显示它在 1920×1080 画面
    中的实际位置预览；点「细节 1:1」可放大看字幕本身。
  * 找字幕组信息：把「筛选」设为「仅顶部」或「仅整屏」，通常片头/片尾的组信息
    就在这类位置。
  * 选中一段或多段：在列表按住左键上下拖动即可连续多选，也支持 Ctrl/Shift 多选；
    点「删除所选」（或按空格/Delete/双击）。删除只是标记，不改原文件；
    可随时「恢复所选」「撤销」或「全部恢复」。
  * 图像编辑：选中一段，点「编辑图像…」。拖动框选要保留的正文，点「裁剪到选区」；
    也可框选水印/署名后「擦除选区」使其透明。编辑保持字幕原屏幕位置，导出时生效；
    点「重置为原始图像」可取消该段编辑。
  * 批量图像编辑：在列表多选多段后点「编辑图像…」，左侧会列出所选图片并默认勾选；
    框选后点「批量裁剪到选区」或「批量擦除选区」，一次处理所有勾选图片。
    「位置模式」可选“图片内相对位置”或“屏幕绝对位置”；支持「撤销上次批量」和「批量恢复原图」。
  * 合并重复句：选中连续的多段（Ctrl/Shift），右键 →「合并所选段（保留第一段）」；
    程序合并起止时间并保留第一段画面，其余段标记删除，可用「撤销」恢复。

三、导出 SUP
  1. 工具栏左侧「导出设置…」用于调整规格；右侧「导出为 SUP…」按默认/上次设置直接导出。
  2. 点击「导出设置…」可改输出规格（UHD/4K、帧率、HDR、偏移）和输出文件名。
  3. 「导出设置…」旁边的「每次设置」开关打开后，每次导出都会先显示设置窗。
  4. 导出进度显示在底部；右下角「操作日志」会记录加载、删除、编辑、合并和每次导出。
  5. 「文件 → 导出后打开输出文件夹」可让导出完成后自动打开所在文件夹。
  6. 得到的 .sup 可直接交给 tsMuxeR / mkvmerge 封装进原盘 ISO。

四、快捷键
  Ctrl+O 打开    Ctrl+E 一键导出    Ctrl+Shift+E 导出设置    Ctrl+Z 撤销
  Ctrl+G 跳转时间    Ctrl+M 合并所选    Space 删除/恢复当前段
  E 编辑图像    PgUp/PgDn 上下翻 10 段    列表内按住左键拖动可连续多选

五、关于“无损”
  * 位图：按原 2-bit 调色板索引 1:1 重编码为 PGS RLE，不重新渲染、不缩放。
  * 时间：起止时间沿用原 90 kHz 时间戳；alpha（0-15）精确映射为 0-255。
  * 颜色：调色板 RGB 转成 PGS 的 YCbCr（BT.709/BT.601 limited range），
    渲染误差 ≤1/255。

六、常见问题
  * 找不到 .sub：请确保 .idx 与 .sub 同名且在同一目录。
  * 单独 .sub 颜色不对：使用默认调色板的缘故；若能找到原 .idx，请打开 .idx。
  * 播放器不显示：确认已把 .sup 作为字幕轨封装进视频/ISO，且播放器开启了字幕。
  * 想保留全部段落：不要删除任何段，直接导出即可。

七、4K / HDR 原盘
  * UHD 原盘通常使用 1920×1080 PGS，由播放器放大到 4K；导出时选择「UHD HDR」即可。
  * HDR 下 SDR 的白会偏亮，建议将字幕白压到 144 灰（Y≈140）；可在导出窗口选择亮度。
  * 帧率仅支持 23.976 / 24 / 25 / 50 / 59.94 / 60。
  * 「4K PGS」为试验性输出，部分播放器/封装工具可能不支持，需自行测试。

八、检查更新
  * 程序启动后会静默检查 GitHub 最新版本（每 24 小时最多一次）。
  * 发现新版本时工具栏右侧会出现「发现新版本 vX，点击更新」；
    也可以用「帮助 → 检查更新…」手动检查。
  * 更新窗口可查看更新说明、打开 Release 页面，或直接「下载并安装」。
  * exe 版下载完成后可「立即安装并重启」：程序退出后自动替换并启动新版；
    源码运行时只下载并打开所在文件夹。

九、文本字幕（ASS / SSA / SRT / VTT / MicroDVD）
  * 支持常用 ASS 样式：字体、字号、粗体/斜体/下划线/删除线、主色/描边色/阴影色、
    描边宽度、阴影、对齐、边距、字距 Spacing / \fsp、\pos / \an、\N 换行、
    \h 空格、\clip / \iclip 矩形裁剪、\blur / \be 边缘模糊和内联颜色等。
  * SRT / VTT / MicroDVD 长行会按画面宽度自动换行（中文按字、英文按单词）。
  * 文本字幕是重新渲染，不是无损转换；字体来自系统，找不到时会回退。
  * 不支持绘图命令 \p、动画/移动 \move / \t、旋转、卡拉OK变色等，
    遇到时会在提示栏说明并忽略。
  * 重叠的字幕会按时间区间合成为同一画面。
  * 选择 4K PGS 时按 3840×2160 原生重新渲染文字，而不是把 1080p 位图放大。

十、高级渲染（VSFilter，可选）
  * 内置渲染器不支持 \p 绘图、\move / \t 动画、旋转、卡拉OK变色等复杂特效。
  * 可用「文件 → ASS 高级渲染（VSFilter）…」调用本机
    easyavs2bdnxml + VSFilterMod + AviSynth，把 ASS 渲染成 1920×1080 SUP。
  * 需要 AviSynth；点击「自动检测」或手动指定 avs2bdnxml.exe 和
    VSFilterMod.dll，路径会记住。
  * 渲染完成后会自动打开生成的 SUP，可继续逐段预览、删除、导出。
  * 这是可选外部依赖；默认内置渲染仍然开箱即用。
"""

HELP_EN = r"""Sub2Sup — Help

1. Opening a subtitle
  1. Click "Open subtitle file…" and choose the .idx file (the matching .sub is
     found automatically), or a text subtitle .ass / .ssa / .srt / .vtt /
     MicroDVD .sub, or a PGS .sup.
  2. Alternatively, drag a subtitle file into this window, or onto the
     Sub2Sup.exe icon.
  3. A lone VobSub .sub can also be opened (it has no palette; the classic
     VobSub default palette is used).
  4. Text subtitles are re-rendered with system fonts (not lossless), but they
     are still previewed/deleted/exported segment by segment.
  5. SUP input is read as bitmaps and can be previewed, deleted and re-exported.

2. Preview and delete segments
  * The list shows a thumbnail, start/end time, position and size for every
    segment. "Position" is where the subtitle sits in the video frame
    (Top / Middle / Bottom / Full). Select a segment to preview it on a black
    1920×1080 frame; click "Zoom 1:1" to inspect the graphic itself.
  * To find fansub credits, set the filter to "Top only" or "Full-screen only".
  * Select one or more segments: drag vertically with the left mouse button
    for consecutive selection (Ctrl/Shift also work), then click "Remove selected"
    (or press Space / Delete / double-click). Removal is only a mark; the
    source file is never modified. Use "Restore selected", "Undo" or
    "Restore all" at any time.
  * Image editing: select a segment and click "Edit image…". Drag a box
    around the body text you want to keep, then click "Crop to selection".
    You can also select a watermark/credit and click "Erase selection" to
    make it transparent. The on-screen position is preserved; edits are
    applied on export. "Reset to original" cancels the edit for that segment.
  * Batch image editing: select multiple rows first, then click "Edit image…".
    The left panel lists the selected images (all checked by default). Choose
    "Batch crop to selection" or "Batch erase selection" to process every
    checked image at once. "Position mode" can be relative within each image
    or absolute screen coordinates; "Undo last batch" and "Batch reset to
    original" are available.
  * Merge duplicate lines: select consecutive segments (Ctrl/Shift), then
    right-click → "Merge selected (keep first)". Start/end times are merged,
    the first image is kept and the rest are marked removed; "Undo" restores.

3. Export SUP
  1. Use "Export settings…" on the left to adjust output; "Export to SUP…" on
     the right exports directly with the default/last settings.
  2. The settings dialog can change UHD/4K, frame rate, HDR, offset and output path.
  3. Enable "Always show settings" next to the buttons to open the settings
     dialog for every export (the button and Ctrl+E).
  4. Progress is shown in the status bar; the "Activity log" at the bottom
     right records loading, removals, edits, merges and every export.
  5. "File → Open output folder after export" opens the folder automatically
     when done.
  6. The resulting .sup can be muxed into a Blu-ray ISO with tsMuxeR or
     mkvmerge.

4. Shortcuts
  Ctrl+O open    Ctrl+E quick export    Ctrl+Shift+E export settings    Ctrl+Z undo
  Ctrl+G jump to time    Ctrl+M merge selected    Space remove/restore
  E edit image    PgUp/PgDn move 10 segments    drag vertically to select a range

5. What "lossless" means
  * Bitmap: the original 2-bit palette indices are re-encoded 1:1 into PGS RLE
    (no re-rendering, no scaling).
  * Timing: original 90 kHz start/end timestamps are kept; 4-bit alpha
    (0-15) is mapped exactly to 0-255.
  * Colour: palette RGB is converted to PGS YCbCr (BT.709 / BT.601 limited
    range); the rendered difference is ≤1/255.

6. FAQ
  * .sub not found: make sure the .idx and .sub share the same name and folder.
  * Wrong colours with a lone .sub: the default palette is used; open the .idx
    if you have it.
  * Nothing shows in the player: make sure the .sup is muxed as a subtitle
    track and subtitles are enabled.
  * Keep everything: simply export without removing any segment.

7. 4K / HDR discs
  * UHD discs normally use 1920×1080 PGS and the player upscales it to 4K;
    choose "UHD HDR" when exporting.
  * SDR white looks too bright in HDR. Lower the subtitle white to grey 144
    (Y≈140); the brightness preset is available in the export dialog.
  * Frame rates: 23.976 / 24 / 25 / 50 / 59.94 / 60 only.
  * "4K PGS" is experimental; some players or muxers may not accept it.

8. Checking for updates
  * On startup the app quietly checks GitHub for a newer release (at most
    once per 24 hours).
  * When one exists, a "New version vX available" button appears in the
    toolbar; you can also use Help -> Check for updates.
  * The update dialog shows the release notes, can open the release page,
    and can download and install the new build.
  * In the exe build, "Install and restart" replaces the program after it
    exits and launches the new one; when running from source it only
    downloads the file and opens its folder.

9. Text subtitles (ASS / SSA / SRT / VTT / MicroDVD)
  * Common ASS styles are supported: font, size, bold/italic/underline/
    strikeout, primary/outline/back colours, outline width, shadow, letter
    spacing (Spacing / \fsp), alignment, margins, \pos / \an, \N, \h,
    rectangular \clip / \iclip, \blur / \be and inline colour tags.
  * SRT / VTT / MicroDVD long lines wrap automatically to the frame width
    (CJK per character, Latin per word).
  * Text subtitles are re-rendered, not lossless. System fonts are used and
    a fallback font is chosen when a font is missing.
  * Drawings (\p), animation (\move / \t), rotation and karaoke colour
    changes are ignored with a warning.
  * Overlapping events are composited per time interval.
  * 4K PGS re-renders text natively at 3840×2160 instead of upscaling 1080p.

10. Advanced rendering (VSFilter, optional)
  * The built-in renderer does not support \p drawings, \move / \t animation,
    rotation or karaoke colour changes.
  * Use "File -> Advanced ASS render (VSFilter)…" to call the local
    easyavs2bdnxml + VSFilterMod + AviSynth and render the ASS to a
    1920×1080 SUP.
  * AviSynth is required. Click "Auto-detect" or specify avs2bdnxml.exe and
    VSFilterMod.dll; the paths are remembered.
  * The generated SUP is opened automatically and can be previewed, edited
    and exported segment by segment.
  * This is an optional external dependency; the built-in renderer remains
    available out of the box.
"""

ABOUT_ZH = (
    '字幕转 SUP 工具 v{version}\n\n'
    'VobSub (idx/sub) → Blu-ray PGS (.sup) 无损转换工具\n'
    '支持按段删除字幕（例如字幕组信息），再导出。\n\n'
    '位图: 1:1 重编码（不重新渲染）\n'
    '时间: 保持原始 90 kHz 时间戳\n'
    '颜色: 调色板转 YCbCr，误差 ≤1/255\n\n'
    '可直接用于 tsMuxeR / mkvmerge 等封装。'
)
ABOUT_EN = (
    'Sub2Sup v{version}\n\n'
    'VobSub (idx/sub) → Blu-ray PGS (.sup) lossless converter\n'
    'Remove unwanted segments (e.g. fansub credits) before exporting.\n\n'
    'Bitmap: re-encoded 1:1 (no re-rendering)\n'
    'Timing: original 90 kHz timestamps kept\n'
    'Colour: palette converted to YCbCr, error ≤1/255\n\n'
    'Ready for muxing with tsMuxeR / mkvmerge.'
)


def T(text: str) -> str:
    if _lang == 'zh':
        return text
    return EN.get(text, text)


def get_lang() -> str:
    return _lang


def lang_display() -> str:
    return dict(LANG_CHOICES)[_lang]


def set_lang(lang: str, save: bool = True) -> None:
    global _lang
    if lang not in dict(LANG_CHOICES):
        lang = 'zh'
    _lang = lang
    if save:
        try:
            _pref_file.parent.mkdir(parents=True, exist_ok=True)
            data = {}
            if _pref_file.exists():
                try:
                    data = json.loads(_pref_file.read_text(encoding='utf-8'))
                except Exception:
                    data = {}
            data['lang'] = lang
            _pref_file.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
        except OSError:
            pass


def _system_lang() -> str:
    try:
        import ctypes
        langid = ctypes.windll.kernel32.GetUserDefaultUILanguage()
        return 'zh' if (langid & 0x3FF) == 0x04 else 'en'
    except Exception:
        return 'zh'


def init_lang(forced: str | None = None) -> str:
    global _lang
    if forced in ('zh', 'en'):
        set_lang(forced)
        return _lang
    try:
        if _pref_file.exists():
            data = json.loads(_pref_file.read_text(encoding='utf-8'))
            lang = data.get('lang')
            if lang in ('zh', 'en'):
                _lang = lang
                return _lang
    except Exception:
        pass
    _lang = _system_lang()
    return _lang


def help_text() -> str:
    return HELP_ZH if _lang == 'zh' else HELP_EN


def about_text(version: str) -> str:
    text = ABOUT_ZH if _lang == 'zh' else ABOUT_EN
    return text.format(version=version)
