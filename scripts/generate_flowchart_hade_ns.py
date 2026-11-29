#!/usr/bin/env python3
"""Compact flowchart of the HADE-NS algorithm, written to figures/fig_flowchart_hade_ns.png."""
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

BG = '#ffffff'
INK = '#1f1f1f'
C_INIT, C_LOOP, C_RETURN = '#e3e7ec', '#fde3b8', '#e3e7ec'
C_TRIAL, C_INNER, C_SELECT = '#d6e6f5', '#ffffff', '#d5ecd4'
C_ADAPT, C_CHECK, C_LOCAL, C_NEXT = '#d6e6f5', '#fde3b8', '#f4d6d2', '#d6e6f5'

fig, ax = plt.subplots(figsize=(6.0, 8.6), dpi=300)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, 10.2)
ax.set_ylim(1.6, 14.9)
ax.axis('off')
FONT = dict(family='serif', color=INK, ha='center', va='center')


def box(cx, cy, w, h, text, color, rounded=False, size=9):
    if rounded:
        patch = FancyBboxPatch((cx - w / 2 + 0.12, cy - h / 2 + 0.12), w - 0.24, h - 0.24,
                               boxstyle='round,pad=0.12', facecolor=color, edgecolor=INK, linewidth=1.1)
    else:
        patch = Rectangle((cx - w / 2, cy - h / 2), w, h, facecolor=color, edgecolor=INK, linewidth=1.1)
    ax.add_patch(patch)
    if text:
        ax.text(cx, cy, text, fontsize=size, **FONT)


def diamond(cx, cy, w, h, text, color, size=9):
    ax.add_patch(Polygon([(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)],
                         closed=True, facecolor=color, edgecolor=INK, linewidth=1.1))
    ax.text(cx, cy, text, fontsize=size, **FONT)


def path(points, arrow=True):
    xs, ys = zip(*points)
    ax.plot(xs[:-1] if arrow and len(points) > 2 else xs, ys[:-1] if arrow and len(points) > 2 else ys,
            color=INK, linewidth=1.1, solid_capstyle='butt')
    if arrow:
        ax.annotate('', xy=points[-1], xytext=points[-2],
                    arrowprops=dict(arrowstyle='-|>', color=INK, linewidth=1.1, shrinkA=0, shrinkB=0))


def label(x, y, text):
    ax.text(x, y, text, fontsize=8, **FONT)


X, XL, XR, XBACK = 4.6, 1.75, 8.3, 9.9

box(X, 14.2, 3.8, 0.8, 'Initialize population\n(repair, evaluate, archive)', C_INIT, rounded=True, size=8.5)
diamond(X, 12.7, 2.7, 1.3, 'for g = 1\nto G', C_LOOP)
box(XR, 11.2, 2.6, 0.9, 'Return archive\n(Pareto front)', C_RETURN, rounded=True)

box(X, 10.85, 4.2, 1.3, '', C_TRIAL)
ax.text(X, 11.2, 'Generate trials', fontsize=9, **FONT)
box(X - 1.0, 10.6, 1.85, 0.5, 'DE/rand/1/bin', C_INNER, size=7.5)
box(X + 1.0, 10.6, 1.85, 0.5, 'Adaptive F, CR', C_INNER, size=7.5)

box(X, 9.45, 4.2, 0.7, 'Repair and evaluate trials', C_ADAPT)
box(X, 8.25, 4.2, 0.95, 'Combine parents + trials,\nnondominated sort + crowding', C_SELECT, rounded=True, size=8.5)
box(X, 6.95, 4.2, 0.95, 'Adapt $\\mu_F$, $\\mu_{CR}$ from surviving\ntrials; update archive', C_ADAPT, size=8.5)
diamond(X, 5.3, 2.7, 1.3, 'mod(g, 15)\n= 0?', C_CHECK)
box(XL, 3.9, 3.0, 0.9, 'Local search on 5% of\nfeasible; update archive', C_LOCAL, size=8)
box(X, 2.4, 3.2, 0.7, 'Next generation', C_NEXT, rounded=True)

path([(X, 13.8), (X, 13.35)])
path([(X, 12.05), (X, 11.5)])
path([(X + 1.35, 12.7), (XR, 12.7), (XR, 11.65)])
path([(X, 10.2), (X, 9.8)])
path([(X, 9.1), (X, 8.73)])
path([(X, 7.77), (X, 7.43)])
path([(X, 6.47), (X, 5.95)])
path([(X - 1.35, 5.3), (XL, 5.3), (XL, 4.35)])
path([(X, 4.65), (X, 2.75)])
path([(XL, 3.45), (XL, 2.4), (X - 1.6, 2.4)])
path([(X + 1.6, 2.4), (XBACK, 2.4), (XBACK, 13.58), (X, 13.58)])

label(X - 0.35, 11.8, 'Yes')
label(6.7, 12.9, 'No')
label(2.6, 5.5, 'Yes')
label(X + 0.3, 4.3, 'No')

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'figures', 'fig_flowchart_hade_ns.png')
plt.savefig(OUT, dpi=300, bbox_inches='tight', facecolor=BG, pad_inches=0.15)
plt.close()
print(f"Flowchart saved: {OUT}")
