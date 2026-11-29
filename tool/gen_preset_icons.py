#!/usr/bin/env python3
"""プリセットアイコン（ぷっくりフラットSVG）ジェネレータ.

「解約方法」タブ収録サービス＋固定費（クイック追加）のアイコンを assets/preset_icons/ に生成する。
方針（.claude/docs/feature-cancellation-guide.md / 開発者承認済みの対応表に従う）:
  - ブランド近似色1色の角丸タイル（下に一段濃い厚み＋上につや）
  - 中身は ShipIt English のコース絵と同じ絵柄：平らな面で塗り、下に一段濃い色の厚み、白いつや
    （2026-11-29 に線画スケッチ風から刷新。開発者承認済み）
  - ロゴ・マスコット・トレードドレスの形状は一切使わない（内容モチーフのみ）
  - flutter_svg で確実に描けるよう、clipPath・グラデーション・点線は使わない
実行: python3 tool/gen_preset_icons.py
"""
import math
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'preset_icons')

# ── 色（上面 / 厚み）。ShipIt English の CourseIcon と同じ系統 ───────────────
PAPER, PAPER_D = '#FFFFFF', '#DCD5C6'
CREAM, CREAM_D = '#FFF1C9', '#E8C77A'
INK, INK_D = '#2B3138', '#0D1117'
YEL, YEL_D = '#FFD21E', '#E0A800'
RED, RED_D = '#FF5A5F', '#D93B45'
BLU, BLU_D = '#4A9BF5', '#2F78D0'
SKY = '#8FD0FF'
GRN, GRN_D = '#3FC98A', '#27A56C'
ORG, ORG_D = '#FF8A1F', '#E4680A'
GRY, GRY_D = '#9AA3AE', '#6B7480'
LGRY = '#E3E7EC'
BRN, BRN_D = '#B07A45', '#8C5A2B'
CARD, CARD_D = '#E9B06F', '#B97C3C'   # 段ボール
PINK, PINK_D = '#FFB3CF', '#E07FA6'
MINT = '#7CF0C8'


def shade(hexcolor, k):
    r, g, b = (int(hexcolor[i:i + 2], 16) for i in (1, 3, 5))
    return '#%02X%02X%02X' % tuple(max(0, min(255, int(c * k))) for c in (r, g, b))


def edged(shapes, top, edge, d=4):
    """shapes（fill 指定なしの要素）を、d だけ下にずらした厚み色 → 上面色 の順に描く。"""
    return (f'<g fill="{edge}" transform="translate(0 {d})">{shapes}</g>'
            f'<g fill="{top}">{shapes}</g>')


def edged_stroke(path, top, edge, w, d=4):
    base = f'fill="none" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<path d="{path}" {base} stroke="{edge}" transform="translate(0 {d})"/>'
            f'<path d="{path}" {base} stroke="{top}"/>')


def stroke(path, color, w, op=1):
    return (f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')


def gloss(x, y, w, h=4, op=.45):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="#FFFFFF" opacity="{op}"/>'


def poly(cx, cy, r, n, rot=-90, inner=None):
    """正多角形（inner を渡すと星形）の path d。"""
    pts = []
    k = 2 * n if inner else n
    for i in range(k):
        rr = (inner if (inner and i % 2) else r)
        a = math.radians(rot + 360 * i / k)
        pts.append(f'{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}')
    return 'M' + ' L'.join(pts) + ' Z'


def tile(bg, body):
    # タイル自体にも下側の厚みと上のつやを付け、アイコン全体を「ぷっくり」させる
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">'
        f'<rect x="2" y="2" width="116" height="116" rx="28" fill="{shade(bg, .78)}"/>'
        f'<rect x="2" y="2" width="116" height="110" rx="28" fill="{bg}"/>'
        '<rect x="22" y="9" width="60" height="5" rx="2.5" fill="#FFFFFF" opacity=".22"/>'
        f'{body}</svg>'
    )


# ── モチーフ ───────────────────────────────────────────────────────────────
M = {}

M['smartphone'] = (
    edged('<rect x="40" y="22" width="40" height="74" rx="10"/>', INK, INK_D)
    + f'<rect x="45" y="30" width="30" height="54" rx="4" fill="{SKY}"/>'
    + f'<rect x="49" y="36" width="9" height="9" rx="2.5" fill="{YEL}"/>'
    + f'<rect x="62" y="36" width="9" height="9" rx="2.5" fill="{RED}"/>'
    + f'<rect x="49" y="49" width="9" height="9" rx="2.5" fill="{GRN}"/>'
    + f'<rect x="62" y="49" width="9" height="9" rx="2.5" fill="{ORG}"/>'
    + f'<rect x="54" y="88" width="12" height="3" rx="1.5" fill="{GRY}"/>'
    + gloss(46, 25, 10, 2.5, .35)
)

M['popcorn'] = (
    edged('<circle cx="45" cy="50" r="11"/><circle cx="60" cy="42" r="12"/>'
          '<circle cx="75" cy="50" r="11"/><circle cx="52" cy="56" r="9"/>'
          '<circle cx="68" cy="56" r="9"/>', CREAM, CREAM_D, 3)
    + edged('<path d="M36 60 H84 L77 98 Q60 102 43 98 Z"/>', PAPER, PAPER_D)
    + f'<path d="M48 60 H56 L55 100 H50 Z M64 60 H72 L70 100 H65 Z" fill="{RED}"/>'
    + edged('<rect x="32" y="56" width="56" height="10" rx="5"/>', PAPER, PAPER_D, 3)
    + gloss(53, 35, 9)
)

M['box'] = (
    edged('<rect x="30" y="50" width="60" height="44" rx="4"/>', CARD, CARD_D)
    + edged('<rect x="26" y="40" width="68" height="14" rx="4"/>', '#F3C68E', CARD_D, 3)
    + '<rect x="55" y="40" width="10" height="54" fill="#F8E3B8"/>'
    + f'<rect x="36" y="72" width="16" height="12" rx="2" fill="{PAPER}"/>'
    + f'<rect x="39" y="76" width="10" height="2" rx="1" fill="{GRY}"/>'
    + gloss(30, 43, 20, 3.5, .5)
)

