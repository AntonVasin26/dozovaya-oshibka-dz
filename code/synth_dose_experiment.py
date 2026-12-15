# -*- coding: utf-8 -*-
"""Синтетическая проверка разложения источников дозовой ошибки.

Базовый эксперимент канбана метода method-lit-review (карточка c-c4c20428).

Генеративная модель (главы 2–3 диплома, линеаризация формулы (2.1)):
    dCD_i = dE_i + dT_i + dM_{f(i)} + eta_i

    dE_i  — экспозиционная доля: систематический внутрикадровый профиль
            (ортонормированный базис по координатам точки внутри кадра)
            + локальный случайный терм;
    dT_i  — термальная доля: радиальный профиль центр->край пластины
            (ортонормированный базис по радиусу);
    dM_f  — шаблонная доля: отклонение размера фотошаблона, общее для всех
            точек кадра f (вклад MEEF*DCD_FSH/M в единицах CD);
    eta_i — шум CD-измерения, сигма известна по калибровке инструмента.

Истинные значения — параметры модели (не выборочные): за счёт
ортонормированных базисов и нормировки направления коэффициентов выборочная
дисперсия реализованного систематического сигнала равна параметру sigma^2_k.

Оценка (метод моментов, только numpy):
    1. OLS: dCD ~ радиальный базис (термальная систематика)
            + базис профиля внутри кадра (экспозиционная систематика);
            выборочная дисперсия проекции на подпространство = систематические
            доли E и T (подпространства ортогональны);
    2. ANOVA по кадрам остатков OLS: межкадровая составляющая = шаблонная
       доля (несмещённая оценка sigma^2_M = (MS_b - MS_w)/n_sites),
       внутренняя MS_w -> локальная экспозиционная доля (за вычетом
       калиброванного шума измерения).

Метрика (правило вердикта зафиксировано в постановке до прогона):
    eps_k = |sigma2_hat_k - sigma2_k| / sigma2_k, k in {E, T, M};
    вердикт: supported — медиана eps_k <= 10% по всем трём источникам и
    >= 90% реализаций с правильным ранжированием вкладов;
    refuted — медиана eps любого источника > 25% или ранжирование < 50%;
    иначе open.
"""

import argparse
import json
import os

import numpy as np

# --- конструктор генератора (зафиксирован до прогона, см. постановку §3.1) ---
FIELDS_X, FIELDS_Y = 11, 11        # 121 кадр на пластине (раскладка сканера 300 мм)
SITES_X, SITES_Y = 5, 5            # 25 точек в кадре
SIGMA_E = 5.0                      # полная экспозиционная доля, нм (систематика+случайная)
SIGMA_T = 3.0                      # термальная доля (радиальная систематика), нм
SIGMA_M = 2.0                      # шаблонная доля (отклонение ФШ в единицах CD), нм
NOISE_FRACTION = 0.2               # sigma_eta = 0.2 * SIGMA_E (калиброванный шум)
SYS_FRACTION = 0.5                 # доля систематики в дисперсии E (остальное — локальный терм)
SEED_START = 0                     # стартовый seed (100 реализаций: 0..99)

N_FIELDS = FIELDS_X * FIELDS_Y
N_PER_FIELD = SITES_X * SITES_Y
N_TOTAL = N_FIELDS * N_PER_FIELD


def _orthonormal_bases(radius, u, v):
    """Центрированные ортонормированные базисы подпространств T (радиус) и E (профиль кадра).

    QR по столбцам [r, r^2 | u, v, u^2, v^2, uv]: первые 2 столбца Q порождают
    подпространство радиальных функций, следующие 5 — профиля внутри кадра;
    все 7 столбцов взаимно ортонормированы, значит выборочная дисперсия
    проекции Q_s @ a с ||a|| = sqrt(n)*sigma равна sigma^2.
    """
    raw = np.column_stack([radius, radius ** 2, u, v, u ** 2, v ** 2, u * v])
    raw = raw - raw.mean(axis=0)
    q, _ = np.linalg.qr(raw)
    return q[:, :2], q[:, 2:]


def _scaled_direction(rng, subspace, sigma):
    """Случайное направление в подпространстве, нормированное к дисперсии sigma^2."""
    d = rng.normal(0, 1, subspace.shape[1])
    d /= np.linalg.norm(d)
    return sigma * np.sqrt(N_TOTAL) * (subspace @ d)


def generate(rng, sigma_eta=None):
    """Одна реализация пластины: возвращает dCD, индексы кадров, дизайн и шум."""
    if sigma_eta is None:
        sigma_eta = NOISE_FRACTION * SIGMA_E
    fx, fy = np.meshgrid(np.arange(FIELDS_X), np.arange(FIELDS_Y), indexing="xy")
    sx, sy = np.meshgrid(np.linspace(-1, 1, SITES_X), np.linspace(-1, 1, SITES_Y), indexing="xy")

    field_idx = np.repeat(np.arange(N_FIELDS), N_PER_FIELD)
    u = np.tile(sx.ravel(), N_FIELDS)
    v = np.tile(sy.ravel(), N_FIELDS)
    wx = np.repeat(fx.ravel(), N_PER_FIELD) * 2.0 + u
    wy = np.repeat(fy.ravel(), N_PER_FIELD) * 2.0 + v
    radius = np.sqrt(wx ** 2 + wy ** 2)
    radius = radius / radius.max()

    q_t, q_e = _orthonormal_bases(radius, u, v)

    dT = _scaled_direction(rng, q_t, SIGMA_T)
    dE_sys = _scaled_direction(rng, q_e, SIGMA_E * np.sqrt(SYS_FRACTION))
    dE_rand = rng.normal(0, SIGMA_E * np.sqrt(1.0 - SYS_FRACTION), N_TOTAL)
    dM = np.repeat(rng.normal(0, SIGMA_M, N_FIELDS), N_PER_FIELD)
    eta = rng.normal(0, sigma_eta, N_TOTAL)

    dCD = dE_sys + dE_rand + dT + dM + eta
    return dCD, field_idx, radius, u, v, q_t, q_e, sigma_eta


