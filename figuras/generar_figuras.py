"""Figures and LaTeX tables of the HASA final report, computed directly from the lab data.
Run with the anaconda python from any folder:  python generar_figuras.py
Outputs (same folder): fig*.pdf/.png, tab*.tex, verificacion.txt
Only pandas, numpy and matplotlib."""
import glob, json, os, re, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = os.path.dirname(os.path.abspath(__file__))
MANO = os.path.abspath(os.path.join(AQUI, "..", ".."))
DIRS = {1: os.path.join(MANO, "DATOS_LAB_2026-11-15", "actuador1")}
for n in (2, 3, 4, 5):
    DIRS[n] = os.path.join(MANO, "DATOS_LAB_2026-11-17", "actuador%d" % n)
SESION = os.path.join(MANO, "puente_mano", "sesiones", "mano_20261124_161718.csv")
METRICAS = os.path.join(MANO, "puente_mano", "sesiones", "graficas_mano_20261124_161718", "metricas.txt")

WEBER = 0.20          # Scherer et al. 2025: Weber fraction 0.20 on the forearm (JND 7.0 kPa at 35 kPa)
POS = {1: "edge", 2: "inner", 3: "center", 4: "inner", 5: "edge"}
COL = {1: "#0000CC", 2: "#CC0000", 3: "#000000", 4: "#00B0D0", 5: "#CC00CC"}   # five chambers: blue, red, black, cyan, magenta
AZUL, ROJO = "#0000CC", "#CC0000"                                                  # any two-way comparison
MK = {1: "o", 2: "s", 3: "^", 4: "D", 5: "v"}
W1 = 3.5  # IEEE single column (in)

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"], "font.size": 8,
                     "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
                     "axes.linewidth": 0.6, "lines.linewidth": 1.0, "savefig.bbox": "tight", "savefig.pad_inches": 0.02})

# Slide versions (HASA_SLIDES=1): same plots on a smaller canvas, so text and lines read on a projector.
SLIDES = bool(os.environ.get("HASA_SLIDES"))
if SLIDES:
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
                         "axes.linewidth": 0.8, "lines.linewidth": 1.4,
                         "figure.facecolor": "#F3EDE1", "axes.facecolor": "#F3EDE1", "savefig.facecolor": "#F3EDE1",
                         "text.color": "#1E1F2B", "axes.labelcolor": "#1E1F2B", "axes.edgecolor": "#1E1F2B",
                         "xtick.color": "#1E1F2B", "ytick.color": "#1E1F2B", "grid.color": "#B9CBE3"})
    # Wada tones for the slides, blues and greys only: ai indigo, asagi, sumi ink, sora blue, nezumi grey
    COL = {1: "#1D4E89", 2: "#177384", 3: "#1E1F2B", 4: "#6FA8DC", 5: "#3FA7A0"}
    AZUL, ROJO = "#1D4E89", "#177384"
    _subplots = plt.subplots
    def _subplots_slide(*a, **k):
        if "figsize" in k:
            k["figsize"] = (k["figsize"][0] * 0.72, k["figsize"][1] * 0.80)
        return _subplots(*a, **k)
    plt.subplots = _subplots_slide

def guardar(fig, nombre):
    if SLIDES:
        os.makedirs(os.path.join(AQUI, "slides"), exist_ok=True)
        fig.savefig(os.path.join(AQUI, "slides", nombre + ".png"), dpi=400)
        plt.close(fig)
        return
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(AQUI, nombre + "." + ext), dpi=300)
    plt.close(fig)

log = []
def nota(s):
    print(s); log.append(s)

# ---------------------------------------------------------------- data: step points, zero-corrected
P = {n: pd.read_csv(glob.glob(os.path.join(d, "*_puntos_cero_normalizado.csv"))[0]) for n, d in DIRS.items()}
FC = {n: ("F_banda_N" if n == 4 else "F_norm_N") for n in P}   # act4 also corrected for mounting preload

def curva_media(n, rama):
    p = P[n][P[n].rama == rama]
    return p.groupby("kpa").agg(Pc=("kpa_cam", "mean"), F=(FC[n], "mean")).reset_index()