M['shootingstar'] = (
    stroke('M56 66 L28 92', CREAM, 8, .9)
    + stroke('M50 56 L26 70', CREAM, 6, .55)
    + stroke('M66 76 L50 96', CREAM, 6, .55)
    + edged(f'<path d="{poly(72, 50, 24, 5, inner=11)}" stroke-width="6" '
            'stroke-linejoin="round"/>', YEL, YEL_D)
            .replace(f'fill="{YEL_D}"', f'fill="{YEL_D}" stroke="{YEL_D}"')
            .replace(f'fill="{YEL}"', f'fill="{YEL}" stroke="{YEL}"')
    + gloss(64, 36, 7, 3.5, .6)
    + f'<path d="{poly(34, 36, 6, 4, rot=0, inner=2)}" fill="{PAPER}"/>'
)

M['clapperboard'] = (
    edged('<rect x="28" y="54" width="64" height="40" rx="6"/>', PAPER, PAPER_D)
    + f'<rect x="36" y="66" width="48" height="4" rx="2" fill="{GRY}"/>'
    + f'<rect x="36" y="76" width="30" height="4" rx="2" fill="{GRY}"/>'
    + '<g transform="rotate(-14 28 50)">'
    + edged('<rect x="28" y="36" width="64" height="14" rx="4"/>', YEL, YEL_D, 3)
    + f'<path d="M40 36 h9 l-7 14 h-9 z M58 36 h9 l-7 14 h-9 z M76 36 h9 l-7 14 h-9 z" fill="{INK}"/>'
    + '</g>'
    + f'<circle cx="31" cy="52" r="3.5" fill="{GRY}"/>'
)

M['soccer'] = (
    edged('<circle cx="60" cy="62" r="31"/>', PAPER, PAPER_D, 5)
    + ''.join(stroke(f'M{60 + 9 * math.cos(math.radians(-90 + 72 * i)):.1f} '
                     f'{62 + 9 * math.sin(math.radians(-90 + 72 * i)):.1f} '
                     f'L{60 + 22 * math.cos(math.radians(-90 + 72 * i)):.1f} '
                     f'{62 + 22 * math.sin(math.radians(-90 + 72 * i)):.1f}', GRY, 3)
              for i in range(5))
    + f'<path d="{poly(60, 62, 11, 5)}" fill="{INK}"/>'
    + ''.join(f'<path d="{poly(60 + 24 * math.cos(math.radians(-90 + 72 * i)), 62 + 24 * math.sin(math.radians(-90 + 72 * i)), 6.5, 5, rot=-90 + 72 * i + 36)}" fill="{INK}"/>'
              for i in range(5))
    + gloss(44, 38, 12, 4, .0)
)

M['tv'] = (
    stroke('M52 40 L42 26', INK, 4) + stroke('M68 40 L78 26', INK, 4)
    + f'<circle cx="42" cy="26" r="4" fill="{RED}"/><circle cx="78" cy="26" r="4" fill="{RED}"/>'
    + edged('<rect x="38" y="86" width="9" height="8" rx="3"/><rect x="73" y="86" width="9" height="8" rx="3"/>', INK, INK_D, 2)
    + edged('<rect x="24" y="38" width="72" height="50" rx="12"/>', INK, INK_D)
    + f'<rect x="31" y="45" width="50" height="36" rx="7" fill="{SKY}"/>'
    + f'<circle cx="88" cy="52" r="3.5" fill="{YEL}"/><circle cx="88" cy="62" r="3.5" fill="{GRY}"/>'
    + '<path d="M36 52 l12 -4" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
)

M['remote'] = (
    edged('<rect x="42" y="20" width="36" height="80" rx="16"/>', INK, INK_D)
    + f'<circle cx="60" cy="34" r="5.5" fill="{RED}"/>'
    + f'<circle cx="60" cy="56" r="12" fill="{GRY}"/><circle cx="60" cy="56" r="5" fill="{INK}"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="3.8" fill="{c}"/>'
              for x, y, c in [(51, 76, LGRY), (60, 76, LGRY), (69, 76, LGRY),
                              (51, 86, LGRY), (60, 86, YEL), (69, 86, LGRY)])
    + gloss(48, 24, 10, 3, .3)
)

M['sparkle'] = (
    edged('<path d="M58 22 Q62 50 88 56 Q62 62 58 92 Q54 62 28 56 Q54 50 58 22 Z"/>', CREAM, CREAM_D)
    + edged('<path d="M86 72 Q87.5 82 96 84 Q87.5 86 86 96 Q84.5 86 76 84 Q84.5 82 86 72 Z"/>', YEL, YEL_D, 2)
    + edged('<path d="M32 22 Q33 29 39 30 Q33 31 32 38 Q31 31 25 30 Q31 29 32 22 Z"/>', YEL, YEL_D, 2)
    + gloss(54, 40, 4, 10, .7)
)

M['projector'] = (
    '<path d="M76 58 L98 46 L98 88 L76 76 Z" fill="#FFF3A6" opacity=".6"/>'
    + edged('<circle cx="38" cy="40" r="11"/><circle cx="62" cy="38" r="11"/>', GRY, GRY_D, 3)
    + f'<circle cx="38" cy="40" r="3.5" fill="{INK}"/><circle cx="62" cy="38" r="3.5" fill="{INK}"/>'
    + edged('<rect x="34" y="84" width="7" height="10" rx="3"/><rect x="64" y="84" width="7" height="10" rx="3"/>', INK, INK_D, 2)
    + edged('<rect x="24" y="52" width="54" height="34" rx="9"/>', PAPER, PAPER_D)
    + f'<circle cx="64" cy="69" r="12" fill="{INK}"/><circle cx="64" cy="69" r="6" fill="{SKY}"/>'
    + f'<circle cx="36" cy="64" r="3.5" fill="{RED}"/>'
    + f'<rect x="32" y="74" width="16" height="4" rx="2" fill="{LGRY}"/>'
)

