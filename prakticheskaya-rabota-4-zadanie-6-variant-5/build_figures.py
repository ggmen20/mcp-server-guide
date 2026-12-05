# -*- coding: utf-8 -*-
"""Генерация отчёта ПР-4, Задание 6, Вариант 5: DOCX + PDF + схемы."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.join(OUT, "figures")
os.makedirs(FIGDIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"

# ---------- Рисунок 1: схема окна Правового навигатора ----------
def fig_navigator():
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 5.2); ax.axis("off")
    ax.set_title("Схема окна «Правовой навигатор» (СПС КонсультантПлюс)", fontsize=11, weight="bold", pad=12)
    def box(x, y, w, h, text, fc="#eef3fb", ec="#2b5aa6", fs=8.5, bold=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.08",
                                    fc=fc, ec=ec, lw=1.4))
        ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs,
                weight="bold" if bold else "normal", linespacing=1.4)
    box(0.3, 4.35, 9.4, 0.55, "Строка поиска:  ВОЕННАЯ КАФЕДРА", fc="#fff7e0", ec="#b8860b", bold=True)
    box(0.3, 2.55, 4.4, 1.6, "Группы понятий (слева)\n• Призыв, воинский учёт\n• Образование высшее\n• …", fc="#eef3fb")
    box(5.3, 2.55, 4.4, 1.6, "Ключевые понятия (справа)\n☑ ВУЗЫ С ВОЕННЫМИ КАФЕДРАМИ,\n   ФАКУЛЬТЕТАМИ ВОЕННОГО ОБУЧЕНИЯ", fc="#e8f5e9", ec="#2e7d32", bold=True)
    box(0.3, 1.75, 4.4, 0.55, "Кнопка «Отменить выбор» (очистка «Выбраны»)", fc="#f3e5f5", ec="#6a1b9a")
    box(5.3, 1.75, 4.4, 0.55, "Кнопка «Найти в списке» → список документов", fc="#2b5aa6", ec="#2b5aa6")
    box(0.3, 0.35, 9.4, 1.05, "Список документов (только действующие и скоро вступающие в силу)\n→ Распоряжение Правительства РФ от 06.03.2008 № 275-р → Приложение с перечнем вузов", fc="#fff3e0", ec="#e65100")
    plt.tight_layout()
    p = os.path.join(FIGDIR, "fig1_navigator.png")
    plt.savefig(p, dpi=200, bbox_inches="tight"); plt.close()
    return p

# ---------- Рисунок 2: блок-схема шагов ----------
def fig_steps():
    fig, ax = plt.subplots(figsize=(10, 3.4))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3.4); ax.axis("off")
    ax.set_title("Блок-схема поиска по Правовому навигатору (Задание 6, Вариант 5)", fontsize=11, weight="bold", pad=10)
    steps = [
        "1. Открыть\nПравовой\nнавигатор",
        "2. Ввести\nВОЕННАЯ\nКАФЕДРА",
        "3. Выбрать\nключевое\nпонятие",
        "4. «Найти\nв списке»",
        "5. Открыть\n№ 275-р /\n№ 427-р",
        "6. Сохранить\nперечень\nи фрагменты",
    ]
    xs = [0.25 + i * 1.62 for i in range(6)]
    for i, (x, t) in enumerate(zip(xs, steps)):
        fc = "#2b5aa6" if i == 5 else "#eef3fb"
        tc = "white" if i == 5 else "black"
        ax.add_patch(FancyBboxPatch((x, 0.9), 1.35, 1.5, boxstyle="round,pad=0.08",
                                    fc=fc, ec="#2b5aa6", lw=1.4))
        ax.text(x + 0.675, 1.65, t, ha="center", va="center", fontsize=8, color=tc, linespacing=1.35,
                weight="bold" if i == 5 else "normal")
        if i < 5:
            ax.annotate("", xy=(xs[i+1] - 0.02, 1.65), xytext=(x + 1.37, 1.65),
                        arrowprops=dict(arrowstyle="->", color="#2b5aa6", lw=1.6))
    ax.text(5, 0.45, "Проверка статуса документа → Приложение (перечень вузов) → печать / сохранение в текстовый файл",
            ha="center", fontsize=8, style="italic", color="#444444")
    plt.tight_layout()
    p = os.path.join(FIGDIR, "fig2_steps.png")
    plt.savefig(p, dpi=200, bbox_inches="tight"); plt.close()
    return p

# ---------- Рисунок 3: хронология ----------
def fig_timeline():
    fig, ax = plt.subplots(figsize=(10, 3.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3.2); ax.axis("off")
    ax.set_title("Эволюция военной подготовки в гражданских вузах: от военных кафедр к военным учебным центрам (ВУЦ)", fontsize=10.5, weight="bold", pad=10)
    ax.plot([0.5, 9.5], [1.5, 1.5], color="#2b5aa6", lw=3, solid_capstyle="round")
    events = [
        (1.2, "2008", "Распоряжение\n№ 275-р:\n68 кафедр/ФВО\n+ 37 УВЦ"),
        (3.6, "2018–2019", "ФЗ № 309-ФЗ;\nРаспоряжение\n№ 427-р: 93 ВУЦ;\nПостановление\n№ 848"),
        (6.0, "2022", "+16 ВУЦ\n(распоряжение\n27.12.2022)"),
        (8.4, "2024", "+17 ВУЦ;\nвсего 137 ВУЦ\nв 82 регионах"),
    ]
    for x, year, text in events:
        ax.scatter([x], [1.5], s=180, color="#e65100", zorder=5, edgecolors="white", linewidths=2)
        ax.text(x, 2.55, year, ha="center", fontsize=10, weight="bold", color="#2b5aa6")
        ax.text(x, 0.55, text, ha="center", va="top", fontsize=7.8, linespacing=1.35)
    plt.tight_layout()
    p = os.path.join(FIGDIR, "fig3_timeline.png")
    plt.savefig(p, dpi=200, bbox_inches="tight"); plt.close()
    return p

f1 = fig_navigator(); f2 = fig_steps(); f3 = fig_timeline()
print("figures:", f1, f2, f3)