res = {}
for n in P:
    up = P[n][P[n].rama == "carga"]
    ks = np.array([np.polyfit(g.kpa_cam, g[FC[n]], 1)[0] for _, g in up.groupby("corrida")])
    f45 = up[up.kpa == 45][FC[n]]
    cu, cd = curva_media(n, "carga"), curva_media(n, "descarga")
    k, b = np.polyfit(cu.Pc, cu.F, 1)
    nl = np.max(np.abs(cu.F - (k * cu.Pc + b))) / cu.F.max() * 100          # nonlinearity, % of full scale
    m = cu.merge(cd, on="kpa", suffixes=("_u", "_d"))
    hyst = (m.F_d - m.F_u)                                                   # unloading minus loading, same step
    res[n] = dict(k=ks.mean(), kcv=ks.std(ddof=1) / ks.mean() * 100, f45=f45.mean(), f45sd=f45.std(ddof=1),
                  nl=nl, hmax=hyst.abs().max(), hyst=pd.DataFrame({"kpa": m.kpa, "P": m.Pc_u, "dF": hyst,
                                                                   "dP": hyst / ks.mean()}))

# ---------------------------------------------------------------- Fig. 1: force vs pressure + profile
fig, ax = plt.subplots(1, 2, figsize=(W1 * 2, 2.4), gridspec_kw={"width_ratios": [1.6, 1]})
for n in P:                                     # inflating branch only: force grows with pressure
    c = curva_media(n, "carga")
    ax[0].plot(c.Pc, c.F, "-", marker=MK[n], ms=3, color=COL[n], label="Ch%d (%s)" % (n, POS[n]))
ax[0].set_xlabel("Chamber pressure (kPa)"); ax[0].set_ylabel("Blocked force (N)")
ax[0].set_xlim(8, 47); ax[0].set_ylim(0, 23); ax[0].grid(alpha=.3, lw=.4); ax[0].legend(frameon=False, loc="upper left")
ax[0].text(0.98, 0.04, "(a)", transform=ax[0].transAxes, ha="right")
xs = np.arange(1, 6)
F45 = [res[n]["f45"] for n in xs]
ax[1].bar(xs, F45, color=[COL[n] for n in xs], width=.6)
for x, f in zip(xs, F45):
    ax[1].text(x, f + .3, "%.1f" % f, ha="center", fontsize=7)
ax[1].set_xticks(xs); ax[1].set_xticklabels(["Ch%d\n%s" % (n, POS[n]) for n in xs])
ax[1].set_ylabel("Force at 45 kPa (N)"); ax[1].set_ylim(0, 23); ax[1].grid(axis="y", alpha=.3, lw=.4)
ax[1].text(0.98, 0.93, "(b)", transform=ax[1].transAxes, ha="right")
fig.tight_layout(w_pad=1.5); guardar(fig, "fig_fuerza_presion")

# ---------------------------------------------------------------- Fig. 2: hysteresis loops (one panel per chamber) + vs perceptible step
fig, axs = plt.subplots(2, 3, figsize=(W1 * 2, 3.6))
for n, a in zip(P, axs.flat):
    up, dn = curva_media(n, "carga"), curva_media(n, "descarga")
    a.plot(up.Pc, up.F, "-o", ms=2.5, color=AZUL, label="inflating")
    a.plot(dn.Pc, dn.F, "--s", ms=2.5, color=ROJO, mfc="white", label="deflating")
    a.set_title("Ch%d (%s)   max. %.2f N" % (n, POS[n], res[n]["hmax"]), fontsize=7)
    a.set_xlim(8, 47); a.set_ylim(0, 23); a.grid(alpha=.3, lw=.4)