M['monitor'] = (
    edged('<rect x="55" y="80" width="10" height="12"/>', GRY, GRY_D, 0)
    + edged('<rect x="40" y="90" width="40" height="7" rx="3.5"/>', GRY, GRY_D, 3)
    + edged('<rect x="22" y="28" width="76" height="54" rx="9"/>', INK, INK_D)
    + f'<rect x="28" y="34" width="64" height="42" rx="5" fill="{SKY}"/>'
    + edged('<path d="M54 45 L72 55 L54 65 Z" stroke-width="5" stroke-linejoin="round"/>', PAPER, PAPER_D, 2)
            .replace(f'fill="{PAPER}"', f'fill="{PAPER}" stroke="{PAPER}"')
            .replace(f'fill="{PAPER_D}"', f'fill="{PAPER_D}" stroke="{PAPER_D}"')
    + '<path d="M33 40 l14 -0" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
)

M['reel'] = (
    edged_stroke('M74 84 Q86 96 100 92', INK, INK_D, 10, 3)
    + edged('<circle cx="54" cy="58" r="30"/>', LGRY, GRY)
    + ''.join(f'<circle cx="{54 + 16 * math.cos(math.radians(-90 + 72 * i)):.1f}" '
              f'cy="{58 + 16 * math.sin(math.radians(-90 + 72 * i)):.1f}" r="7" fill="{INK}"/>'
              for i in range(5))
    + f'<circle cx="54" cy="58" r="4" fill="{GRY_D}"/>'
    + gloss(36, 36, 12, 3.5, .8)
)

M['parabola'] = (
    edged('<rect x="47" y="76" width="8" height="16"/>', GRY, GRY_D, 0)
    + edged('<rect x="34" y="90" width="34" height="7" rx="3.5"/>', GRY, GRY_D, 3)
    + edged('<path d="M30 36 A38 38 0 0 0 84 90 Z"/>', PAPER, PAPER_D)
    + stroke('M50 72 L72 50', GRY_D, 4)
    + f'<circle cx="74" cy="48" r="6" fill="{RED}"/>'
    + stroke('M84 32 Q92 36 94 46', YEL, 4.5)
    + stroke('M88 22 Q102 28 104 44', YEL, 4.5, .7)
)

M['satellite'] = (
    '<g transform="rotate(-28 60 60)">'
    + edged('<rect x="16" y="50" width="28" height="20" rx="3"/><rect x="76" y="50" width="28" height="20" rx="3"/>',
            '#2C55B8', '#17337A', 3)
    + stroke('M30 50 V70 M16 60 H44 M90 50 V70 M76 60 H104', '#8DB6FF', 2)
    + f'<rect x="42" y="57" width="36" height="6" fill="{GRY}"/>'
    + edged('<rect x="48" y="44" width="24" height="32" rx="5"/>', YEL, YEL_D)
    + f'<rect x="54" y="52" width="12" height="4" rx="2" fill="{YEL_D}"/>'
    + edged('<circle cx="60" cy="36" r="6"/>', PAPER, PAPER_D, 2)
    + gloss(51, 47, 8, 3, .6)
    + '</g>'
)

M['ticket'] = (
    '<g transform="rotate(-8 60 60)">'
    + edged('<path d="M24 40 H96 V54 A6 6 0 0 0 96 66 V80 H24 V66 A6 6 0 0 0 24 54 Z"/>', YEL, YEL_D)
    + ''.join(f'<circle cx="76" cy="{y}" r="2" fill="{YEL_D}"/>' for y in (46, 54, 62, 70, 76))
    + f'<path d="{poly(48, 60, 11, 5, inner=5)}" fill="{RED}"/>'
    + f'<rect x="82" y="52" width="6" height="16" rx="3" fill="{ORG}"/>'
    + gloss(30, 44, 22, 3.5, .55)
    + '</g>'
)

M['bubble'] = (
    edged('<rect x="24" y="30" width="72" height="50" rx="18"/><path d="M42 76 L34 96 L60 78 Z"/>', PAPER, PAPER_D)
    + f'<circle cx="44" cy="55" r="5.5" fill="{INK}"/><circle cx="60" cy="55" r="5.5" fill="{INK}"/>'
    + f'<circle cx="76" cy="55" r="5.5" fill="{INK}"/>'
)

M['headphones'] = (
    edged_stroke('M33 70 Q33 32 60 32 Q87 32 87 70', PAPER, PAPER_D, 9)
    + edged('<rect x="25" y="62" width="20" height="32" rx="9"/>'
            '<rect x="75" y="62" width="20" height="32" rx="9"/>', INK, INK_D)
    + f'<rect x="39" y="66" width="8" height="24" rx="4" fill="{GRY}"/>'
    + f'<rect x="73" y="66" width="8" height="24" rx="4" fill="{GRY}"/>'
    + gloss(29, 66, 8, 3, .35) + gloss(79, 66, 8, 3, .35)
)

M['note'] = (
    edged('<path d="M48 36 L88 26 V38 L48 48 Z"/>'
          '<rect x="46" y="38" width="7" height="50" rx="3"/>'
          '<rect x="82" y="30" width="7" height="48" rx="3"/>', PAPER, PAPER_D)
    + edged('<ellipse cx="41" cy="88" rx="13" ry="10" transform="rotate(-18 41 88)"/>'
            '<ellipse cx="77" cy="80" rx="13" ry="10" transform="rotate(-18 77 80)"/>', PAPER, PAPER_D)
)