def estimate(dCD, field_idx, q_t, q_e, sigma_eta):
    """Оценка дисперсионных компонент методом моментов."""
    X = np.column_stack([np.ones(N_TOTAL), q_t, q_e])
    beta, *_ = np.linalg.lstsq(X, dCD, rcond=None)
    resid = dCD - X @ beta

    # систематические доли: выборочная дисперсия проекции на ортонормированный базис
    var_t_sys = float(np.mean((q_t @ beta[1:3]) ** 2))
    var_e_sys = float(np.mean((q_e @ beta[3:]) ** 2))

    # ANOVA по кадрам на остатках
    ms_b, ms_w = _anova(resid, field_idx, N_PER_FIELD)
    var_m = max((ms_b - ms_w) / N_PER_FIELD, 0.0)
    var_e_rand = max(ms_w - sigma_eta ** 2, 0.0)

    return {"E": var_e_sys + var_e_rand, "T": var_t_sys, "M": var_m}


def _anova(values, group_idx, n_per_group):
    """Межгрупповая и внутригрупповая средние квадраты."""
    grand = values.mean()
    groups = np.unique(group_idx)
    ss_b = sum(n_per_group * (values[group_idx == g].mean() - grand) ** 2 for g in groups)
    ss_w = sum(((values[group_idx == g] - values[group_idx == g].mean()) ** 2).sum() for g in groups)
    df_b = len(groups) - 1
    df_w = len(values) - len(groups)
    return ss_b / df_b, ss_w / df_w


TRUTH = {
    "E": SIGMA_E ** 2,
    "T": SIGMA_T ** 2,
    "M": SIGMA_M ** 2,
}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--realizations", type=int, default=100)
    ap.add_argument("--seed-start", type=int, default=SEED_START)
    ap.add_argument("--noise-fraction", type=float, default=NOISE_FRACTION,
                    help="sigma_eta как доля от SIGMA_E; 0.2 — протокол, 0.4 — диагностика (таблица B)")
    ap.add_argument("--outdir", default=os.path.join(os.path.dirname(__file__), "out"))
    args = ap.parse_args()

    global_sigma_eta = args.noise_fraction * SIGMA_E

    eps = {k: [] for k in TRUTH}
    correct_rank = []
    components = []
    for i in range(args.realizations):
        rng = np.random.default_rng(args.seed_start + i)
        dCD, field_idx, radius, u, v, q_t, q_e, sigma_eta = generate(rng, global_sigma_eta)
        est = estimate(dCD, field_idx, q_t, q_e, sigma_eta)
        for k in TRUTH:
            eps[k].append(abs(est[k] - TRUTH[k]) / TRUTH[k])
        correct_rank.append(bool(est["E"] > est["T"] > est["M"]))
        components.append({"realization": i, "truth": TRUTH, "estimated": est})

    med = {k: float(np.median(eps[k])) for k in eps}
    iqr = {k: [float(np.percentile(eps[k], 25)), float(np.percentile(eps[k], 75))] for k in eps}
    rank_frac = float(np.mean(correct_rank))

    verdict = "open"
    if any(med[k] > 0.25 for k in med) or rank_frac < 0.50:
        verdict = "refuted"
    elif all(med[k] <= 0.10 for k in med) and rank_frac >= 0.90:
        verdict = "supported"

    summary = {
        "config": {
            "fields": N_FIELDS, "sites_per_field": N_PER_FIELD, "n_total": N_TOTAL,
            "sigma_E": SIGMA_E, "sigma_T": SIGMA_T, "sigma_M": SIGMA_M,
            "sigma_eta": global_sigma_eta, "sys_fraction_E": SYS_FRACTION,
            "noise_fraction": args.noise_fraction,
            "realizations": args.realizations, "seed_start": args.seed_start,
        },
        "median_relative_error": med,
        "iqr_relative_error": iqr,
        "ranking_correct_fraction": rank_frac,
        "verdict": verdict,
    }

    os.makedirs(args.outdir, exist_ok=True)
    with open(os.path.join(args.outdir, "synth_truth.json"), "w", encoding="utf-8") as f:
        json.dump({
            "truth_sigma2": TRUTH,
            "config": summary["config"],
            "seed_list": list(range(args.seed_start, args.seed_start + args.realizations)),
        }, f, ensure_ascii=False, indent=1)
    with open(os.path.join(args.outdir, "variance_components.json"), "w", encoding="utf-8") as f:
        json.dump(components, f, ensure_ascii=False, indent=1)
    with open(os.path.join(args.outdir, "metric_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)

    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
