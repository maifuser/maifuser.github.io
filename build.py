"""Build index.html for the MAIFuser project page (static; tables are generated from the paper's numbers)."""
from pathlib import Path

HERE = Path(__file__).parent
CODE_URL = "https://github.com/seokbinyoon96/MAIFuser"
VIDEO_URL = "https://youtu.be/UbwJKM7ex6s"

# ---------------------------------------------------------------- tables (numbers from the manuscript)
T1_COLS = ["HE (NM)", "ATE (NM)", "CTE (NM)", "VE (ft)"]
T1 = [  # name, MAE x4, RMSE x4, P95 x4
    ("Transformer", 0.4836, 0.2486, 0.3608, 187.8817, 0.8171, 0.4449, 0.6854, 311.2520, 1.7441, 0.8582, 1.5190, 686.0416),
    ("FlightBERT++", 0.4717, 0.2364, 0.3609, 189.0307, 0.8315, 0.4351, 0.7085, 338.8378, 1.7797, 0.8074, 1.5775, 795.0000),
    ("Social-LSTM", 0.6749, 0.3549, 0.4915, 277.9120, 1.0803, 0.6141, 0.8888, 451.2550, 2.2437, 1.1610, 1.9391, 983.4698),
    ("Social-STGCNN", 0.6710, 0.3383, 0.5186, 303.5086, 1.1657, 0.6787, 0.9478, 463.1773, 2.5077, 1.2488, 2.1135, 1011.3900),
    ("AgentFormer", 0.4504, 0.2149, 0.3503, 221.2875, 0.7815, 0.4146, 0.6624, 352.9462, 1.6619, 0.7489, 1.4729, 769.8734),
    ("MAIFormer", 0.4608, 0.2620, 0.3247, 192.4471, 0.7355, 0.4315, 0.5956, 307.8113, 1.4996, 0.8044, 1.2844, 669.1446),
    ("MID", 0.5485, 0.2744, 0.4206, 325.9934, 0.9835, 0.5507, 0.8148, 545.3662, 2.2066, 1.0398, 1.9039, 1194.1023),
    ("MotionDiffuser (w/o guidance)", 0.4479, 0.2184, 0.3438, 220.0085, 0.7713, 0.4023, 0.6580, 373.9499, 1.6379, 0.7619, 1.4524, 840.3104),
    ("MotionDiffuser (w/ guidance)", 0.4485, 0.2192, 0.3437, 220.5975, 0.7707, 0.4027, 0.6572, 374.0897, 1.6347, 0.7642, 1.4495, 839.8806),
    ("MAIFuser (w/o guidance)", 0.3694, 0.1805, 0.2792, 173.2735, 0.6953, 0.3554, 0.5976, 314.5281, 1.4620, 0.6448, 1.3102, 728.3350),
    ("MAIFuser (w/ guidance)", 0.3710, 0.1820, 0.2798, 173.8366, 0.6968, 0.3578, 0.5979, 314.8493, 1.4668, 0.6514, 1.3109, 728.5314),
]
T2_COLS = ["minJADE@20 (NM)", "minJFDE@20 (NM)", "Energy score (NM)"]
T2 = [
    ("Social-LSTM", 0.6386, 0.7159, 0.5313),
    ("Social-STGCNN", 0.5629, 1.2118, 0.8334),
    ("AgentFormer", 0.3575, 0.6847, 0.5268),
    ("MID", 0.3698, 0.7732, 0.5472),
    ("MotionDiffuser (w/o guidance)", 0.3211, 0.5816, 0.4478),
    ("MotionDiffuser (w/ guidance)", 0.3224, 0.5825, 0.4474),
    ("MAIFuser (w/o guidance)", 0.2684, 0.5228, 0.4387),
    ("MAIFuser (w/ guidance)", 0.2700, 0.5250, 0.4397),
]
T3_COLS = ["SVR (%)", "Scene-SVR (%)", "SVS (%)"]
T3 = [
    ("Ground truth", 0.1387, 8.94, 0.00905),
    ("Transformer", 0.3173, 14.41, 0.03406),
    ("FlightBERT++", 0.2664, 12.73, 0.02822),
    ("Social-LSTM", 0.3556, 27.88, 0.04411),
    ("Social-STGCNN", 0.2935, 13.56, 0.03576),
    ("AgentFormer", 0.2513, 12.19, 0.02453),
    ("MAIFormer", 0.2167, 10.46, 0.01809),
    ("MID", 0.2460, 12.71, 0.03083),
    ("MotionDiffuser (w/o guidance)", 0.2721, 13.47, 0.02700),
    ("+ post hoc filtering", 0.0751, 4.52, 0.00398),
    ("MotionDiffuser (w/ guidance)", 0.0017, 0.36, 0.00013),
    ("MAIFuser (w/o guidance)", 0.2231, 10.52, 0.01625),
    ("+ post hoc filtering", 0.1038, 4.99, 0.00543),
    ("MAIFuser (w/ guidance)", 0.0019, 0.24, 0.00009),
]
# rows after which a group divider is drawn
T1_GROUPS, T2_GROUPS, T3_GROUPS = {8}, {5}, {0, 7, 10}