M['equalizer'] = edged(
    ''.join(f'<rect x="{x}" y="{94 - h}" width="11" height="{h}" rx="5.5"/>'
            for x, h in [(26, 30), (40, 50), (54, 66), (68, 44), (82, 26)]),
    PAPER, '#2A8E99') + gloss(56, 32, 4, 14, .0)

M['crown'] = (
    edged('<path d="M28 46 L44 64 L60 36 L76 64 L92 46 L85 84 H35 Z" stroke-width="5" stroke-linejoin="round"/>',
          YEL, YEL_D)
    .replace(f'fill="{YEL_D}"', f'fill="{YEL_D}" stroke="{YEL_D}"')
    .replace(f'fill="{YEL}"', f'fill="{YEL}" stroke="{YEL}"')
    + edged('<rect x="33" y="80" width="54" height="13" rx="4"/>', YEL, YEL_D, 3)
    + edged('<circle cx="28" cy="45" r="6"/><circle cx="60" cy="34" r="6"/><circle cx="92" cy="45" r="6"/>', YEL, YEL_D, 2)
    + f'<circle cx="46" cy="86.5" r="4" fill="{BLU}"/><circle cx="60" cy="86.5" r="4" fill="{RED}"/>'
    + f'<circle cx="74" cy="86.5" r="4" fill="{GRN}"/>'
    + gloss(42, 64, 4, 12, .5)
)

M['microphone'] = (
    edged_stroke('M38 56 Q38 80 60 80 Q82 80 82 56', PAPER, PAPER_D, 6, 3)
    + edged('<rect x="57" y="80" width="6" height="10"/>', PAPER, PAPER_D, 0)
    + edged('<rect x="42" y="89" width="36" height="8" rx="4"/>', PAPER, PAPER_D, 3)
    + edged('<rect x="46" y="22" width="28" height="46" rx="14"/>', GRY, GRY_D)
    + stroke('M50 34 H70 M50 42 H70 M50 50 H70', '#C9D0D8', 3)
    + gloss(50, 26, 4, 12, .5)
)

M['robot'] = (
    edged('<rect x="57" y="24" width="6" height="16" rx="3"/>', PAPER, PAPER_D, 3)
    + edged('<circle cx="60" cy="24" r="7"/>', YEL, YEL_D, 3)
    + edged('<rect x="22" y="56" width="10" height="22" rx="5"/>'
            '<rect x="88" y="56" width="10" height="22" rx="5"/>', GRY, GRY_D, 3)
    + edged('<rect x="30" y="38" width="60" height="54" rx="16"/>', PAPER, PAPER_D)
    + f'<rect x="38" y="48" width="44" height="28" rx="10" fill="{INK}"/>'
    + f'<circle cx="51" cy="62" r="5.5" fill="{MINT}"/><circle cx="69" cy="62" r="5.5" fill="{MINT}"/>'
    + f'<path d="M52 84 q8 4 16 0" fill="none" stroke="{PAPER_D}" stroke-width="4" stroke-linecap="round"/>'
    + gloss(58, 20, 4, 3, .6)
)

M['quill'] = (
    edged('<path d="M88 22 Q60 26 46 56 Q38 74 38 86 Q52 82 64 70 Q86 48 88 22 Z"/>', PAPER, PAPER_D)
    + stroke('M84 28 Q62 52 36 92', PAPER_D, 3.5)
    + stroke('M66 44 L58 42 M58 58 L48 56 M72 52 L66 58', PAPER_D, 3)
    + edged('<path d="M38 86 L30 98 L42 92 Z"/>', INK, INK_D, 2)
    + f'<circle cx="27" cy="101" r="3" fill="{INK}"/>'
)

M['palette'] = (
    edged('<path d="M60 26 C86 26 100 44 98 62 C96 76 84 76 76 74 C68 72 64 78 68 86 '
          'C72 94 64 98 56 98 C36 96 22 80 22 62 C22 40 38 26 60 26 Z"/>', PAPER, PAPER_D)
    + ''.join(edged(f'<circle cx="{x}" cy="{y}" r="7"/>', c, cd, 2)
              for x, y, c, cd in [(42, 48, RED, RED_D), (60, 40, YEL, YEL_D),
                                  (78, 48, BLU, BLU_D), (38, 68, GRN, GRN_D)])
    + edged_stroke('M70 92 L92 70', BRN, BRN_D, 6, 2)
    + f'<path d="M66 96 L70 92 L74 96 Q70 100 66 96 Z" fill="{INK}"/>'
)

M['document'] = (
    edged('<path d="M34 22 H70 L88 40 V94 Q88 98 84 98 H38 Q34 98 34 94 Z"/>', PAPER, PAPER_D)
    + f'<path d="M70 22 V36 Q70 40 74 40 H88 Z" fill="{PAPER_D}"/>'
    + f'<rect x="42" y="34" width="20" height="6" rx="3" fill="{BLU}"/>'
    + ''.join(f'<rect x="42" y="{y}" width="{w}" height="4" rx="2" fill="{GRY}"/>'
              for y, w in [(52, 38), (62, 38), (72, 30), (82, 34)])
)

M['folder'] = (
    edged('<path d="M24 34 Q24 30 28 30 H50 L57 38 H92 Q96 38 96 42 V88 H24 Z"/>', '#F5B400', '#C98F00')
    + f'<rect x="32" y="44" width="54" height="30" rx="3" fill="{PAPER}"/>'
    + f'<rect x="38" y="50" width="26" height="4" rx="2" fill="{LGRY}"/>'
    + edged('<path d="M24 54 H96 V88 Q96 94 90 94 H30 Q24 94 24 88 Z"/>', YEL, YEL_D)
    + gloss(30, 58, 22, 3.5, .55)
)

M['cloud'] = (
    edged('<circle cx="45" cy="68" r="15"/><circle cx="62" cy="56" r="20"/>'
          '<circle cx="80" cy="69" r="14"/><rect x="34" y="66" width="56" height="20" rx="10"/>',
          PAPER, PAPER_D, 5)
    + stroke('M52 72 l8 -8 8 8 M60 64 v16', BLU, 5)
)