for a in axs[1, :]: a.set_xlabel("Pressure (kPa)")
for a in axs[:, 0]: a.set_ylabel("Force (N)")
axs[0, 0].legend(frameon=False, loc="upper left")
ax = axs[1, 2]
pp = np.linspace(10, 45, 50)
ax.fill_between(pp, 0, WEBER * pp, color="#E5E5E5")
ax.plot(pp, WEBER * pp, "k-", lw=1)
ax.text(28, WEBER * 28 + .5, "smallest change felt", rotation=31, ha="center", va="bottom", fontsize=6)
for n in P:
    h = res[n]["hyst"]
    ax.plot(h.P, h.dP.abs(), "-", marker=MK[n], ms=2.5, color=COL[n], label="Ch%d" % n)
ax.set_title("Hysteresis vs. smallest change felt", fontsize=7)
ax.set_xlabel("Pressure (kPa)"); ax.set_ylabel("Hysteresis (kPa)")
ax.set_xlim(8, 47); ax.set_ylim(0, 10); ax.grid(alpha=.3, lw=.4)
ax.legend(frameon=False, fontsize=5.5, ncol=2, loc="upper left", handlelength=1.4, columnspacing=.8)
fig.tight_layout(h_pad=.8, w_pad=.8); guardar(fig, "fig_histeresis")

