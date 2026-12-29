"""配图的画法。所有图按手机 360 宽设计，字号不小于 13；颜色只用 JR Craft 变量。"""
import html
import unicodedata

W = 360
CSS = """
.hxf{margin:28px 0;padding:16px 12px;border:1px solid var(--jc-hairline,#efe8da);border-radius:20px;background:var(--jc-canvas,#fffef7);color:var(--jc-ink,#1f1b2d)}
.hxf svg{display:block;width:100%;max-width:560px;height:auto;margin:0 auto}
.hxf svg text{font-family:inherit;fill:var(--jc-ink,#1f1b2d)}
.hxf .s{fill:var(--jc-slate,#6b6478)}
.hxf .b{font-weight:650}
.hxf .plain{fill:var(--jc-canvas-pure,#fff);stroke:var(--jc-slate,#6b6478)}
.hxf .coral{fill:var(--jc-wash-coral,#ffefe9);stroke:var(--jc-coral,#ff7a66)}
.hxf .sky{fill:var(--jc-wash-sky,#e8f2ff);stroke:var(--jc-sky,#5daeff)}
.hxf .mint{fill:var(--jc-wash-mint,#dcf6ec);stroke:var(--jc-mint,#3dd9a9)}
.hxf .sun{fill:var(--jc-wash-sunshine,#fff7d6);stroke:var(--jc-sunshine,#ffd43b)}
.hxf .dash{fill:none;stroke:var(--jc-slate,#6b6478);stroke-dasharray:5 5}
.hxf .f-coral{fill:var(--jc-coral,#ff7a66)}.hxf .f-sky{fill:var(--jc-sky,#5daeff)}.hxf .f-mint{fill:var(--jc-mint,#3dd9a9)}.hxf .f-sun{fill:var(--jc-sunshine,#ffd43b)}.hxf .f-line{fill:var(--jc-hairline,#efe8da)}
.hxf .ln{fill:none;stroke:var(--jc-slate,#6b6478);stroke-width:1.8;stroke-linecap:round}
.hxf .hd{fill:var(--jc-slate,#6b6478)}
.hxf figcaption{max-width:560px;margin:0 auto;padding-top:12px;font-size:13px;line-height:1.7;color:var(--jc-slate,#6b6478)}
.hxf-t{position:relative;display:flex;flex-wrap:wrap;gap:8px;margin:0 auto 14px;max-width:560px}
.hxf-t>input{position:absolute;opacity:0;width:1px;height:1px}
.hxf-t>label{padding:9px 14px;border:1px solid var(--jc-slate,#6b6478);border-radius:999px;font-size:14px;line-height:1.4;cursor:pointer;background:var(--jc-canvas-pure,#fff)}
.hxf-t>input:checked+label{background:var(--jc-ink,#1f1b2d);color:var(--jc-canvas-pure,#fff);border-color:var(--jc-ink,#1f1b2d)}
.hxf-t>input:focus-visible+label{outline:3px solid var(--jc-focus,#2563d6);outline-offset:2px}
.hxf-p{display:none;flex-basis:100%;order:9;margin-top:6px}
.hxf-p>.n{margin:10px 0 0;font-size:14px;line-height:1.75}
@media(max-width:600px){.hxf{margin:28px -14px;padding:14px 6px}.hxf figcaption,.hxf-p>.n,.hxf-t{padding-left:8px;padding-right:8px}.hxf-p{margin-left:-8px;margin-right:-8px}}
""" + "".join(
    f".hxf-t>input:nth-of-type({i}):checked~.hxf-p:nth-of-type({i}){{display:block}}\n" for i in range(1, 9)
)


def width(text, size):
    return sum(size if unicodedata.east_asian_width(c) in "WF" else size * 0.58 for c in text)