M['openbox'] = (
    edged('<path d="M32 56 L20 44 L46 38 L52 54 Z"/>', '#F3C68E', CARD_D, 3)
    + edged('<path d="M88 56 L100 44 L74 38 L68 54 Z"/>', '#F3C68E', CARD_D, 3)
    + f'<rect x="34" y="48" width="52" height="10" fill="{BRN_D}"/>'
    + edged('<rect x="44" y="34" width="18" height="22" rx="2"/>', PAPER, PAPER_D, 0)
    + f'<rect x="48" y="40" width="10" height="3" rx="1.5" fill="{GRY}"/>'
    + edged('<rect x="64" y="38" width="14" height="18" rx="2"/>', SKY, BLU, 0)
    + edged('<rect x="32" y="54" width="56" height="40" rx="4"/>', CARD, CARD_D)
    + gloss(38, 60, 18, 3.5, .45)
)

M['pencil_ruler'] = (
    '<g transform="rotate(40 60 60)">'
    + edged('<rect x="22" y="51" width="76" height="18" rx="3"/>', YEL, YEL_D, 3)
    + ''.join(f'<rect x="{x}" y="51" width="3" height="{h}" rx="1.5" fill="{INK}"/>'
              for x, h in [(30, 9), (39, 6), (48, 9), (57, 6), (66, 9), (75, 6), (84, 9)])
    + '</g><g transform="rotate(-40 60 60)">'
    + edged('<rect x="30" y="53" width="48" height="14" rx="2"/>', ORG, ORG_D, 3)
    + edged('<rect x="20" y="53" width="12" height="14" rx="4"/>', PINK, PINK_D, 3)
    + f'<rect x="30" y="53" width="6" height="14" fill="{GRY}"/>'
    + edged('<path d="M78 53 L96 60 L78 67 Z"/>', CREAM, CREAM_D, 3)
    + f'<path d="M90 57.7 L96 60 L90 62.3 Z" fill="{INK}"/>'
    + gloss(38, 55, 34, 3, .5)
    + '</g>'
)

M['notebook'] = (
    edged('<rect x="34" y="22" width="54" height="76" rx="7"/>', PAPER, PAPER_D)
    + f'<rect x="44" y="22" width="3" height="76" fill="{RED}" opacity=".55"/>'
    + ''.join(f'<rect x="52" y="{y}" width="28" height="4" rx="2" fill="{LGRY}"/>' for y in (40, 52, 64, 76))
    + f'<path d="M72 22 V42 L77 37 L82 42 V22 Z" fill="{RED}"/>'
    + ''.join(edged(f'<rect x="27" y="{y}" width="14" height="6" rx="3"/>', GRY, GRY_D, 2)
              for y in (32, 46, 60, 74, 86))
)

M['code'] = (
    edged('<rect x="20" y="28" width="80" height="64" rx="11"/>', PAPER, PAPER_D)
    + f'<path d="M20 39 Q20 28 31 28 H89 Q100 28 100 39 V42 H20 Z" fill="{LGRY}"/>'
    + f'<circle cx="31" cy="35" r="3" fill="{RED}"/><circle cx="40" cy="35" r="3" fill="{YEL_D}"/>'
    + f'<circle cx="49" cy="35" r="3" fill="{GRN}"/>'
    + stroke('M46 56 L36 66 L46 76 M74 56 L84 66 L74 76', BLU, 6)
    + stroke('M64 53 L56 79', ORG, 6)
)

M['gamepad'] = (
    edged('<path d="M28 58 Q29 44 43 44 H77 Q91 44 92 58 L96 82 Q97 94 86 94 Q79 94 75 86 '
          'L71 79 H49 L45 86 Q41 94 34 94 Q23 94 24 82 Z"/>', PAPER, PAPER_D)
    + f'<rect x="35" y="59" width="17" height="6" rx="3" fill="{INK}"/>'
    + f'<rect x="40.5" y="53.5" width="6" height="17" rx="3" fill="{INK}"/>'
    + f'<circle cx="77" cy="55" r="4.5" fill="{BLU}"/><circle cx="85" cy="62" r="4.5" fill="{YEL_D}"/>'
    + f'<circle cx="77" cy="69" r="4.5" fill="{GRN}"/><circle cx="69" cy="62" r="4.5" fill="{RED}"/>'
)

M['trophy'] = (
    edged_stroke('M40 42 Q24 42 28 58 Q32 70 46 68 M80 42 Q96 42 92 58 Q88 70 74 68', YEL, YEL_D, 7, 3)
    + edged('<path d="M38 32 H82 V52 Q82 76 60 78 Q38 76 38 52 Z"/>', YEL, YEL_D)
    + edged('<rect x="55" y="76" width="10" height="10"/>', YEL, YEL_D, 2)
    + edged('<rect x="42" y="86" width="36" height="12" rx="4"/>', BRN, BRN_D, 3)
    + f'<path d="{poly(60, 52, 10, 5, inner=4.4)}" fill="{ORG}"/>'
    + gloss(44, 36, 6, 18, .45)
)

M['openbook'] = (
    edged('<path d="M20 40 V92 Q42 86 60 94 Q78 86 100 92 V40 Z"/>', ORG, ORG_D)
    + edged('<path d="M60 40 Q44 30 25 34 V86 Q44 82 60 90 Z M60 40 Q76 30 95 34 V86 Q76 82 60 90 Z"/>',
            PAPER, PAPER_D, 3)
    + stroke('M33 46 Q42 44 52 48 M33 56 Q42 54 52 58 M33 66 Q42 64 52 68', LGRY, 3.5)
    + stroke('M68 48 Q78 44 87 46 M68 58 Q78 54 87 56 M68 68 Q78 64 87 66', LGRY, 3.5)
    + f'<path d="M78 34 V50 L82 46 L86 50 V33 Z" fill="{RED}"/>'
)

