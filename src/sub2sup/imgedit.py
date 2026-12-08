"""Modal image editor for one subtitle segment (crop / erase)."""
from __future__ import annotations

import base64
import io
import tkinter as tk
from dataclasses import dataclass
from tkinter import messagebox, ttk

from PIL import Image, ImageDraw

from . import bitmapedit, i18n, vobsub

T = i18n.T

BG = '#f5f6f8'
CHECK_A = (58, 58, 62, 255)
CHECK_B = (86, 86, 92, 255)
SEL_COLOR = '#ff3b30'


@dataclass
class BatchItem:
    """One selectable row in the batch image-edit panel."""
    index: int
    start: int
    end: int
    thumb: bytes


class ImageEditDialog(tk.Toplevel):
    """Edit one bitmap: crop to a selection or erase a selection.

    When ``batch`` contains more than one item, a checklist of all selected
    segments is shown and the batch buttons apply the same relative (or
    absolute) operation to every checked image.
    """

    def __init__(self, parent, sub, existing=None, title='', on_save=None,
                 batch=None, load_item=None, on_batch_save=None):
        super().__init__(parent)
        self.title(title or T('图像编辑'))
        self.configure(bg=BG)
        self.transient(parent)
        self.resizable(True, True)
        self._on_save = on_save
        self._sub = sub
        self._existing = existing
        self._batch = batch or []
        self._load_item = load_item
        self._on_batch_save = on_batch_save
        self._batch_vars: dict[int, tk.BooleanVar] = {}
        self._batch_photos: list[tk.PhotoImage] = []
        self._batch_count_label = None
        self._batch_undo_btn = None
        self._last_batch = None
        self._batch_mode = None
        self._ref_index = self._batch[0].index if self._batch else None
        self._zoom = 0.8
        self._sel: tuple[float, float, float, float] | None = None
        self._drag_anchor: tuple[float, float] | None = None
        self._undo: list[tuple[Image.Image, tuple[int, int]]] = []
        self._photo = None
        self._selection_id = None
        self._changed = False
        self._reset_to_original = False

        self._original_img = bitmapedit.subtitle_image(sub)
        self._original_origin = (sub.x, sub.y)
        if existing is not None:
            self._img = bitmapedit.subtitle_image(existing)
            self._origin = (existing.x, existing.y)
        else:
            self._img = self._original_img.copy()
            self._origin = self._original_origin

        self._build()
        self.protocol('WM_DELETE_WINDOW', self._cancel)
        self.bind('<Escape>', lambda _e: self._cancel())
        self.bind('<Control-z>', lambda _e: self.undo())
        self.bind('<Control-Z>', lambda _e: self.undo())
        self.after(80, self.fit)
        self.after(100, self._grab)

    def _grab(self) -> None:
        try:
            self.grab_set()
            self.focus_force()
        except tk.TclError:
            pass

    # ------------------------------------------------------------------ ui
    def _build(self) -> None:
        top = ttk.Frame(self, padding=(12, 10, 12, 6))
        top.pack(fill='x')
        ttk.Label(top, text=T('拖动框选要保留的区域；裁剪后字幕保持原来的屏幕位置。'),
                  style='Hint.TLabel').pack(side='left')
        self.zoom_var = tk.StringVar(value=T('适应'))
        self.zoom_box = ttk.Combobox(top, textvariable=self.zoom_var, width=9,
                                     state='readonly',
                                     values=[T('适应'), '100%', '200%', '400%'])
        self.zoom_box.pack(side='right', padx=(8, 0))
        self.zoom_box.bind('<<ComboboxSelected>>', lambda _e: self._apply_zoom_choice())
        ttk.Label(top, text=T('缩放：')).pack(side='right')
        ttk.Button(top, text=T('适应'), command=self.fit).pack(side='right', padx=(0, 6))

        bottom = ttk.Frame(self, padding=(12, 0, 12, 12))
        bottom.pack(fill='x', side='bottom')
        ttk.Button(bottom, text=T('取消'), command=self._cancel).pack(side='right')
        ttk.Button(bottom, text=T('确定'), command=self._ok).pack(side='right', padx=(0, 8))
        self.status = ttk.Label(bottom, text='', style='Hint.TLabel')
        self.status.pack(side='left')

        body = ttk.Frame(self, padding=(12, 0, 12, 8))
        body.pack(fill='both', expand=True)
        if len(self._batch) > 1:
            self._build_batch_panel(body)
        left = ttk.Frame(body)
        left.pack(side='left', fill='both', expand=True)
        self.canvas = tk.Canvas(left, bg='#222226', highlightthickness=1,
                                highlightbackground='#999', xscrollcommand=self._xscroll,
                                yscrollcommand=self._yscroll)
        xsb = ttk.Scrollbar(left, orient='horizontal', command=self.canvas.xview)
        ysb = ttk.Scrollbar(left, orient='vertical', command=self.canvas.yview)
        self.canvas.configure(xscrollcommand=xsb.set, yscrollcommand=ysb.set)
        self.canvas.grid(row=0, column=0, sticky='nsew')
        ysb.grid(row=0, column=1, sticky='ns')
        xsb.grid(row=1, column=0, sticky='ew')
        left.rowconfigure(0, weight=1)
        left.columnconfigure(0, weight=1)
        self.canvas.bind('<ButtonPress-1>', self._press)
        self.canvas.bind('<B1-Motion>', self._motion)
        self.canvas.bind('<ButtonRelease-1>', self._release)
        self.canvas.bind('<Configure>', self._on_canvas_resize)

        side = ttk.Frame(body, padding=(14, 0, 0, 0))
        side.pack(side='right', fill='y')
        ttk.Label(side, text=T('选区（相对当前图像，单位像素）'),
                  style='Hint.TLabel').pack(anchor='w', pady=(0, 6))
        grid = ttk.Frame(side)
        grid.pack(anchor='w')
        self.vars = {}
        for i, key in enumerate(('x1', 'y1', 'x2', 'y2')):
            ttk.Label(grid, text=key.upper()).grid(row=i // 2, column=(i % 2) * 2,
                                                   sticky='w', padx=(0, 4), pady=3)
            var = tk.StringVar(value='0')
            ttk.Spinbox(grid, textvariable=var, from_=0, to=99999, width=7).grid(
                row=i // 2, column=(i % 2) * 2 + 1, sticky='w', padx=(0, 10), pady=3)
            self.vars[key] = var
        ttk.Button(side, text=T('按坐标选中'), command=self._select_from_fields).pack(
            anchor='w', pady=(6, 4))
        ttk.Separator(side).pack(fill='x', pady=8)
        self.btn_crop = ttk.Button(side, text=T('裁剪到选区'), command=self.crop)
        self.btn_crop.pack(fill='x', pady=3)
        self.btn_erase = ttk.Button(side, text=T('擦除选区（变透明）'), command=self.erase)
        self.btn_erase.pack(fill='x', pady=3)
        ttk.Button(side, text=T('整图选区'), command=self.select_all).pack(fill='x', pady=3)
        ttk.Separator(side).pack(fill='x', pady=8)
        ttk.Button(side, text=T('撤销 (Ctrl+Z)'), command=self.undo).pack(fill='x', pady=3)
        ttk.Button(side, text=T('重置为原始图像'), command=self.reset).pack(fill='x', pady=3)
        if len(self._batch) > 1:
            self._build_batch_controls(side)
        self.info = ttk.Label(side, text='', style='Hint.TLabel', wraplength=220,
                              justify='left')
        self.info.pack(anchor='w', pady=(12, 0))
        if not self._batch:
            ttk.Label(side, text=T('提示：擦除适合去掉角落水印；裁剪适合只保留正文。'),
                      style='Hint.TLabel', wraplength=220, justify='left').pack(
                anchor='w', pady=(8, 0))

        self.geometry(self._geometry(parent=self.master))

    # ------------------------------------------------------------- batch UI
    def _build_batch_panel(self, parent) -> None:
        outer = tk.Frame(parent, highlightbackground='#d9534f', highlightthickness=1)
        outer.pack(side='left', fill='y', padx=(0, 10))
        head = ttk.Frame(outer, padding=(6, 5))
        head.pack(fill='x')
        ttk.Label(head, text=T('批量选择的图片'), style='Info.TLabel').pack(anchor='w')
        self._batch_count_label = ttk.Label(head, text='', style='Hint.TLabel')
        self._batch_count_label.pack(anchor='w')
        wrap = ttk.Frame(outer, padding=(4, 0, 4, 4))
        wrap.pack(fill='both', expand=True)
        canvas = tk.Canvas(wrap, width=245, height=420, highlightthickness=0,
                           background='#ffffff')
        sb = ttk.Scrollbar(wrap, orient='vertical', command=canvas.yview)
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side='left', fill='both', expand=True)
        sb.pack(side='right', fill='y')
        inner = ttk.Frame(canvas)
        canvas.create_window((0, 0), window=inner, anchor='nw', width=238)

        def scrollregion(_event=None):
            canvas.configure(scrollregion=canvas.bbox('all'))

        inner.bind('<Configure>', scrollregion)
        for item in self._batch:
            row = ttk.Frame(inner, padding=(2, 2))
            row.pack(fill='x')
            var = tk.BooleanVar(value=True)
            self._batch_vars[item.index] = var
            cb = ttk.Checkbutton(row, variable=var, command=self._update_batch_count)
            cb.pack(side='left', anchor='n')
            info = ttk.Frame(row)
            info.pack(side='left', fill='x', expand=True)
            try:
                photo = tk.PhotoImage(data=base64.b64encode(item.thumb).decode('ascii'))
                self._batch_photos.append(photo)
                ttk.Label(info, image=photo).pack(anchor='w')
            except tk.TclError:
                pass
            ttk.Label(info, text=f'#{item.index:04d}  '
                                f'{vobsub.ticks_to_time(item.start)}–'
                                f'{vobsub.ticks_to_time(item.end)}',
                      style='Hint.TLabel').pack(anchor='w')
        btns = ttk.Frame(outer, padding=(4, 0, 4, 4))
        btns.pack(fill='x')
        ttk.Button(btns, text=T('全选'), command=lambda: self._set_all_batch(True)).pack(
            side='left', fill='x', expand=True)
        ttk.Button(btns, text=T('全不选'), command=lambda: self._set_all_batch(False)).pack(
            side='left', fill='x', expand=True, padx=(4, 0))
        self._update_batch_count()

    def _build_batch_controls(self, side) -> None:
        lf = ttk.LabelFrame(side, text=T('批量操作'), padding=(4, 4))
        lf.pack(fill='x', pady=(8, 0))
        ttk.Label(lf, text=T('位置模式：'), style='Hint.TLabel').pack(anchor='w')
        self.batch_mode = ttk.Combobox(
            lf, state='readonly', width=20,
            values=[T('图片内相对位置'), T('屏幕绝对位置')])
        self.batch_mode.current(0)
        self.batch_mode.pack(fill='x', pady=(2, 4))
        ttk.Button(lf, text=T('批量裁剪到选区'), command=self.batch_crop).pack(
            fill='x', pady=2)
        ttk.Button(lf, text=T('批量擦除选区'), command=self.batch_erase).pack(
            fill='x', pady=2)
        ttk.Button(lf, text=T('批量恢复原图'), command=self.batch_reset).pack(
            fill='x', pady=2)
        self._batch_undo_btn = ttk.Button(lf, text=T('撤销上次批量'),
                                          command=self.batch_undo, state='disabled')
        self._batch_undo_btn.pack(fill='x', pady=2)
        ttk.Label(lf, text=T('批量操作会应用到左侧勾选的图片。'),
                  style='Hint.TLabel', wraplength=210, justify='left').pack(
            anchor='w', pady=(3, 0))

    def _set_all_batch(self, value: bool) -> None:
        for var in self._batch_vars.values():
            var.set(value)
        self._update_batch_count()

    def _checked_batch(self) -> list[int]:
        return [i for i, var in self._batch_vars.items() if var.get()]

    def _update_batch_count(self) -> None:
        if self._batch_count_label is not None:
            self._batch_count_label.configure(text=T('已勾选 {count} 段').format(
                count=len(self._checked_batch())))

    # ---------------------------------------------------------- batch actions
    def _batch_rect_for(self, origin: tuple[int, int], size: tuple[int, int],
                        sel: tuple[float, float, float, float] | None = None,
                        ref_origin: tuple[int, int] | None = None
                        ) -> tuple[int, int, int, int] | None:
        if sel is None:
            sel = self._sel
        if sel is None:
            return None
        base = ref_origin or self._origin
        x1, y1, x2, y2 = sel
        absolute = (self.batch_mode is not None and
                    self.batch_mode.get() == T('屏幕绝对位置'))
        if absolute:
            x1 += base[0] - origin[0]
            x2 += base[0] - origin[0]
            y1 += base[1] - origin[1]
            y2 += base[1] - origin[1]
        return bitmapedit.normalize_rect((x1, y1, x2, y2), *size)

    def _apply_batch(self, kind: str) -> None:
        if not self._batch or self._load_item is None or self._on_batch_save is None:
            return
        checked = self._checked_batch()
        if not checked:
            messagebox.showinfo(T('批量操作'), T('请先勾选要处理的图片'),
                                parent=self)
            return
        if self._selected_rect() is None:
            return
        selection = self._sel
        ref_origin = self._origin
        previous: dict[int, object] = {}
        changes: dict[int, object] = {}
        errors = 0
        for index in checked:
            source = self._load_item(index)
            if source is None:
                continue
            previous[index] = source if isinstance(source, bitmapedit.BitmapEdit) else None
            if index == getattr(self, '_ref_index', None):
                img, origin = self._img, self._origin
            else:
                img, origin = bitmapedit.subtitle_image(source), (source.x, source.y)
            local = self._batch_rect_for(origin, img.size, selection, ref_origin)
            if local is None:
                errors += 1
                continue
            try:
                if kind == 'crop':
                    img2, dx, dy = bitmapedit.crop_image(img, local)
                    origin = (origin[0] + dx, origin[1] + dy)
                else:
                    img2 = bitmapedit.erase_image(img, local)
                edit = bitmapedit.make_edit(source, img2, origin)
            except ValueError:
                errors += 1
                continue
            changes[index] = edit
            if index == getattr(self, '_ref_index', None):
                self._img = bitmapedit.subtitle_image(edit)
                self._origin = (edit.x, edit.y)
                self._sel = None
                self._sync_changed()
                self._draw()
        if not changes:
            messagebox.showwarning(T('批量操作'), T('没有可处理的图片'),
                                   parent=self)
            return
        self._on_batch_save(changes)
        self._last_batch = previous
        if self._batch_undo_btn is not None:
            self._batch_undo_btn.configure(state='normal')
        if getattr(self, '_ref_index', None) in changes:
            self._changed = False
        msg = T('已批量处理 {count} 段').format(count=len(changes))
        if errors:
            msg += '，' + T('跳过 {count} 段').format(count=errors)
        self.status.configure(text=msg)

    def batch_crop(self) -> None:
        self._apply_batch('crop')

    def batch_erase(self) -> None:
        self._apply_batch('erase')

    def batch_reset(self) -> None:
        if not self._batch or self._on_batch_save is None or self._load_item is None:
            return
        checked = self._checked_batch()
        if not checked:
            return
        previous = {}
        for index in checked:
            source = self._load_item(index)
            previous[index] = source if isinstance(source, bitmapedit.BitmapEdit) else None
        if not messagebox.askyesno(T('批量操作'),
                                   T('将所选 {count} 段恢复为原始图像？').format(
                                       count=len(checked)), parent=self):
            return
        self._on_batch_save({i: None for i in checked})
        self._last_batch = previous
        if self._batch_undo_btn is not None:
            self._batch_undo_btn.configure(state='normal')
        if getattr(self, '_ref_index', None) in checked:
            src = self._load_item(self._ref_index)
            if src is not None:
                self._img = bitmapedit.subtitle_image(src)
                self._origin = (src.x, src.y)
                self._sel = None
                self._changed = False
                self._draw()
        self.status.configure(text=T('已恢复 {count} 段原图').format(count=len(checked)))

    def batch_undo(self) -> None:
        previous = self._last_batch
        if not previous or self._on_batch_save is None:
            return
        self._on_batch_save(previous)
        self._last_batch = None
        if self._batch_undo_btn is not None:
            self._batch_undo_btn.configure(state='disabled')
        if getattr(self, '_ref_index', None) in previous and self._load_item is not None:
            src = self._load_item(self._ref_index)
            if src is not None:
                self._img = bitmapedit.subtitle_image(src)
                self._origin = (src.x, src.y)
                self._sel = None
                self._draw()
        self.status.configure(text=T('已撤销上次批量操作'))

    @staticmethod
    def _geometry(parent) -> str:
        try:
            pw, ph = parent.winfo_width(), parent.winfo_height()
            px, py = parent.winfo_rootx(), parent.winfo_rooty()
        except tk.TclError:
            pw, ph, px, py = 1280, 900, 100, 100
        w = max(900, min(1500, int(pw * 0.94)))
        h = max(640, min(1000, int(ph * 0.97)))
        x = px + max(0, (pw - w) // 2)
        y = py + max(0, (ph - h) // 2)
        return f'{w}x{h}+{x}+{y}'

    def _xscroll(self, *args):
        self.canvas.xview(*args)

    def _yscroll(self, *args):
        self.canvas.yview(*args)

    # ------------------------------------------------------------- rendering
    def _checker(self, w: int, h: int) -> Image.Image:
        bg = Image.new('RGBA', (w, h), CHECK_A)
        d = ImageDraw.Draw(bg)
        step = 12
        for y in range(0, h, step):
            for x in range(0, w, step):
                if ((x // step) + (y // step)) & 1:
                    d.rectangle((x, y, x + step - 1, y + step - 1), fill=CHECK_B)
        return bg

    def _photo_image(self, image: Image.Image) -> tk.PhotoImage:
        bio = io.BytesIO()
        image.save(bio, format='PNG')
        return tk.PhotoImage(data=base64.b64encode(bio.getvalue()).decode('ascii'))

    def _draw(self) -> None:
        w, h = self._img.size
        z = max(0.02, self._zoom)
        nw, nh = max(1, round(w * z)), max(1, round(h * z))
        mode = Image.Resampling.NEAREST if z >= 1.0 else Image.Resampling.LANCZOS
        shown = self._img.resize((nw, nh), mode)
        bg = self._checker(nw, nh)
        shown = Image.alpha_composite(bg, shown).convert('RGB')
        self._photo = self._photo_image(shown)
        self.canvas.delete('img')
        self.canvas.create_image(0, 0, anchor='nw', image=self._photo, tags='img')
        self.canvas.configure(scrollregion=(0, 0, nw, nh))
        if self._sel is not None:
            self._draw_selection()
        else:
            self.canvas.delete('sel')
            self._selection_id = None
        self.info.configure(text=T('当前图像：{w}×{h} 像素\n屏幕位置：({x}, {y})\n'
                                   '缩放：{z:.0%}').format(
            w=w, h=h, x=self._origin[0], y=self._origin[1], z=z))

    def _draw_selection(self) -> None:
        if self._sel is None:
            return
        z = max(0.02, self._zoom)
        x1, y1, x2, y2 = self._sel
        coords = (x1 * z, y1 * z, x2 * z, y2 * z)
        self.canvas.delete('sel')
        self._selection_id = self.canvas.create_rectangle(
            *coords, outline=SEL_COLOR, width=2, dash=(5, 3), tags='sel')
        self.canvas.tag_raise('sel')
        for name, val in zip(('x1', 'y1', 'x2', 'y2'),
                             (x1, y1, x2, y2), strict=True):
            self.vars[name].set(str(int(round(val))))

    def _on_canvas_resize(self, _event=None) -> None:
        pass

    # ------------------------------------------------------------- selection
    def _clamp(self, x: float, y: float) -> tuple[float, float]:
        w, h = self._img.size
        return max(0.0, min(float(w), x)), max(0.0, min(float(h), y))

    def _event_pos(self, event) -> tuple[float, float]:
        z = max(0.02, self._zoom)
        return self._clamp(self.canvas.canvasx(event.x) / z,
                           self.canvas.canvasy(event.y) / z)

    def _press(self, event) -> None:
        self._drag_anchor = self._event_pos(event)
        self._sel = None
        self.canvas.delete('sel')

    def _motion(self, event) -> None:
        if self._drag_anchor is None:
            return
        x, y = self._event_pos(event)
        ax, ay = self._drag_anchor
        self._sel = (min(ax, x), min(ay, y), max(ax, x), max(ay, y))
        self._draw_selection()

    def _release(self, event) -> None:
        if self._drag_anchor is None:
            return
        self._motion(event)
        self._drag_anchor = None
        if self._sel is not None:
            x1, y1, x2, y2 = self._sel
            if x2 - x1 < 1 or y2 - y1 < 1:
                self._sel = None
                self.canvas.delete('sel')
                self._selection_id = None

    def select_all(self) -> None:
        w, h = self._img.size
        self._sel = (0, 0, w, h)
        self._draw_selection()

    def _select_from_fields(self) -> None:
        try:
            x1 = float(self.vars['x1'].get())
            y1 = float(self.vars['y1'].get())
            x2 = float(self.vars['x2'].get())
            y2 = float(self.vars['y2'].get())
        except ValueError:
            messagebox.showwarning(T('提示'), T('坐标必须是数字'), parent=self)
            return
        box = bitmapedit.normalize_rect((x1, y1, x2, y2), *self._img.size)
        if box is None:
            messagebox.showwarning(T('提示'), T('选区无效'), parent=self)
            return
        x1, y1, x2, y2 = box
        self._sel = (x1, y1, x2, y2)
        self._draw_selection()

    # ------------------------------------------------------------- operations
    def _push_undo(self) -> None:
        self._undo.append((self._img.copy(), self._origin))
        if len(self._undo) > 10:
            self._undo.pop(0)

    def _selected_rect(self) -> tuple[float, float, float, float] | None:
        if self._sel is None:
            messagebox.showwarning(T('提示'), T('请先在图像上框选一个区域'), parent=self)
            return None
        box = bitmapedit.normalize_rect(self._sel, *self._img.size)
        if box is None:
            messagebox.showwarning(T('提示'), T('选区无效'), parent=self)
            return None
        return box

    def crop(self) -> None:
        box = self._selected_rect()
        if box is None:
            return
        self._push_undo()
        self._reset_to_original = False
        self._img, dx, dy = bitmapedit.crop_image(self._img, box)
        self._origin = (self._origin[0] + dx, self._origin[1] + dy)
        self._sel = None
        self._sync_changed()
        self._draw()
        self._after_change()

    def erase(self) -> None:
        box = self._selected_rect()
        if box is None:
            return
        self._push_undo()
        self._reset_to_original = False
        self._img = bitmapedit.erase_image(self._img, box)
        self._sync_changed()
        self._draw()
        self._after_change()

    def undo(self) -> None:
        if not self._undo:
            return
        self._img, self._origin = self._undo.pop()
        self._reset_to_original = False
        self._sel = None
        self._sync_changed()
        self._draw()
        self._after_change()

    def reset(self) -> None:
        self._push_undo()
        self._reset_to_original = True
        self._img = self._original_img.copy()
        self._origin = self._original_origin
        self._sel = None
        self._sync_changed()
        self._draw()
        self._after_change()

    def _sync_changed(self) -> None:
        same = (self._origin == self._original_origin and
                self._img.tobytes() == self._original_img.tobytes())
        self._changed = not same

    def _after_change(self) -> None:
        self.status.configure(text=T('已修改，点击“确定”应用到该段') if self._changed
                              else T('未修改'))

    def _apply_zoom_choice(self) -> None:
        text = self.zoom_var.get()
        if text == T('适应'):
            self.fit()
        else:
            try:
                z = float(text.rstrip('%')) / 100.0
            except ValueError:
                return
            self._zoom = max(0.05, min(8.0, z))
            self._sel = None
            self._draw()

    def fit(self) -> None:
        cw = self.canvas.winfo_width()
        ch = self.canvas.winfo_height()
        if cw <= 20 or ch <= 20:
            cw, ch = 900, 640
        w, h = self._img.size
        z = min((cw - 24) / max(1, w), (ch - 24) / max(1, h))
        self._zoom = max(0.05, min(4.0, z))
        self.zoom_var.set(T('适应'))
        self._sel = None
        self._draw()

    # ------------------------------------------------------------- finish
    def _cancel(self) -> None:
        self.destroy()

    def _ok(self) -> None:
        if self._reset_to_original:
            if self._on_save is not None:
                self._on_save(None)
            self.destroy()
            return
        if not self._changed:
            self.destroy()
            return
        try:
            edit = bitmapedit.make_edit(self._sub, self._img, self._origin)
        except ValueError:
            messagebox.showwarning(T('提示'), T('图像已全部透明，无法保存；请撤销或重置'),
                                   parent=self)
            return
        if self._on_save is not None:
            self._on_save(edit)
        self.destroy()