# ---------------------------------------------------------------- Fig. 3: pressure control in one run (chamber 3)
h = pd.read_pickle(os.path.join(DIRS[3], "ts20.pkl"))
run = h[(h.bloque == "CORRIDA") & (h.corrida == 4)].copy()
run["m"] = (run.t_s - run.t_s.iloc[0]) / 60
fig, ax = plt.subplots(figsize=(W1, 1.9))
ax.plot(run.m, run.escalon_kpa, "-", color=ROJO, lw=.9, drawstyle="steps-post", label="target pressure")
ax.plot(run.m, run.P_cam_kPa, "-", color=AZUL, lw=.6, label="pressure read by camera")
ax.set_xlabel("Time (min)"); ax.set_ylabel("Pressure (kPa)"); ax.grid(alpha=.3, lw=.4); ax.legend(frameon=False, loc="upper right")
fig.tight_layout(); guardar(fig, "fig_control_presion")
# step pressure error per chamber, SAME definition as Evidence 3 (DATOS_LAB_2026-11-15/actuador1/graficas.py):
# each step from its first third on, compressor-refill samples removed; |mean camera pressure - target|; 0 kPa excluded
err = []
for n, d in DIRS.items():
    t = pd.read_pickle(os.path.join(d, "ts20.pkl"))
    t = t[(t.bloque == "CORRIDA") & (t.rama.isin(["carga", "descarga"]))]
    for (c, paso), g in t.groupby(["corrida", "paso"]):
        u = g.iloc[len(g) // 3:]; u = u[u.compresor != 1]
        if g.escalon_kpa.iloc[0] > 0 and len(u):
            err.append(dict(n=n, e=abs(u.P_cam_kPa.mean() - g.escalon_kpa.iloc[0])))
err = pd.DataFrame(err).dropna()
E_CH = err.groupby("n").e.agg(["mean", "max"]); E_BANCO = err.e.mean()
# nonlinearity: value computed automatically by the bench software for each chamber (resumen.json), as in Evidence 3
for n, d in DIRS.items():
    res[n]["nl"] = json.load(open(glob.glob(os.path.join(d, "*_resumen.json"))[0], encoding="utf8"))["no_linealidad_pct"]

# Fig. 4 (hand-band loop) removed: it only plotted the commanded pressure; a photo of the setup is used instead

# ---------------------------------------------------------------- Tables (LaTeX, booktabs)
with open(os.path.join(AQUI, "tab_resultados.tex"), "w", encoding="utf8") as f:
    f.write("\\begin{table}[t]\n\\centering\n\\caption{Characterization of the five chambers. $F_{45}$: force at 45\\,kPa, mean $\\pm$ standard deviation of seven runs.}\n\\label{tab:resultados}\n")
    f.write("\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabular}{@{}clccccc@{}}\n\\toprule\n")
    f.write("Ch. & Position & $k$ & $k$ var. & $F_{45}$ & Nonlin. & Hyst. \\\\\n")
    f.write(" & & (N/kPa) & (\\%) & (N) & (\\%) & (N) \\\\\n\\midrule\n")
    for n in P:
        r = res[n]
        f.write("%d & %s & %.3f & %.1f & %.1f $\\pm$ %.2f & %.1f & %.2f \\\\\n" % (n, POS[n], r["k"], r["kcv"], r["f45"], r["f45sd"], r["nl"], r["hmax"]))
    f.write("\\bottomrule\n\\end{tabular}\n\\end{table}\n")

PREF = [10, 15, 20, 25, 30, 35, 40]   # 45 kPa is the turning point: no deflating branch, no hysteresis
# every error source, per chamber and per step, as equivalent pressure dF/k (kPa); the table gives the worst chamber
NL, SD = {}, {}
for n in P:
    cu = curva_media(n, "carga"); k, b = np.polyfit(cu.Pc, cu.F, 1)
    NL[n] = dict(zip(cu.kpa, np.abs(cu.F - (k * cu.Pc + b)) / k))                       # deviation from the line
    up = P[n][P[n].rama == "carga"]
    SD[n] = (up.groupby("kpa")[FC[n]].std(ddof=1) / k).to_dict()                         # run-to-run SD
H = {n: res[n]["hyst"].set_index("kpa").dP.abs().to_dict() for n in P}
if SLIDES:  # one clean panel for the H1 slide: hysteresis of each chamber against the smallest change felt
    fig, ax = _subplots(figsize=(4.2, 2.8))
    xs = np.array(PREF, float)
    ax.fill_between([8, 42], [0, 0], [WEBER * 8, WEBER * 42], color="#E6DCC8", lw=0)
    ax.plot([8, 42], [WEBER * 8, WEBER * 42], color="#1E1F2B", lw=2.6, ls="--", label="smallest change felt")
    for n in P:
        ax.plot(xs, [H[n].get(x, np.nan) for x in PREF], color=COL[n], marker=MK[n], ms=5, lw=1.6, label="Ch%d" % n)
    ax.set_xlabel("Pressure (kPa)"); ax.set_ylabel("Hysteresis (kPa)")
    ax.set_xlim(8, 42); ax.set_ylim(0, 9); ax.grid(alpha=.3)
    ax.legend(frameon=False, fontsize=7, ncol=2, loc="upper left")
    guardar(fig, "fig_h1_slide")
filas_err = [("Smallest change felt ($0.20\\,P$)", [WEBER * x for x in PREF]),
             ("Hysteresis", [max(H[n].get(x, np.nan) for n in P) for x in PREF]),
             ("Nonlinearity", [max(NL[n].get(x, np.nan) for n in P) for x in PREF]),
             ("SD across the 7 runs", [max(SD[n].get(x, np.nan) for n in P) for x in PREF]),
             ("Bench pressure error", [E_BANCO for _ in PREF])]
_paso = np.array(filas_err[0][1]); _peor = np.nanmax(np.array([r[1] for r in filas_err[1:]]), axis=0)
with open(os.path.join(AQUI, "tab_errores.tex"), "w", encoding="utf8") as f:
    f.write("\\begin{table}[t]\n\\centering\n\\caption{Largest errors of the band against the smallest change felt (kPa).}\n\\label{tab:errores}\n")
    f.write("\\footnotesize\\setlength{\\tabcolsep}{3pt}\n\\begin{tabular}{@{}l" + "c" * len(PREF) + "@{}}\n\\toprule\n")
    f.write("Pressure (kPa) & " + " & ".join(str(x) for x in PREF) + " \\\\\n\\midrule\n")
    for nom, vals in filas_err:
        f.write(nom + " & " + " & ".join(("%.2f" if v < 1 else "%.1f") % v for v in vals) + " \\\\\n")
    f.write("\\midrule\nLargest error $\\div$ change felt & " + " & ".join("%.2f" % v for v in _peor / _paso) + " \\\\\n")
    # the four errors act on the same chamber at the same time: combine them PER CHAMBER, then keep the worst chamber
    # RSS = square root of the sum of squares (independent sources, GUM); SUM = all four at their maximum, same sign
    _rss, _sum = [], []
    for x in PREF:
        v = [(H[n][x], NL[n][x], SD[n][x], E_CH.loc[n, "mean"]) for n in P]
        _rss.append(max(np.sqrt(sum(e * e for e in t)) for t in v)); _sum.append(max(sum(t) for t in v))
    f.write("RSS of errors $\\div$ change felt & " + " & ".join("%.2f" % v for v in np.array(_rss) / _paso) + " \\\\\n")
    f.write("Sum of errors $\\div$ change felt & " + " & ".join("%.2f" % v for v in np.array(_sum) / _paso) + " \\\\\n")
    f.write("\\bottomrule\n\\end{tabular}\n\\end{table}\n")
nota("  Error combinado por camara, peor camara (RSS / escalon): " + ", ".join("%d:%.2f" % (x, v) for x, v in zip(PREF, np.array(_rss) / _paso)))
nota("  Peor caso suma / escalon: " + ", ".join("%d:%.2f" % (x, v) for x, v in zip(PREF, np.array(_sum) / _paso)))
paso = np.array(filas_err[0][1]); peor = np.nanmax(np.array([r[1] for r in filas_err[1:]]), axis=0)
nota("  Margen por presion (peor error / escalon): " + ", ".join("%d:%.2f" % (x, m) for x, m in zip(PREF, peor / paso)))
nota("  Peor error total: %.2f kPa a %d kPa; SD entre corridas max %.2f kPa" % (np.nanmax(peor), PREF[int(np.nanargmax(peor))],
     max(max(SD[n].values()) for n in P)))

# finger times are reported in the text, not as a table
txt = open(METRICAS, encoding="utf8").read()
T_DED = {es: re.search(es + r"\s+cierres (\d+): media ([\d.]+) s.*?aperturas \d+: media ([\d.]+) s", txt).groups()
         for es in ("Indice", "Medio", "Anular", "Menique")}

# ---------------------------------------------------------------- Table: effects of the pressure source on acquisition
per, dur, amp, n_esc, n_cont, s_ex, s_tot, dk, dF, off, p0 = [], [], [], 0, 0, 0.0, 0.0, [], [], [], []
for n, d in DIRS.items():
    rc = json.load(open(glob.glob(os.path.join(d, "*_resumen.json"))[0], encoding="utf8"))["recargas"]
    per.append(rc["periodo_tipico_s"]); dur.append(rc["duracion_media_s"]); amp.append(rc["amplitud_media_N"])
    q = P[n]; n_esc += len(q); n_cont += int(q.contaminado.sum())
    s_ex += q.s_excluidos.sum(); s_tot += (q.s_excluidos + q.s_limpios).sum()
    kk = {}
    for lab, qq in (("all", q), ("clean", q[~q.contaminado])):
        up = qq[qq.rama == "carga"]
        kk[lab] = (np.mean([np.polyfit(g.kpa_cam, g[FC[n]], 1)[0] for _, g in up.groupby("corrida") if len(g) > 3]),
                   up[up.kpa == 45][FC[n]].mean())
    dk.append(abs(kk["clean"][0] / kk["all"][0] - 1) * 100); dF.append(abs(kk["clean"][1] - kk["all"][1]))
    off += list(q.groupby("corrida").desplaz_corrida_N.first())
    t = pd.read_pickle(os.path.join(d, "ts20.pkl")); p0.append(t[(t.bloque == "CORRIDA") & (t.escalon_kpa == 0)].P_cam_kPa.median())
F = lambda v: "%.2f" % v
rows = [
    ("1", "Regulator does not give the set pressure", "about $\\pm$2 kPa",
     "A camera reads the real pressure and the program corrects the setting",
     "%s kPa on average (max. %s kPa)" % (F(E_BANCO), F(err.e.max()))),
    ("2", "Compressor refilling the tank", "every %.0f--%.0f s, for %.0f--%.0f s. Force shakes %.1f--%.1f N" % (min(per), max(per), min(dur), max(dur), min(amp), max(amp)),
     "Refill seconds removed from each step (%.0f\\,\\%% of the recorded time). %d of the %d steps (%.0f\\,\\%%) marked for having too little clean data" % (100 * s_ex / s_tot, n_cont, n_esc, 100 * n_cont / n_esc),
     "Without the marked steps, $k$ changes $\\leq$ %.1f\\,\\%% and the force at 45 kPa, $F_{45}$, $\\leq$ %.2f N" % (max(dk), max(dF))),
    ("3", "Air left in the chamber at 0 kPa (the module cannot empty it)", "up to %.0f kPa. Zero moves $%+.2f$ to $%+.2f$ N" % (max(p0), min(off), max(off)),
     "Each run shifted so its zero matches the median of the seven runs", "Slope unchanged (varies 0.7--1.3\\,\\%)"),
    ("4", "Chamber 4 mounted pressed harder", "+1.15 N", "Curve lowered by 1.15 N", "Reported as an estimate"),
]
with open(os.path.join(AQUI, "tab_fuente.tex"), "w", encoding="utf8") as f:
    f.write("\\begin{table*}[t]\n\\centering\n\\caption{Problems of the pressure source and the mounting, and how each was handled.}\n\\label{tab:fuente}\n")
    f.write("\\begin{tabular}{@{}cL{3.3cm}L{3.6cm}L{4.6cm}L{3.6cm}@{}}\n\\toprule\nNo. & Problem & Size & What was done & Effect left on the results \\\\\n\\midrule\n")
    for r in rows:
        f.write(" & ".join(r) + " \\\\\n")
    f.write("\\bottomrule\n\\end{tabular}\n\\end{table*}\n")
nota("  Fuente de presion: recarga cada %.0f-%.0f s, %.1f-%.1f s, amplitud %.2f-%.2f N; excluido %.1f%% del tiempo; %d/%d escalones marcados; sensibilidad k<=%.1f%% F45<=%.2f N; P a 0 kPa %s; cero %+.2f..%+.2f N"
     % (min(per), max(per), min(dur), max(dur), min(amp), max(amp), 100 * s_ex / s_tot, n_cont, n_esc, max(dk), max(dF), [round(x, 1) for x in p0], min(off), max(off)))
nota("  Tiempos de dedos (cierres, cierre s, apertura s): %s" % T_DED)

# ---------------------------------------------------------------- check against Evidence 3 (Table 5, Table 4)
EV3 = {1: (19.4, .519, 1.1, 1.52, 1.9), 2: (19.9, .540, .8, 1.50, 2.7), 3: (21.0, .569, 1.3, 1.59, 3.9),
       4: (20.1, .531, 1.3, 1.31, 3.3), 5: (17.0, .428, .7, 1.32, 2.6)}
nota("VERIFICACION contra Evidence 3 (Tabla 5)        ahora | Ev3")
for n in P:
    r = res[n]; e = EV3[n]
    for nom, a, b, tol in (("F45", r["f45"], e[0], .15), ("k", r["k"], e[1], .006), ("k var %", r["kcv"], e[2], .25),
                           ("hist max", r["hmax"], e[3], .06), ("no lin %", r["nl"], e[4], .3)):
        nota("  Ch%d %-9s %7.3f | %7.3f  %s" % (n, nom, a, b, "OK" if abs(a - b) <= tol else "<-- DIFIERE"))
nota("  Error de presion del banco, definicion de Ev3 (media | max) por camara:")
for n, r in E_CH.iterrows():
    nota("    Ch%d  %.2f | %.2f kPa%s" % (n, r["mean"], r["max"], "   (Ev3: 0.27 | 0.73)" if n == 1 else ""))
nota("    5 camaras: media %.2f kPa, max %.2f kPa" % (E_BANCO, err.e.max()))
for n in P:
    nota("  Ch%d histeresis por escalon (kPa): %s" % (n, ", ".join("%g:%.1f" % (a, b) for a, b in zip(res[n]["hyst"].kpa, res[n]["hyst"].dP.abs()))))
open(os.path.join(AQUI, "verificacion.txt"), "w", encoding="utf8").write("\n".join(log))