M['magazine'] = (
    edged('<rect x="32" y="22" width="56" height="76" rx="6"/>', PAPER, PAPER_D)
    + f'<path d="M32 38 V28 Q32 22 38 22 H82 Q88 22 88 28 V38 Z" fill="{RED}"/>'
    + f'<rect x="40" y="27" width="30" height="6" rx="3" fill="{PAPER}"/>'
    + f'<rect x="40" y="44" width="40" height="30" rx="4" fill="{SKY}"/>'
    + f'<circle cx="70" cy="53" r="5" fill="{YEL}"/>'
    + f'<path d="M40 74 L54 58 L64 68 L70 62 L80 74 Z" fill="{GRN}"/>'
    + ''.join(f'<rect x="40" y="{y}" width="{w}" height="4" rx="2" fill="{GRY}"/>' for y, w in [(80, 36), (88, 24)])
)

M['magazine_stack'] = (
    '<g transform="rotate(-10 50 62)">'
    + edged('<rect x="26" y="30" width="48" height="64" rx="6"/>', CREAM, CREAM_D)
    + f'<rect x="32" y="38" width="30" height="5" rx="2.5" fill="{ORG}"/>'
    + '</g>'
    + edged('<rect x="46" y="30" width="48" height="66" rx="6"/>', PAPER, PAPER_D)
    + f'<path d="M46 44 V36 Q46 30 52 30 H88 Q94 30 94 36 V44 Z" fill="{BLU}"/>'
    + f'<rect x="52" y="34" width="24" height="5" rx="2.5" fill="{PAPER}"/>'
    + f'<rect x="52" y="50" width="36" height="22" rx="4" fill="{PINK}"/>'
    + f'<circle cx="70" cy="61" r="6" fill="{PAPER}"/>'
    + ''.join(f'<rect x="52" y="{y}" width="{w}" height="4" rx="2" fill="{GRY}"/>' for y, w in [(78, 32), (86, 22)])
)

M['audiobook'] = (
    edged('<rect x="24" y="28" width="46" height="66" rx="6"/>', INK, INK_D)
    + f'<rect x="64" y="32" width="6" height="58" rx="2" fill="{CREAM}"/>'
    + f'<rect x="32" y="40" width="24" height="5" rx="2.5" fill="{YEL}"/>'
    + f'<rect x="32" y="50" width="16" height="4" rx="2" fill="{GRY}"/>'
    + f'<path d="M50 28 V46 L55 41 L60 46 V28 Z" fill="{RED}"/>'
    + edged_stroke('M80 48 Q88 60 80 72', PAPER, PAPER_D, 6, 3)
    + edged_stroke('M91 40 Q104 60 91 80', PAPER, PAPER_D, 6, 3)
)

M['newspaper'] = (
    edged('<rect x="82" y="38" width="16" height="56" rx="5"/>', PAPER_D, '#BDB4A2')
    + edged('<rect x="22" y="28" width="68" height="66" rx="6"/>', PAPER, PAPER_D)
    + f'<rect x="30" y="36" width="52" height="8" rx="4" fill="{INK}"/>'
    + f'<rect x="30" y="52" width="22" height="18" rx="3" fill="{SKY}"/>'
    + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="4" rx="2" fill="{GRY}"/>'
              for x, y, w in [(58, 52, 24), (58, 60, 24), (58, 68, 16), (30, 78, 52), (30, 86, 40)])
)

M['deliverybag'] = (
    edged_stroke('M48 40 Q48 26 60 26 Q72 26 72 40', INK, INK_D, 6, 3)
    + edged('<rect x="28" y="38" width="64" height="56" rx="10"/>', INK, INK_D)
    + f'<rect x="28" y="38" width="64" height="12" rx="6" fill="#3E4650"/>'
    + edged('<rect x="42" y="60" width="36" height="20" rx="5"/>', GRN, GRN_D, 2)
    + f'<path d="M58 64 L52 72 H60 L56 78 L66 69 H59 L63 64 Z" fill="{PAPER}"/>'
    + gloss(34, 41, 16, 3, .3)
)

M['gift'] = (
    edged('<ellipse cx="49" cy="40" rx="11" ry="7" transform="rotate(20 49 40)"/>'
          '<ellipse cx="71" cy="40" rx="11" ry="7" transform="rotate(-20 71 40)"/>', YEL, YEL_D, 3)
    + edged('<rect x="30" y="56" width="60" height="38" rx="4"/>', PAPER, PAPER_D)
    + edged('<rect x="25" y="45" width="70" height="14" rx="4"/>', PAPER, PAPER_D, 3)
    + f'<rect x="55" y="45" width="10" height="49" fill="{YEL}"/>'
    + f'<circle cx="60" cy="45" r="6" fill="{YEL_D}"/>'
)

M['megaphone'] = (
    edged('<rect x="46" y="66" width="9" height="20" rx="3"/>', GRY, GRY_D, 3)
    + edged('<path d="M38 50 L80 30 V90 L38 70 Z"/>', PAPER, PAPER_D)
    + edged('<ellipse cx="80" cy="60" rx="7" ry="30"/>', GRY, GRY_D, 0)
    + edged('<rect x="24" y="48" width="16" height="24" rx="5"/>', RED, RED_D)
    + stroke('M94 42 L102 36 M96 60 H106 M94 78 L102 84', YEL, 5)
)

M['gradcap'] = (
    edged('<path d="M38 52 V72 Q60 84 82 72 V52 L60 62 Z"/>', '#3A424C', INK_D)
    + edged('<path d="M60 28 L100 46 L60 64 L20 46 Z" stroke-width="4" stroke-linejoin="round"/>', INK, INK_D)
    .replace(f'fill="{INK}"', f'fill="{INK}" stroke="{INK}"')
    .replace(f'fill="{INK_D}"', f'fill="{INK_D}" stroke="{INK_D}"')
    + stroke('M60 46 L88 54 V72', YEL, 3.5)
    + edged('<rect x="84" y="70" width="8" height="14" rx="3"/>', YEL, YEL_D, 2)
    + f'<circle cx="60" cy="46" r="3.5" fill="{YEL}"/>'
    + '<path d="M40 44 L56 37" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".3"/>'
)