class Svg:
    def __init__(self, height, alt):
        self.h, self.alt, self.out = height, alt, []
        self.arrows = False

    def text(self, x, y, s, size=14, anchor="middle", cls=""):
        w = width(s, size)
        left = {"middle": x - w / 2, "start": x, "end": x - w}[anchor]
        if left < 1 or left + w > W - 1 or y > self.h:
            raise ValueError(f"文字出界：{s}（{left:.0f} 到 {left + w:.0f}，y={y}）")
        c = f' class="{cls}"' if cls else ""
        self.out.append(f'<text x="{x:g}" y="{y:g}" font-size="{size}" text-anchor="{anchor}"{c}>{html.escape(s)}</text>')
        return self

    def box(self, x, y, w, h, lines="", tone="plain", size=14, sub=13.5, r=12):
        """lines 第一行粗体，其余是小字说明。"""
        if x < 1 or x + w > W - 1 or y + h > self.h:
            raise ValueError(f"方框出界：{lines}")
        self.out.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" class="{tone}" stroke-width="1.6"/>')
        lines = [lines] if isinstance(lines, str) else list(lines)
        lines = [line for line in lines if line]
        if not lines:
            return self
        gap = 5
        total = size + (len(lines) - 1) * (sub + gap)
        if total > h - 6:
            raise ValueError(f"方框太矮：{lines}")
        base = y + (h - total) / 2 + size * 0.86
        for i, line in enumerate(lines):
            s = size if i == 0 else sub
            if width(line, s) > w - 8:
                raise ValueError(f"文字超出方框：{line}（{width(line, s):.0f} > {w - 8}）")
            self.text(x + w / 2, base + (0 if i == 0 else i * (sub + gap)), line, s, cls="b" if i == 0 else "s")
        return self

    def arrow(self, *points, dash=False):
        """折线加箭头，点写成 x1, y1, x2, y2 …"""
        pts = list(zip(points[::2], points[1::2]))
        (x1, y1), (x2, y2) = pts[-2:]
        d = max(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5, 0.01)
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        pts[-1] = (x2 - ux * 6, y2 - uy * 6)
        path = "M" + "L".join(f"{x:g} {y:g}" for x, y in pts)
        extra = ' stroke-dasharray="5 5"' if dash else ""
        self.out.append(f'<path d="{path}" class="ln"{extra}/>')
        a = (x2 - ux * 8 - uy * 5, y2 - uy * 8 + ux * 5)
        b = (x2 - ux * 8 + uy * 5, y2 - uy * 8 - ux * 5)
        self.out.append(f'<path d="M{x2:g} {y2:g}L{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}Z" class="hd"/>')
        return self

    def line(self, x1, y1, x2, y2, dash=False):
        extra = ' stroke-dasharray="5 5"' if dash else ""
        self.out.append(f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" class="ln"{extra}/>')
        return self

    def bar(self, x, y, w, h, color, r=4):
        self.out.append(f'<rect x="{x:g}" y="{y:g}" width="{max(w, 0.5):.1f}" height="{h:g}" rx="{r}" class="f-{color}"/>')
        return self

    def circle(self, x, y, r, tone):
        self.out.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" class="{tone}" stroke-width="1.6"/>')
        return self

    def cross(self, x, y, r=9):
        self.out.append(f'<path d="M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}" stroke="var(--jc-coral-deep,#c63d29)" stroke-width="4" stroke-linecap="round" fill="none"/>')
        return self

    def render(self):
        return f'<svg viewBox="0 0 {W} {self.h}" role="img" aria-label="{html.escape(self.alt)}">{"".join(self.out)}</svg>'


def still(svg, caption):
    return f"{svg.render()}<figcaption>{html.escape(caption)}</figcaption>"


def tabs(name, panels, caption):
    """panels：[(按钮文字, Svg, 说明)]。只靠单选框切换，没有脚本也能用，键盘左右键可切。"""
    head, body = [], []
    for i, (label, svg, note) in enumerate(panels, 1):
        key = f"hxf-{name}-{i}"
        checked = " checked" if i == 1 else ""
        head.append(f'<input type="radio" name="hxf-{name}" id="{key}"{checked}><label for="{key}">{html.escape(label)}</label>')
        body.append(f'<div class="hxf-p">{svg.render()}<p class="n">{html.escape(note)}</p></div>')
    return f'<div class="hxf-t">{"".join(head)}{"".join(body)}</div><figcaption>{html.escape(caption)}</figcaption>'
