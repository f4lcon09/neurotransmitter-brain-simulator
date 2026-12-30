"""Self-contained HTML reports (PT-BR + EN), no plotting library needed."""
import json
from html import escape

import numpy as np

from . import eeg_check
from .run import METRICS, SWEEPS

HEAD = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>%s</title><style>
:root{color-scheme:light dark;--bg:#fff;--ink:#191919;--ink2:#666;--grid:#e6e6e6;--s1:#257de0;--s2:#f47230;--s3:#00b894}
@media(prefers-color-scheme:dark){:root{--bg:#191919;--ink:#efefef;--ink2:#9c9c9c;--grid:#333;--s1:#338ced;--s2:#e76624;--s3:#00a888}}
body{background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif;max-width:860px;margin:0 auto;padding:24px 16px}
h1{font-size:1.6rem;line-height:1.25}h2{font-size:1.15rem;margin:2rem 0 .25rem}[lang=en]{color:var(--ink2)}p{margin:.3rem 0}
.warn{border:1px solid var(--ink2);border-radius:8px;padding:12px 16px;margin:16px 0}
.scroll{overflow-x:auto}table{border-collapse:collapse;font-size:.9rem;width:100%%}
th,td{text-align:left;padding:6px 10px 6px 0;border-bottom:1px solid var(--grid);vertical-align:top}td{font-variant-numeric:tabular-nums}
svg{width:100%%;height:auto;display:block}svg text{fill:var(--ink2);font-size:12px}.chart{position:relative;margin:8px 0 20px}
.key{display:inline-block;width:16px;height:2px;vertical-align:middle;margin-right:6px}.legend{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:.9rem}
.tip{position:absolute;top:0;pointer-events:none;background:var(--bg);border:1px solid var(--grid);border-radius:6px;padding:6px 10px;font-size:.85rem}
</style></head><body>"""

SCRIPT = """<script>
document.querySelectorAll('.chart').forEach(c=>{const d=JSON.parse(c.dataset.d),s=c.querySelector('svg'),h=s.querySelector('.hair'),t=c.querySelector('.tip');
const show=i=>{const px=d.px[i];h.setAttribute('x1',px);h.setAttribute('x2',px);h.style.display='';t.hidden=false;t.replaceChildren();
const a=document.createElement('div');a.textContent=d.xname+' '+d.x[i];t.append(a);
d.series.forEach((r,j)=>{const e=document.createElement('div'),k=document.createElement('span'),b=document.createElement('strong');k.className='key';k.style.background=`var(--s${j+1})`;b.textContent=r.y[i];e.append(k,b,' '+r.name);t.append(e)});
const w=c.clientWidth,x=px/720*w;t.style.left=(x>w/2?x-t.offsetWidth-10:x+10)+'px'};
const hide=()=>{h.style.display='none';t.hidden=true};let at=0;
s.addEventListener('pointermove',e=>{const r=s.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*720;at=d.px.reduce((m,p,i)=>Math.abs(p-x)<Math.abs(d.px[m]-x)?i:m,0);show(at)});
s.addEventListener('pointerleave',hide);s.addEventListener('blur',hide);s.addEventListener('focus',()=>show(at));
s.addEventListener('keydown',e=>{const k={ArrowLeft:-1,ArrowRight:1}[e.key];if(k){e.preventDefault();at=Math.min(d.px.length-1,Math.max(0,at+k));show(at)}})});
</script></body></html>"""

DISCLAIMER = """<div class="warn"><p><strong>Simulação educacional. Não é diagnóstico nem conselho médico.</strong>
O sinal é da fonte no córtex, não o de uma touca de EEG. No cenário típico, o modelo oscila perto de 5 Hz e não reproduz o ritmo alfa típico do repouso; só a versão experimental chega perto dele.</p>
<p lang="en"><strong>Educational simulation. Not a diagnosis or medical advice.</strong>
The signal is at the cortical source, not a scalp EEG. In the typical scenario the model oscillates near 5 Hz and does not reproduce the typical resting alpha rhythm; only the experimental version comes close.</p></div>"""

METRIC_TEXT = {
    "peak_hz": ("Ritmo principal (Hz)", "Peak rhythm (Hz)"),
    "sd_mv": ("Oscilação, desvio padrão (mV)", "Oscillation, standard deviation (mV)"),
    "aperiodic_slope": ("Inclinação aperiódica*", "Aperiodic slope*"),
    "integration": ("Integração (0 a 1)", "Integration (0 to 1)"),
    "metastability": ("Metaestabilidade (variação da sincronia)", "Metastability (variation of synchrony)"),
    "pair_locking": ("Travamento por pares (0 a 1)**", "Pairwise locking (0 to 1)**"),
    "pair_control": ("Travamento por pares, controle**", "Pairwise locking, control**"),
    "segregation": ("Segregação, 2 grupos", "Segregation, 2 groups"),
    "delta_pct": ("Delta, 1 a 4 Hz (% da potência)***", "Delta, 1 to 4 Hz (% of power)***"),
    "theta_pct": ("Teta, 4 a 8 Hz (%)***", "Theta, 4 to 8 Hz (%)***"),
    "alpha_pct": ("Alfa, 8 a 13 Hz (%)***", "Alpha, 8 to 13 Hz (%)***"),
    "beta_pct": ("Beta, 13 a 30 Hz (%)***", "Beta, 13 to 30 Hz (%)***"),
    "gamma_pct": ("Gama, 30 a 45 Hz (%)***", "Gamma, 30 to 45 Hz (%)***"),
}
SLOPE_NOTE = """<p>* Serve só para comparar simulações. Não prova equilíbrio entre excitação e inibição.</p>
<p lang="en">* For comparing simulations only. It does not prove excitation/inhibition balance.</p>
<p>** Mede se cada par de regiões mantém a mesma diferença de fase, mesmo quando as fases se cancelam e a integração fica baixa. O controle desloca cada região no tempo: só o que passa dele sugere ligação. Com ritmos muito regulares o controle também sobe, e uma diferença pequena não prova independência.</p>
<p lang="en">** Whether each pair of regions keeps the same phase difference, even when phases cancel out and integration is low. The control shifts each region in time: only the excess over it suggests a link. With very regular rhythms the control rises too, and a small excess does not prove independence.</p>
<p>*** Fatia da potência entre 1 e 45 Hz que cai em cada banda. Os limites das bandas são escolha nossa.</p>
<p lang="en">*** Share of the 1 to 45 Hz power in each band. The band limits are our choice.</p>"""


def both(pt, en):
    return f'<p>{escape(pt)}</p><p lang="en">{escape(en)}</p>'


def line_chart(x, series, xname, ylim, yticks, xticks, marks=(), dots=False):
    """series: [(name, y)], at most three. marks: dashed vertical reference lines."""
    if len(series) > 3:
        raise ValueError("at most three series per chart")
    x = np.asarray(x, float)
    px = lambda v: 48 + (np.asarray(v, float) - x[0]) / (x[-1] - x[0]) * 656
    py = lambda v: 232 - (np.clip(v, *ylim) - ylim[0]) / (ylim[1] - ylim[0]) * 216
    s = []
    for value, text in yticks:
        s.append(f'<line x1="48" x2="704" y1="{py(value):.1f}" y2="{py(value):.1f}" stroke="var(--grid)"/>'
                 f'<text x="42" y="{py(value) + 4:.1f}" text-anchor="end">{escape(text)}</text>')
    s += [f'<text x="{px(v):.1f}" y="250" text-anchor="middle">{v:g}</text>' for v in xticks]
    s.append(f'<text x="376" y="270" text-anchor="middle">{escape(xname)}</text>')
    s += [f'<line x1="{px(m):.1f}" x2="{px(m):.1f}" y1="16" y2="232" stroke="var(--ink2)" stroke-dasharray="4 4"/>' for m in marks]
    for j, (_, y) in enumerate(series, 1):
        pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in zip(px(x), py(np.asarray(y))))
        s.append(f'<polyline points="{pts}" fill="none" stroke="var(--s{j})" stroke-width="2" stroke-linejoin="round"/>')
        if dots:
            s += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="var(--s{j})" stroke="var(--bg)" stroke-width="2"/>'
                  for a, b in zip(px(x), py(np.asarray(y)))]
    s.append('<line class="hair" y1="16" y2="232" stroke="var(--ink2)" style="display:none"/>')
    data = {"px": np.round(px(x), 1).tolist(), "x": [f"{v:g}" for v in np.round(x, 3)], "xname": xname,
            "series": [{"name": n, "y": [f"{v:.2f}" for v in y]} for n, y in series]}
    legend = "" if len(series) < 2 else '<div class="legend">' + "".join(
        f'<span><span class="key" style="background:var(--s{j})"></span>{escape(n)}</span>' for j, (n, _) in enumerate(series, 1)) + "</div>"
    return (f'{legend}<div class="chart" data-d="{escape(json.dumps(data, ensure_ascii=False))}">'
            f'<svg viewBox="0 0 720 280" tabindex="0" role="img" aria-label="{escape(xname)}">{"".join(s)}</svg><div class="tip" hidden></div></div>')


def table(header, rows):
    cells = lambda tag, r: "<tr>" + "".join(f"<{tag}>{escape(str(c))}</{tag}>" for c in r) + "</tr>"
    return f'<div class="scroll"><table>{cells("th", header)}{"".join(cells("td", r) for r in rows)}</table></div>'


def spread(values):
    if np.isnan(values).any():
        return "-"  # e.g. no aperiodic range left when the peak is very slow
    return f"{np.mean(values):.2f} ({min(values):.2f} a {max(values):.2f})"


def scenario_report(scenarios, results):
    h = [HEAD % "Simulador cerebral", "<h1>Simulador cerebral: sinais simulados</h1>",
         '<p lang="en">Brain simulator: simulated signals</p>', DISCLAIMER]
    h += ["<h2>Cenários</h2>"] + [f"<p><strong>{escape(s.title_pt)}</strong> · <span lang=\"en\">{escape(s.title_en)}</span></p>"
                                  + both(s.caveat_pt, s.caveat_en) for s in scenarios]
    f = results[scenarios[0].name][0]["f"]
    keep = (f >= 1) & (f <= 30)
    curves = [(s.title_pt, np.log10(np.mean([np.median(r["power"], 1) for r in results[s.name]], 0)[keep])) for s in scenarios]
    low = np.floor(min(c.min() for _, c in curves))
    high = np.ceil(max(c.max() for _, c in curves))
    h += ["<h2>Força de cada ritmo</h2>", both("Mediana das 100 regiões. Cada passo na vertical é 10 vezes mais potência.",
          "Strength of each rhythm: median of 100 regions. Each vertical step is 10 times more power (log10 mV²/Hz)."),
          line_chart(f[keep], curves, "Frequência (Hz)", (low, high),
                     [(v, f"{v:g}") for v in np.arange(low, high + 1)], (1, 5, 10, 15, 20, 25, 30))]
    first = scenarios[0]
    trace = results[first.name][0]["trace"][:, :3]
    top = np.ceil(np.abs(trace).max() / 10) * 10
    h += [f"<h2>Quatro segundos de sinal: {escape(first.title_pt)}</h2>",
          both("Três das 100 regiões, em milivolts.", "Four seconds of signal: three of the 100 regions, in millivolts."),
          line_chart(np.arange(len(trace)) / 200, [(f"Região {i * 25 + 1}", trace[:, i]) for i in range(3)], "Tempo (s)",
                     (min(0, np.floor(trace.min() / 10) * 10), top), [(v, f"{v:g}") for v in np.linspace(0, top, 3)], (0, 1, 2, 3))]
    h += ["<h2>Medidas</h2>", both(f"Média (menor a maior) de {len(results[first.name])} repetições com ruído diferente.",
          "Measures: mean (lowest to highest) over repetitions with different noise."),
          table(["Medida / Measure"] + [s.title_pt for s in scenarios],
                [[f"{METRIC_TEXT[m][0]} / {METRIC_TEXT[m][1]}"] + [spread([r[m] for r in results[s.name]]) for s in scenarios] for m in METRICS]),
          SLOPE_NOTE]
    h += ["<h2>Valores incertos</h2>", both("Hipóteses, ou fontes lidas só no resumo. Não os trate como medidas.",
          "Uncertain values: hypotheses, or sources read as abstract only. Do not treat them as measurements."),
          table(["Cenário", "Parâmetro", "Valor", "Faixa / Range", "Leitura / Read", "Fonte / Source", "Note"],
                [[s.title_pt, k, f"{p.value:g}", f"{p.low:g} a {p.high:g}", p.label, p.source or "-", p.note]
                 for s in scenarios for k, p in s.uncertain().items()])]
    return "".join(h) + SCRIPT


GROUP_TEXT = {"reference": "Referência / Reference", "experimental": "Experimental", "mechanism": "Mecanismo / Mechanism", "substance": "Substância / Substance",
              "condition": "Condição / Condition", "age": "Idade / Age", "state": "Estado / State"}
READ_TEXT = {"full text": "texto completo / full text", "passages": "trechos / passages", "abstract only": "só resumo / abstract only", "hypothesis": "sem fonte, hipótese nossa / our hypothesis"}
COMPARED = ("peak_hz", "sd_mv", "integration", "metastability", "pair_locking")


def changed(runs, reference):
    """Metrics whose repetitions do not overlap those of the reference."""
    out = []
    for m in COMPARED:
        a, b = [r[m] for r in runs], [r[m] for r in reference]
        if min(a) > max(b) or max(a) < min(b):
            out.append((m, float(np.mean(a) - np.mean(b))))
    return out


def eeg_section(scenarios, rebased):
    """Does each condition move the rhythms as published EEG studies describe?"""
    values = lambda n: {m: [r[m] for r in rebased[n]] for m in eeg_check.METRICS}
    limit = eeg_check.SMALLEST
    h = ["<h2>As condições batem com os estudos de EEG?</h2>", '<p lang="en">Do the conditions match EEG studies?</p>',
         both("Compara só a direção, a partir do repouso experimental. Concordar não valida um cenário: o tamanho da mudança é suposição nossa, e o mesmo mecanismo pode combinar com várias condições. Discordar mostra que esse mecanismo sozinho não produz, neste modelo, o padrão publicado. Os estudos descrevem médias de grupos, medidas no couro cabeludo; nada aqui serve para avaliar uma pessoa.",
              "Compares direction only, starting from experimental rest. Agreement does not validate a scenario: the size of the change is our assumption, and one mechanism can match several conditions. Disagreement shows that this mechanism alone does not produce the published pattern in this model. The studies describe group averages measured on the scalp; nothing here can assess a person."),
         both(f"Uma mudança só conta se todas as repetições se separam e se ela passa de {limit['peak_hz']:g} Hz no ritmo ou {limit['alpha_pct']:g} ponto percentual na banda. Esses limites são escolha nossa.".replace("0.2", "0,2"),
              f"A change counts only if all repetitions separate and it is at least {limit['peak_hz']:g} Hz in rhythm or {limit['alpha_pct']:g} percentage point in a band. These limits are our choice.")]
    for s in scenarios:
        if s.name not in eeg_check.EXPECTED or s.name not in rebased:
            continue
        entry = eeg_check.EXPECTED[s.name]
        v = eeg_check.verdict(s.name, values(s.name), values(eeg_check.BASE))
        links = " · ".join(f'<a href="{escape(u)}">{escape(u.removeprefix("https://doi.org/"))}</a>' for u in entry["sources"])
        h += [f"<h3>{escape(s.title_pt)}</h3>", both(*(eeg_check.describe(s.name, v, lang) for lang in ("pt", "en")))]
        h += [f"<p>{links} ({escape(READ_TEXT[entry['read']])})</p>"] if links else []
    return h


def compare_report(scenarios, results, rebased):
    """Every scenario against the typical one and, with the same change, against the experimental one."""
    def rows(source, reference):
        out = []
        for s in scenarios:
            if s.name not in source:
                continue
            r = source[s.name]
            marks = dict(changed(r, reference)) if r is not reference else {}
            out.append([s.title_pt, GROUP_TEXT[s.group], READ_TEXT[s.direction_read]]
                       + [f"{np.mean([x[m] for x in r]):.2f}" + (" ↑" if marks.get(m, 0) > 0 else " ↓" if m in marks else "") for m in COMPARED])
        return out
    header = ["Cenário", "Tipo / Type", "Fonte da direção, como foi lida / How the source was read"] + [METRIC_TEXT[m][0].rstrip("*") for m in COMPARED]
    h = [HEAD % "Todos os cenários", "<h1>O que cada cenário muda na simulação</h1>", '<p lang="en">What each scenario changes in the simulation</p>', DISCLAIMER,
         both("↑ e ↓: todas as repetições ficaram acima ou abaixo de todas as do ponto de partida. É uma triagem, não um teste estatístico, e uma mudança pode ser muito pequena.",
              "↑ and ↓: every repetition was above or below every one of the starting point. This is a screening, not a statistical test, and a change can be very small."),
         both("O tamanho de todas as mudanças é suposição nossa. Cenários com o mesmo mecanismo dão o mesmo resultado: o modelo não distingue uma condição da outra.",
              "The size of every change is our assumption. Scenarios with the same mechanism give the same result: the model does not tell one condition from another."),
         "<h2>A partir do cérebro típico</h2>", '<p lang="en">Starting from the typical brain</p>', table(header, rows(results, results["typical"])),
         "<h2>A mesma mudança a partir do repouso experimental</h2>", '<p lang="en">The same change starting from experimental rest</p>', table(header, rows(rebased, rebased["rest-experimental"])),
         *eeg_section(scenarios, rebased),
         "<h2>De onde vem cada cenário</h2>", '<p lang="en">Where each scenario comes from</p>']
    for s in scenarios:
        links = " · ".join(f'<a href="{escape(u)}">{escape(u.removeprefix("https://doi.org/"))}</a>' for u in s.sources) or "sem fonte própria / no source of its own"
        h += [f"<h3>{escape(s.title_pt)}</h3>", both(s.caveat_pt, s.caveat_en), f"<p>{links}</p>"]
    return "".join(h) + SCRIPT


def sweep_report(results):
    names = {"alpha": "α, conexão entre regiões / long-range coupling", "beta": "β, inibição local / local inhibition",
             "r0": "r0, inclinação da resposta / response slope (1/mV)"}
    h = [HEAD % "Comparação com o artigo-base", "<h1>As mudanças bruscas aparecem onde o artigo relata?</h1>",
         '<p lang="en">Do the sharp transitions appear where the paper reports them?</p>', DISCLAIMER,
         both("Linhas tracejadas: transições do artigo, medidas com outro mapa de 90 regiões. Integração perto de 1: as regiões oscilam juntas. Perto de 0: não estão na mesma fase, mas ainda podem estar ligadas (veja o travamento por pares na tabela).",
              "Dashed lines: transitions in the paper, measured with a different 90-region map. Integration near 1: regions oscillate together. Near 0: not in the same phase, but they may still be linked (see pairwise locking in the table)."),
         '<p><a href="https://doi.org/10.1371/journal.pcbi.1008737">Coronel-Oliveros 2021</a></p>']
    for n, a in results.items():
        _, grid, fixed, reported = SWEEPS[n]
        kept = ", ".join(f"{k} = {v:g}" for k, v in fixed.items())
        h += [f"<h2>{escape(names[n])}</h2><p>Fixos / fixed: {escape(kept)}. Artigo / paper: {', '.join(f'{r:g}' for r in reported)}</p>",
              line_chart(grid, [("Integração", a[:, :, METRICS.index("integration")].mean(0))], names[n], (0, 1),
                         [(0, "0"), (0.5, "0.5"), (1, "1")], grid[::2], reported, dots=True),
              "<details><summary>Tabela / Table</summary>",
              table([n] + [METRIC_TEXT[m][0] for m in METRICS], [[f"{g:g}"] + [f"{x:.2f}" for x in row] for g, row in zip(grid, a.mean(0))]), "</details>"]
    return "".join(h) + SLOPE_NOTE + SCRIPT