M['globe'] = (
    edged('<circle cx="60" cy="60" r="32"/>', BLU, BLU_D, 5)
    + edged('<path d="M40 42 Q50 34 58 40 Q62 48 54 52 Q46 54 46 64 Q38 66 34 58 Q32 48 40 42 Z"/>'
            '<path d="M68 56 Q80 52 86 62 Q88 74 76 80 Q66 76 66 68 Q62 62 68 56 Z"/>'
            '<path d="M66 32 Q74 30 80 36 Q76 40 70 39 Z"/>', GRN, GRN_D, 2)
    + '<path d="M40 38 Q46 32 54 30" fill="none" stroke="#FFFFFF" stroke-width="4" '
      'stroke-linecap="round" opacity=".5"/>'
)

M['dumbbell'] = (
    edged('<rect x="34" y="56" width="52" height="8" rx="4"/>', GRY, GRY_D, 3)
    + edged('<rect x="20" y="40" width="13" height="40" rx="5"/><rect x="87" y="40" width="13" height="40" rx="5"/>',
            INK, INK_D)
    + edged('<rect x="33" y="46" width="9" height="28" rx="3"/><rect x="78" y="46" width="9" height="28" rx="3"/>',
            INK, INK_D)
    + gloss(23, 44, 4, 14, .35) + gloss(90, 44, 4, 14, .35)
)

M['sneaker'] = (
    edged('<rect x="20" y="78" width="82" height="13" rx="6.5"/>', PAPER, PAPER_D)
    + edged('<path d="M24 80 Q22 62 32 56 L50 48 Q58 60 72 62 L90 68 Q100 72 98 80 Z"/>', ORG, ORG_D, 0)
    + f'<path d="M32 56 L50 48 Q53 53 56 55 L38 64 Q34 60 32 56 Z" fill="{INK}"/>'
    + stroke('M58 58 L64 52 M66 61 L72 55 M74 63 L80 58', PAPER, 3.5)
    + f'<path d="M86 66 Q98 70 98 80 H82 Q82 72 86 66 Z" fill="{PAPER}"/>'
    + gloss(28, 68, 18, 3.5, .5)
)

M['house'] = (
    edged('<rect x="72" y="36" width="10" height="20" rx="2"/>', RED, RED_D, 3)
    + edged('<rect x="36" y="56" width="48" height="38" rx="5"/>', PAPER, PAPER_D)
    + edged_stroke('M27 62 L60 33 L93 62', RED, RED_D, 10)
    + f'<rect x="52" y="70" width="16" height="24" rx="4" fill="{ORG}"/>'
    + f'<circle cx="64" cy="82" r="1.8" fill="{ORG_D}"/>'
    + f'<rect x="72" y="66" width="7" height="7" rx="2" fill="{BLU}"/>'
)

M['bulb'] = (
    edged('<path d="M60 26 a24 24 0 0 1 14 43.5 V76 H46 V69.5 A24 24 0 0 1 60 26 Z"/>', '#FFF8DC', '#E9C25A')
    + stroke('M53 72 V60 l7 6 7 -6 V72', ORG, 3.5)
    + edged('<rect x="45" y="78" width="30" height="7" rx="3.5"/>'
            '<rect x="47" y="87" width="26" height="7" rx="3.5"/>', GRY, GRY_D, 2)
    + edged('<rect x="54" y="96" width="12" height="5" rx="2.5"/>', INK, INK_D, 2)
    + stroke('M47 40 a16 16 0 0 1 8 -6', '#FFFFFF', 4, .65)
)

M['flame'] = (
    edged('<rect x="26" y="92" width="68" height="7" rx="3.5"/>', INK, INK_D, 3)
    + edged('<path d="M60 22 Q80 44 82 62 Q84 88 60 94 Q36 88 38 62 Q40 48 52 38 '
            'Q53 52 60 56 Q56 40 60 22 Z"/>', BLU, BLU_D)
    + f'<path d="M60 58 Q72 70 71 80 Q70 90 60 90 Q50 90 49 80 Q49 70 60 58 Z" fill="{SKY}"/>'
    + f'<path d="M60 72 Q66 78 65 84 Q63 88 60 88 Q57 88 55 84 Q54 78 60 72 Z" fill="{PAPER}"/>'
    + gloss(44, 62, 4, 12, .45)
)

M['droplet'] = (
    edged('<path d="M60 22 Q86 54 86 70 A26 26 0 0 1 34 70 Q34 54 60 22 Z"/>', '#DFF4FF', '#9CCDEB', 5)
    + f'<path d="M60 52 Q72 66 72 74 A12 12 0 0 1 48 74 Q48 66 60 52 Z" fill="{SKY}"/>'
    + '<path d="M44 66 Q44 56 52 46" fill="none" stroke="#FFFFFF" stroke-width="5" '
      'stroke-linecap="round" opacity=".9"/>'
)

M['car'] = (
    edged('<path d="M22 76 Q22 64 33 62 L44 46 Q46 42 52 42 H70 Q76 42 78 46 L89 62 '
          'Q98 64 98 76 V82 Q98 86 94 86 H26 Q22 86 22 82 Z"/>', RED, RED_D)
    + f'<path d="M48 48 H58 V62 H40 Z M64 48 H72 L80 62 H64 Z" fill="#CDEBFF"/>'
    + f'<rect x="88" y="68" width="8" height="5" rx="2.5" fill="{YEL}"/>'
    + f'<rect x="24" y="68" width="6" height="5" rx="2.5" fill="{ORG}"/>'
    + edged('<circle cx="40" cy="86" r="10"/><circle cx="80" cy="86" r="10"/>', INK, INK_D, 2)
    + f'<circle cx="40" cy="86" r="4" fill="{GRY}"/><circle cx="80" cy="86" r="4" fill="{GRY}"/>'
    + gloss(34, 66, 22, 3.5, .45)
)