def fmt(v, col_name):
    if "VE" in col_name: return f"{v:.1f}"
    if "Scene" in col_name: return f"{v:.2f}"
    if col_name.startswith("SVS"): return f"{v:.5f}"
    return f"{v:.4f}"


def rank_marks(rows, j, skip=()):
    vals = sorted({r[j] for i, r in enumerate(rows) if i not in skip})
    return vals[0], vals[1]


def table(rows, cols, offset, groups, skip=(), cls=""):
    head = "".join(f"<th>{c}</th>" for c in cols)
    body = []
    marks = [rank_marks(rows, offset + k, skip) for k in range(len(cols))]
    for i, r in enumerate(rows):
        ours = r[0].startswith("MAIFuser")
        sub = r[0].startswith("+")
        trc = " ".join(c for c in ["ours" if ours else "", "sub" if sub else "", "gt" if i in skip else "",
                                    "div" if i in groups else ""] if c)
        tds = []
        for k, c in enumerate(cols):
            v = r[offset + k]
            best, second = marks[k]
            cc = "" if i in skip else ("best" if v == best else "second" if v == second else "")
            tds.append(f'<td class="{cc}">{fmt(v, c)}</td>' if cc else f"<td>{fmt(v, c)}</td>")
        name = r[0].replace("(w/o guidance)", '<span class="tag">w/o guidance</span>').replace(
            "(w/ guidance)", '<span class="tag g">w/ guidance</span>')
        body.append(f'<tr class="{trc}"><td class="name">{name}</td>{"".join(tds)}</tr>' if trc else
                    f'<tr><td class="name">{name}</td>{"".join(tds)}</tr>')
    return (f'<table class="res {cls}"><thead><tr><th class="name">Model</th>{head}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')


def table1():
    out = []
    for k, stat in enumerate(["MAE", "RMSE", "P95"]):
        t = table(T1, T1_COLS, 1 + 4 * k, T1_GROUPS)
        out.append(f'<div class="tview" data-stat="{stat}"{"" if k == 0 else " hidden"}>{t}</div>')
    return "".join(out)


TABLE1, TABLE2, TABLE3 = table1(), table(T2, T2_COLS, 1, T2_GROUPS), table(T3, T3_COLS, 1, T3_GROUPS, skip={0})

# ---------------------------------------------------------------- page
HOME_URL = "https://seokbinyoon96.github.io/"
SCHOLAR = "https://scholar.google.com/citations?user="
AUTHORS = [("Seokbin Yoon", 1, "tcjmyp4AAAAJ"), ("Kyungmin Kim", 2, "ldIJyuMAAAAJ"), ("Alex Zongo", 1, "mqlbZecAAAAJ"),
           ("Arsyi Aziz", 1, "L82yG80AAAAJ"), ("Taejung Kwon", 2, "MJlQCN0AAAAJ&amp;hl=en"),
           ("Keumjin Lee", 2, "GO7fwgEAAAAJ"), ("Peng Wei", 1, "1cfltHsAAAAJ")]
AUTH = ",&ensp;".join(f'<span class="au"><a href="{SCHOLAR}{g}">{n}</a><sup>{a}</sup></span>' for n, a, g in AUTHORS)