M['umbrella'] = (
    edged_stroke('M60 60 V88 Q60 96 52 96 Q45 96 45 89', LGRY, GRY, 6, 2)
    + edged('<path d="M22 62 Q24 28 60 26 Q96 28 98 62 Q89 55 79 62 Q70 55 60 62 '
            'Q50 55 41 62 Q31 55 22 62 Z"/>', YEL, YEL_D)
    + f'<path d="M60 26 Q46 40 41 62 Q50 55 60 62 Q70 55 79 62 Q74 40 60 26 Z" fill="{ORG}"/>'
    + f'<circle cx="60" cy="24" r="4" fill="{INK}"/>'
    + gloss(34, 40, 4, 12, .5)
)

M['piggybank'] = (
    edged('<rect x="40" y="82" width="10" height="14" rx="4"/><rect x="68" y="82" width="10" height="14" rx="4"/>',
          PINK, PINK_D, 2)
    + edged('<ellipse cx="58" cy="66" rx="32" ry="24"/><path d="M40 48 L44 34 L54 44 Z"/>', PINK, PINK_D)
    + edged('<ellipse cx="89" cy="66" rx="8" ry="9"/>', '#FF97BC', PINK_D, 2)
    + '<circle cx="87" cy="64" r="1.8" fill="#C2557F"/><circle cx="91" cy="68" r="1.8" fill="#C2557F"/>'
    + f'<circle cx="74" cy="58" r="3" fill="{INK}"/>'
    + '<rect x="50" y="45" width="18" height="5" rx="2.5" fill="#C2557F"/>'
    + edged('<circle cx="59" cy="34" r="9"/>', YEL, YEL_D, 3)
    + f'<path d="M59 30 v8" stroke="{YEL_D}" stroke-width="3" stroke-linecap="round"/>'
    + gloss(40, 54, 14, 4, .55)
)

SERVICES = [
    ('app_store',              '#4A90D9', 'smartphone'),
    ('google_play',            '#34A853', 'smartphone'),
    ('netflix',                '#E50914', 'popcorn'),
    ('amazon_prime',           '#00A8E1', 'box'),
    ('disney_plus',            '#113CCF', 'shootingstar'),
    ('unext',                  '#1D1D1D', 'clapperboard'),
    ('dazn',                   '#232323', 'soccer'),
    ('hulu',                   '#1CE783', 'tv'),
    ('abema',                  '#00D452', 'remote'),
    ('danime',                 '#EE7700', 'sparkle'),
    ('lemino',                 '#8B5CF6', 'projector'),
    ('fod',                    '#E60012', 'monitor'),
    ('telasa',                 '#00B5AD', 'reel'),
    ('wowow',                  '#0068B7', 'parabola'),
    ('skyperfectv',            '#00A0E9', 'satellite'),
    ('dmm_tv',                 '#17153A', 'ticket'),
    ('niconico_premium',       '#252525', 'bubble'),
    ('spotify',                '#1DB954', 'headphones'),
    ('apple_music',            '#FA243C', 'note'),
    ('amazon_music',           '#46C3D0', 'equalizer'),
    ('youtube_premium',        '#FF0000', 'crown'),
    ('line_music',             '#06C755', 'microphone'),
    ('chatgpt',                '#10A37F', 'robot'),
    ('claude',                 '#DA7756', 'quill'),
    ('adobe_cc',               '#FA0F00', 'palette'),
    ('microsoft_365',          '#D83B01', 'document'),
    ('google_one',             '#4285F4', 'folder'),
    ('icloud',                 '#3693F3', 'cloud'),
    ('dropbox',                '#0061FF', 'openbox'),
    ('canva',                  '#00C4CC', 'pencil_ruler'),
    ('notion',                 '#191919', 'notebook'),
    ('github_copilot',         '#24292F', 'code'),
    ('nintendo_switch_online', '#E60012', 'gamepad'),
    ('playstation_plus',       '#00439C', 'trophy'),
    ('xbox_game_pass',         '#107C10', 'gamepad'),
    ('kindle_unlimited',       '#144E7A', 'openbook'),
    ('dmagazine',              '#CC0033', 'magazine'),
    ('rakuten_magazine',       '#BF0000', 'magazine_stack'),
    ('audible',                '#F8991C', 'audiobook'),
    ('nikkei',                 '#003A70', 'newspaper'),
    ('uber_one',               '#06C167', 'deliverybag'),
    ('lyp_premium',            '#FF0033', 'gift'),
    ('x_premium',              '#0F1419', 'megaphone'),
    ('studysapuri',            '#00A0E2', 'gradcap'),
    ('duolingo',               '#58CC02', 'globe'),
    ('chocozap',               '#FFD800', 'dumbbell'),
    ('anytime_fitness',        '#5F249F', 'sneaker'),
    ('submana_premium',        '#6E9080', 'piggybank'),
    # ── 固定費（クイック追加メニュー用。catalog.json の色と揃える）──────────
    ('rent',                   '#8D6E63', 'house'),
    ('electricity',            '#F9A825', 'bulb'),
    ('gas',                    '#EF6C00', 'flame'),
    ('water',                  '#039BE5', 'droplet'),
    ('mobile_plan',            '#5E35B1', 'smartphone'),
    ('parking',                '#546E7A', 'car'),
    ('insurance',              '#00897B', 'umbrella'),
    ('nhk',                    '#3949AB', 'tv'),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    for sid, color, motif in SERVICES:
        with open(os.path.join(OUT, f'{sid}.svg'), 'w') as f:
            f.write(tile(color, M[motif]))
    print(f'generated {len(SERVICES)} icons -> {os.path.abspath(OUT)}')


if __name__ == '__main__':
    main()