ICON = {
    "paper": '<svg viewBox="0 0 24 24"><path d="M6 2h9l5 5v15H6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M14 2v6h6M9 13h8M9 17h8" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "code": '<svg viewBox="0 0 24 24"><path d="M12 .5a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.7-.3-5.5-1.3-5.5-6 0-1.2.5-2.3 1.2-3.1-.1-.4-.5-1.6.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.7 18.3 5 18.3 5c.6 1.6.2 2.8.1 3.2.8.8 1.2 1.9 1.2 3.1 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .5z" fill="currentColor"/></svg>',
    "home": '<svg viewBox="0 0 24 24"><path d="M3 11 12 3l9 8v10h-6v-6H9v6H3z" fill="currentColor"/></svg>',
    "video": '<svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 9l5 3-5 3z" fill="currentColor"/></svg>',
}

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MAIFuser: Diffusion-Based Stochastic Multi-Agent Flight Trajectory Prediction with Safety Guidance</title>
<meta name="description" content="MAIFuser jointly generates multimodal future trajectories for all aircraft in a terminal-airspace scene and steers sampling toward separation-compliant alternatives at inference time.">
<meta property="og:title" content="MAIFuser">
<meta property="og:description" content="Diffusion-based stochastic multi-agent flight trajectory prediction with safety guidance.">
<meta property="og:image" content="https://maifuser.github.io/static/images/concept.png">
<link rel="canonical" href="https://maifuser.github.io/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'\\\\(',right:'\\\\)',display:false}}]}});"></script>
<style>
:root {{
  --ink:#1f2328; --muted:#5b6270; --line:#e4e6ea; --soft:#f6f7f9;
  --coral:#cf5f35; --coral-soft:#fbeee8; --teal:#1e8a74; --teal-soft:#e7f4f0; --blue:#3d6db5;
  --best:#e3f3e0;
}}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; }}
body {{ margin:0; color:var(--ink); background:#fff;
  font:17px/1.65 -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
a {{ color:var(--blue); text-decoration:none; }} a:hover {{ text-decoration:underline; }}
.wrap {{ max-width:1080px; margin:0 auto; padding:0 24px; }}
.narrow {{ max-width:820px; margin:0 auto; }}
section {{ padding:56px 0; }}
section.alt {{ background:var(--soft); }}
h2 {{ font-size:30px; line-height:1.2; margin:0 0 22px; letter-spacing:-.01em; }}
h3 {{ font-size:21px; margin:40px 0 12px; }}
p {{ margin:0 0 14px; }}
figure {{ margin:26px 0 8px; }}
figure img, figure video {{ width:100%; display:block; border-radius:8px; }}
figcaption {{ color:var(--muted); font-size:14.5px; line-height:1.55; margin-top:10px; }}
figcaption b {{ color:var(--ink); }}

/* hero */
header.wrap {{ padding:64px 24px 34px; text-align:center; }}
.title {{ font-size:46px; line-height:1.12; font-weight:750; letter-spacing:-.02em; margin:0; }}
.title .brand {{ color:#31569b; background-image:linear-gradient(105deg,#164780,#4b59a8 55%,#8254a0);
  background-clip:text; -webkit-background-clip:text; -webkit-text-fill-color:transparent; }}
.subtitle {{ font-size:25px; line-height:1.35; font-weight:500; color:#3a404a; margin:12px auto 26px; max-width:1000px; }}
.authors {{ font-size:18px; }} .au {{ white-space:nowrap; }} .au a {{ color:var(--blue); }}
.schools {{ display:flex; justify-content:center; align-items:center; margin:18px auto 0; }}
.schools a {{ display:flex; align-items:center; gap:12px; padding:0 22px; color:#414a58; font-size:15.5px; }}
.schools a:hover {{ text-decoration:none; }}
.schools a + a {{ border-left:1px solid #dce1e7; }}
.schools img {{ object-fit:contain; width:52px; height:40px; }}
.affil {{ color:var(--muted); font-size:15.5px; margin-top:6px; }}
.affil sup, .authors sup {{ font-size:11px; }}
.links {{ margin-top:26px; display:flex; gap:12px; justify-content:center; flex-wrap:wrap; }}
.btn {{ display:inline-flex; align-items:center; gap:8px; padding:10px 20px; border-radius:999px;
  background:var(--ink); color:#fff; font-weight:600; font-size:15.5px; }}
.btn:hover {{ text-decoration:none; background:#3a404a; }}
.btn svg, .btn img {{ width:18px; height:18px; }}
.btn.off {{ background:#8a9099; cursor:default; }}
.tldr {{ max-width:860px; margin:34px auto 0; font-size:19px; color:#30353d; }}
.tldr b {{ color:var(--coral); }}

/* stat cards */
.stats {{ display:grid; grid-template-columns:repeat(4,1fr); gap:16px; margin-top:34px; }}
.stat {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:18px 18px 16px; }}
.stat .num {{ font-size:32px; font-weight:750; letter-spacing:-.02em; line-height:1.1; }}
.stat .num.c {{ color:var(--coral); }} .stat .num.t {{ color:var(--teal); }}
.stat .lab {{ color:var(--muted); font-size:14.5px; line-height:1.45; margin-top:6px; }}

/* method */
.cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin-top:26px; }}
.card {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:18px 20px; }}
.card h4 {{ margin:0 0 6px; font-size:16.5px; }}
.card p {{ font-size:15px; line-height:1.55; color:#3a404a; margin:0; }}
.split {{ display:grid; grid-template-columns:1.05fr 1fr; gap:34px; align-items:center; margin-top:40px; }}
.eq {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:6px 16px; margin:14px 0; overflow-x:auto; }}
ol.steps {{ padding-left:22px; margin:8px 0 0; }} ol.steps li {{ margin-bottom:6px; }}

/* tables */
.tbar {{ display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin:18px 0 10px; }}
.tbar .cap {{ font-weight:650; }}
.seg {{ display:inline-flex; border:1px solid var(--line); border-radius:999px; padding:3px; background:#fff; }}
.seg button {{ border:0; background:none; font:inherit; font-size:14px; font-weight:600; color:var(--muted);
  padding:5px 14px; border-radius:999px; cursor:pointer; }}
.seg button.on {{ background:var(--ink); color:#fff; }}
.tscroll {{ overflow-x:auto; border:1px solid var(--line); border-radius:12px; background:#fff; }}
table.res {{ border-collapse:collapse; width:100%; font-size:14.5px; font-variant-numeric:tabular-nums; }}
table.res th, table.res td {{ padding:8px 14px; text-align:right; white-space:nowrap; }}
table.res th {{ font-weight:650; color:var(--muted); font-size:13px; text-transform:none; border-bottom:1px solid var(--line); background:#fafbfc; }}
table.res .name {{ text-align:left; }}
table.res tbody tr + tr td {{ border-top:1px solid #f0f1f3; }}
table.res tr.div td {{ border-bottom:1px solid #d5d8dd; }}
table.res tr.ours td {{ background:var(--coral-soft); }}
table.res tr.ours td.name {{ font-weight:650; }}
table.res tr.sub td.name {{ padding-left:30px; color:var(--muted); }}
table.res tr.gt td {{ color:var(--muted); font-style:italic; }}
table.res td.best {{ font-weight:750; background:var(--best) !important; }}
table.res td.second {{ text-decoration:underline; text-underline-offset:3px; }}
.tag {{ display:inline-block; font-size:11.5px; font-weight:600; padding:1px 8px; margin-left:6px; border-radius:999px;
  background:#eceef1; color:var(--muted); vertical-align:1px; }}
.tag.g {{ background:var(--teal-soft); color:var(--teal); }}
.tnote {{ color:var(--muted); font-size:13.5px; margin-top:8px; }}
.two {{ display:grid; grid-template-columns:1fr 1fr; gap:26px; align-items:start; }}

/* videos */
.vbar {{ display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:14px; }}
.vbar p {{ margin:0; color:var(--muted); font-size:15px; }}
.vids video {{ width:100%; display:block; border-radius:10px; border:1px solid var(--line); background:#fff; }}
.yt {{ position:relative; padding-top:56.25%; border-radius:10px; overflow:hidden; margin-top:30px; background:#000; }}
.yt iframe {{ position:absolute; inset:0; width:100%; height:100%; border:0; }}

.bibhead {{ display:flex; align-items:center; justify-content:space-between; margin-bottom:12px; }}
.bibhead h2 {{ margin:0; }}
.copy {{ border:1px solid var(--line); background:#fff; font:inherit; font-size:13.5px; font-weight:600;
  padding:5px 14px; border-radius:999px; cursor:pointer; color:var(--ink); }}
.sr {{ position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); }}
pre.bib {{ white-space:pre-wrap; background:#fff; border:1px solid var(--line); border-radius:12px; padding:18px 20px; font-size:13.5px;
  line-height:1.55; overflow-x:auto; }}
footer {{ text-align:center; color:var(--muted); font-size:13.5px; padding:30px 0 46px; }}
nav.toc {{ position:sticky; top:0; z-index:5; background:rgba(255,255,255,.92); backdrop-filter:blur(6px);
  border-bottom:1px solid var(--line); }}
nav.toc .wrap {{ display:flex; gap:22px; justify-content:center; padding:10px 24px; font-size:14.5px; font-weight:600; flex-wrap:wrap; }}
nav.toc a {{ color:var(--muted); }}
nav.toc a.home svg {{ width:16px; height:16px; vertical-align:-2px; }} nav.toc a:hover {{ color:var(--ink); text-decoration:none; }}

@media (max-width:860px) {{
  .title {{ font-size:34px; }} .subtitle {{ font-size:20px; }}
  .stats {{ grid-template-columns:repeat(2,1fr); }}
  .schools {{ flex-direction:column; gap:10px; }} .schools a + a {{ border:0; }}
  .cards, .split, .two, .vids {{ grid-template-columns:1fr; }}
}}
</style>
</head>
<body>

<header class="wrap">
  <h1 class="title"><span class="brand">MAIFuser</span></h1>
  <div class="subtitle">Diffusion-Based Stochastic Multi-Agent Flight Trajectory Prediction with Safety Guidance</div>
  <div class="authors">{AUTH}</div>
  <div class="schools">
    <a href="https://www.gwu.edu/"><img src="assets/gwu.png" alt=""><span><sup>1</sup>George Washington University</span></a>
    <a href="https://kau.ac.kr/english/index/main.php"><img src="assets/kau-emblem.svg" alt=""><span><sup>2</sup>Korea Aerospace University</span></a>
  </div>
  <div class="links">
    <span class="btn off" aria-disabled="true">{ICON['paper']}Paper (coming soon)</span>
    <span class="btn off" aria-disabled="true"><img src="assets/arxiv.svg" alt="">arXiv (coming soon)</span>
    <a class="btn" href="{CODE_URL}">{ICON['code']}Code</a>
    <a class="btn" href="{VIDEO_URL}">{ICON['video']}Video</a>
  </div>
  <figure class="narrow" style="max-width:760px;margin-top:40px">
    <img src="static/images/concept.png" alt="Conventional prediction versus MAIFuser">
  </figure>
  <p class="tldr"><b>TL;DR</b>&ensp;MAIFuser predicts the joint, multimodal future of every aircraft in a terminal-airspace scene.
  Without retraining, the same model can also be steered at inference time toward <i>separation-compliant</i> alternative
  futures, so it helps controllers both anticipate conflicts and explore safe ways out.</p>
</header>

<nav class="toc"><div class="wrap">
  <a class="home" href="{HOME_URL}" aria-label="Homepage">{ICON['home']}</a>
  <a href="#abstract">Abstract</a><a href="#method">Method</a><a href="#results">Results</a>
  <a href="#guidance">Safety guidance</a><a href="#attention">Attention</a><a href="#videos">Videos</a><a href="#bibtex">BibTeX</a>
</div></nav>

<section class="alt"><div class="wrap">
  <div class="stats">
    <div class="stat"><div class="num c">&minus;17.5%</div><div class="lab">horizontal error (MAE) vs. the best of eight baselines</div></div>
    <div class="stat"><div class="num t">99.76%</div><div class="lab">of predicted scenes separation-compliant with safety guidance</div></div>
    <div class="stat"><div class="num">+0.43%</div><div class="lab">horizontal error (MAE) cost of safety guidance</div></div>
    <div class="stat"><div class="num">0.67&nbsp;s</div><div class="lab">per scene for 20 guided samples on one GPU</div></div>
  </div>
</div></section>

<section id="abstract"><div class="wrap narrow">
  <h2>Abstract</h2>
  <p>Air traffic evolution is distributionally multimodal because inter-aircraft interactions and tactical control decisions
  can lead to multiple plausible futures from the same observed traffic conditions. Capturing this multimodality is essential
  for informed decision-making by air traffic controllers. Beyond anticipating potential conflicts, the learned distribution of
  future trajectories can be used to explore alternative traffic scenarios that favor safe separation. We introduce MAIFuser,
  a diffusion-based generative framework for stochastic multi-agent flight trajectory prediction with safety guidance. MAIFuser
  employs hierarchical and bidirectional attention to jointly model multimodal aircraft trajectories and incorporates separation
  requirements through gradient-based safety guidance at inference time. Experiments on real-world flight trajectories from the
  terminal airspace of John F. Kennedy International Airport demonstrate that MAIFuser outperforms competitive baselines in
  overall point and stochastic prediction performance. Safety guidance substantially reduces separation violation rates with
  minimal loss of prediction accuracy.</p>
</div></section>

<section id="method" class="alt"><div class="wrap">
  <h2>Method</h2>
  <p class="narrow" style="margin:0">MAIFuser learns the joint conditional distribution of future traffic scenes with conditional flow matching,
  built on the Multi-Agent Inverted Transformer (MAIFormer). Future trajectories are generated by integrating the learned
  velocity field from Gaussian noise, with optional safety guidance inside the denoising loop.</p>
  <figure><img src="static/images/overview.png" alt="MAIFuser overview">
    <figcaption><b>Overview.</b> MAIFuser learns a velocity field conditioned on diffusion time and assigned runways (left).
    Future trajectories are generated through ODE integration with safety guidance incorporated into the denoising process (right).</figcaption>
  </figure>
  <div class="cards">
    <div class="card"><h4>Air traffic scene tokenization</h4>
      <p>Each aircraft is represented by a learnable agent token and inverted variate tokens that encode its observed and noisy
      future latitude, longitude, and altitude. Futures are displacements from each aircraft&rsquo;s last observed position.</p></div>
    <div class="card"><h4>Hierarchical, bidirectional attention</h4>
      <p>Masked multivariate attention exchanges information between observed and noisy future tokens within each aircraft, so
      observed representations are refined as futures evolve. Agent attention models inter-aircraft interactions.</p></div>
    <div class="card"><h4>Clean-trajectory decoder</h4>
      <p>The decoder predicts the clean future scene, from which the flow velocity is derived. Every layer is conditioned on the
      diffusion time and the assigned runway through adaptive layer normalization.</p></div>
  </div>

  <div class="split" id="guidance-method">
    <div>
      <h3 style="margin-top:0">Inference-time safety guidance</h3>
      <p>Separation requirements enter through a differentiable energy that is positive only when both the horizontal
      (\\(D_\\text{{hor}}=3\\) NM) and vertical (\\(D_\\text{{ver}}=1{{,}}000\\) ft) minima are violated:</p>
      <div class="eq">$$E_{{ij}}(s)=\\Big[\\max\\!\\Big(0,1-\\tfrac{{d^\\text{{hor}}_{{ij}}(s)}}{{D_\\text{{hor}}}}\\Big)\\Big]^2\\Big[\\max\\!\\Big(0,1-\\tfrac{{d^\\text{{ver}}_{{ij}}(s)}}{{D_\\text{{ver}}}}\\Big)\\Big]^2$$</div>
      <p>At each guided ODE step, MAIFuser</p>
      <ol class="steps">
        <li>predicts the clean traffic scene \\(\\widehat{{\\mathbf Y}}_1\\),</li>
        <li>differentiates the total energy with respect to the noisy scene, \\(\\mathbf G_\\tau=\\nabla_{{\\mathbf Y_\\tau}}E_\\text{{sep}}\\),</li>
        <li>corrects the noisy scene with the normalized gradient,
          \\(\\widetilde{{\\mathbf Y}}_\\tau=\\mathbf Y_\\tau-\\lambda_\\tau\\,\\mathbf G_\\tau/\\max(\\lVert\\mathbf G_\\tau\\rVert_\\infty,\\delta)\\),</li>
        <li>and takes the Euler step with the velocity recomputed at \\(\\widetilde{{\\mathbf Y}}_\\tau\\).</li>
      </ol>
      <p style="margin-top:12px">The trained model is unchanged; guidance only modifies sampling.</p>
    </div>
    <figure style="margin:0"><img src="static/images/guidance_example.png" alt="Safety guidance step">
      <figcaption>One guided denoising step: (1) predict, (2) gradient of the separation energy, (3) guide, (4) Euler update.</figcaption>
    </figure>
  </div>
</div></section>

<section id="results"><div class="wrap">
  <h2>Prediction performance</h2>
  <p>We evaluate on real-world arrivals within 50&nbsp;NM of JFK from January to December 2025 (160,576 multi-agent scenes;
  2-min observation and 2-min prediction at 6-s intervals; test set November&ndash;December). MAIFuser outperforms all eight
  single-agent, multi-agent, and diffusion-based baselines in all four MAE components, and safety guidance changes them by
  less than 1%.</p>

  <div class="tbar"><span class="cap">Point prediction (scene-level medoid of 20 samples)</span>
    <div class="seg" role="tablist"><button class="on" data-stat="MAE">MAE</button><button data-stat="RMSE">RMSE</button><button data-stat="P95">P95</button></div></div>
  <div class="tscroll">{TABLE1}</div>
  <div class="tnote">HE: horizontal, ATE: along-track, CTE: cross-track, VE: vertical error. <b>Bold, shaded</b>: best; <u>underlined</u>: second best.</div>

  <figure><img src="static/images/pred_results.png" alt="Prediction examples">
    <figcaption><b>Predictions in two JFK arrival scenes</b> under runway configurations 22L/22R (a) and 31L/31R (b).
    Each panel reports the 3D MAE over the aircraft in the enlarged region; for stochastic models, the medoid is highlighted
    among 20 samples. MAIFuser captures variations in turn timing while closely following the recorded trajectories.</figcaption>
  </figure>

  <h3>Multimodal prediction</h3>
  <p>Joint metrics evaluate the best-matching scene among 20 samples; the energy score evaluates the whole predictive
  distribution. MAIFuser reduces minJADE@20 and minJFDE@20 by 16.4% and 10.1% relative to the best stochastic baseline.</p>
  <div class="tscroll" style="max-width:820px">{TABLE2}</div>
</div></section>

<section id="guidance" class="alt"><div class="wrap">
  <h2>Safety guidance</h2>
  <div class="two">
    <div>
      <p>A violation occurs when two aircraft are within 3&nbsp;NM horizontally <i>and</i> 1,000&nbsp;ft vertically.
      SVR counts violating aircraft pair-time instances, Scene-SVR counts predicted scenes with at least one violation, and SVS
      also weights each violation by its severity.</p>
      <p>Without guidance, MAIFuser&rsquo;s violation rates are similar to those of MAIFormer. Filtering samples after generation
      lowers Scene-SVR to 4.99%, because in the remaining scenes all 20 samples contain violations. Safety guidance
      reduces Scene-SVR to <b>0.24%</b>, while keeping the best point and multimodal accuracy. The same guidance also works for
      MotionDiffuser.</p>
    </div>
    <div>
      <div class="tscroll">{TABLE3}</div>
      <div class="tnote">Separation metrics on the scene-level medoid. Post hoc filtering restricts medoid candidates to separation-compliant samples.</div>
    </div>
  </div>

  <figure><img src="static/images/guidance_results.png" alt="Guidance examples">
    <figcaption><b>Effect of safety guidance in two test scenes.</b> The recorded future trajectories satisfy the separation
    requirements in (a) and violate them in (b). In both cases, guidance removes the violations of the unguided prediction while
    staying close to the recorded trajectories; in (b) it reveals a separation-compliant alternative to what actually happened.</figcaption>
  </figure>

  <div class="split">
    <figure style="margin:0"><img src="static/images/kinematics.png" alt="Kinematic distributions"></figure>
    <div>
      <h3 style="margin-top:0">Guided trajectories stay kinematically plausible</h3>
      <p>Guidance modifies noisy trajectories during denoising, which could affect properties that prediction errors do not capture.
      For aircraft moved by guidance, ground speed, turn rate, and vertical rate stay as close to recorded traffic as unguided
      predictions. The 1-Wasserstein distances \\(W_1\\) to the recorded distributions are 1.25 vs. 1.80&nbsp;kt, 0.123 vs.
      0.131&nbsp;deg/s, and 61.5 vs. 65.9&nbsp;ft/min with and without guidance.</p>
    </div>
  </div>
</div></section>

<section id="attention"><div class="wrap">
  <h2>What does MAIFuser attend to?</h2>
  <p>Agent attention assigns one weight to each aircraft for a given query aircraft. Without supervision on interactions,
  MAIFuser attends most to nearby aircraft at similar altitudes and to aircraft that will come closer within the next
  2&nbsp;minutes, consistent with how controllers assess potential conflicts from relative motion.</p>
  <figure><img src="static/images/attention_analysis.png" alt="Agent attention analysis">
    <figcaption><b>(a)</b> Attention of query aircraft A relative to uniform attention in four test scenes; B is the most attended
    and C a comparison aircraft. <b>(b)&ndash;(d)</b> Relative attention by horizontal distance, by closing and opening pairs, and
    by vertical separation. A pair is closing if its minimum horizontal distance over the next 2&nbsp;min of recorded flight is
    more than 1&nbsp;NM below its current distance, and opening if it never falls below the current distance.</figcaption>
  </figure>
</div></section>

<section id="videos" class="alt"><div class="wrap">
  <h2>Videos</h2>
  <div class="vbar">
    <p id="vdesc">2-min forecasts updated every 6&nbsp;s, compared with five baselines (recorded traffic, 10&times; speed).</p>
    <div class="seg" id="vseg">
      <button class="on" data-src="static/videos/prediction_20251115a.mp4" data-desc="2-min forecasts updated every 6&nbsp;s, compared with five baselines (recorded traffic, 10&times; speed).">Prediction</button>
      <button data-src="static/videos/guidance_pair.mp4" data-desc="MAIFuser without (left) and with (right) safety guidance in two arrival flows: predicted losses of separation disappear.">Safety guidance</button>
      <button data-src="static/videos/attention_20251209a.mp4" data-desc="Which aircraft each aircraft attends to as the traffic evolves.">Agent attention</button>
    </div>
  </div>
  <div class="vids"><video id="vplayer" src="static/videos/prediction_20251115a.mp4" autoplay muted loop playsinline controls preload="metadata"></video></div>
  <div class="yt"><iframe src="https://www.youtube.com/embed/UbwJKM7ex6s" title="MAIFuser video"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe></div>
</div></section>

<section id="bibtex"><div class="wrap narrow">
  <div class="bibhead"><h2>BibTeX</h2>
    <button class="copy" type="button" id="copy-citation" aria-label="Copy BibTeX citation">Copy</button></div>
  <p id="copy-status" class="sr" role="status"></p>
<pre class="bib"><code id="citation">@misc{{maifuser,
  title={{{{MAIFuser}}: Diffusion-Based Stochastic Multi-Agent Flight Trajectory Prediction with Safety Guidance}},
  author={{Yoon, Seokbin and Kim, Kyungmin and Zongo, Alex and Aziz, Arsyi and Kwon, Taejung and Lee, Keumjin and Wei, Peng}},
  url={{https://maifuser.github.io/}}
}}</code></pre>
</div></section>

<footer>&copy; 2026 the MAIFuser authors.</footer>

<script>
document.querySelectorAll('#vseg button').forEach(b => b.addEventListener('click', () => {{
  b.parentNode.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
  const v = document.getElementById('vplayer'); v.src = b.dataset.src; v.play();
  document.getElementById('vdesc').innerHTML = b.dataset.desc;
}}));
document.querySelectorAll('.tbar .seg button').forEach(b => b.addEventListener('click', () => {{
  b.parentNode.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
  document.querySelectorAll('.tview').forEach(v => v.hidden = v.dataset.stat !== b.dataset.stat);
}}));
</script>
<script src="assets/copy-citation.js"></script>
</body>
</html>
"""

(HERE / "index.html").write_text(HTML)
print("wrote", HERE / "index.html")
