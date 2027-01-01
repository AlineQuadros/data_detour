"""Shared helpers for the 'Detours in the Wild' gallery and quiz pages."""
import html, random
from pathlib import Path
import yaml

HERE = Path(__file__).parent
EXAMPLES = yaml.safe_load((HERE / "examples.yml").read_text())
ALL_DISTS = ["Poisson", "Negative Binomial", "Binomial", "Bernoulli", "Normal", "Log-normal",
             "Exponential", "Uniform", "Chi-squared", "t"]
e = html.escape

def raw(h):
    """Wrap in a raw HTML block so Pandoc passes it through untouched."""
    return "\n```{=html}\n" + h + "\n```\n"

def dist_label(x):
    name = "the t" if x["dist"] == "t" else x["dist"]
    if x["page"]:
        return f'<a href="{x["page"]}">{e(name)}</a>'
    return f'{e(name)} <span class="wild-soon">detour coming soon</span>'

def source(x):
    yr = f' ({x["year"]})' if x.get("year") else ""
    return f'<a href="{x["url"]}">{e(x["title"])}</a>{yr}'

def card(x):
    return f'''<div class="wild-card">
<img class="wild-sticker" src="{x["sticker"]}" alt="">
<div class="wild-company">{e(x["company"])}</div>
<div class="wild-dist">{dist_label(x)}</div>
<p class="wild-problem">{e(x["problem"])}</p>
<blockquote class="wild-quote">“{e(x["quote"])}”</blockquote>
<p class="wild-source">{source(x)}</p>
</div>'''

def gallery():
    order = {d: i for i, d in enumerate(ALL_DISTS)}
    xs = sorted(EXAMPLES, key=lambda x: (not x["page"], order[x["dist"]]))
    return raw('<div class="wild-grid">\n' + "\n".join(card(x) for x in xs) + "\n</div>")

def quiz(seed=7):
    rng = random.Random(seed)
    out = ['<div class="wild-quiz">']
    xs = EXAMPLES[:]
    rng.shuffle(xs)
    for n, x in enumerate(xs, 1):
        fair = {x["dist"], *x.get("also", [])}
        wrong = rng.sample([d for d in ALL_DISTS if d not in fair], 3)
        opts = wrong + [x["dist"]]
        rng.shuffle(opts)
        btns = "".join(
            f'<button type="button" class="wild-opt" data-right="{int(o == x["dist"])}">{e(o)}</button>'
            for o in opts)
        out.append(f'''<div class="wild-q">
<div class="wild-qhead">{n}. {e(x["company"])}</div>
<p class="wild-problem">{e(x["problem"])}</p>
<div class="wild-opts">{btns}</div>
<div class="wild-reveal" hidden>
<img class="wild-sticker" src="{x["sticker"]}" alt="">
<p><strong>{dist_label(x)}.</strong> From the post: “{e(x["quote"])}”</p>
<p class="wild-source">{source(x)}</p>
</div>
</div>''')
    out.append("</div>")
    out.append('''<script>
document.querySelectorAll(".wild-q").forEach(q => {
  q.querySelectorAll(".wild-opt").forEach(b => b.addEventListener("click", () => {
    if (q.classList.contains("done")) return;
    q.classList.add("done");
    b.classList.add(b.dataset.right === "1" ? "right" : "wrong");
    q.querySelector('.wild-opt[data-right="1"]').classList.add("right");
    q.querySelector(".wild-reveal").hidden = false;
    updateScore();
  }));
});
function updateScore() {
  const done = document.querySelectorAll(".wild-q.done");
  const ok = [...done].filter(q => !q.querySelector(".wild-opt.wrong")).length;
  const s = document.querySelector(".wild-score");
  if (s) s.textContent = `Score: ${ok} / ${done.length} answered (of ${document.querySelectorAll(".wild-q").length})`;
}
</script>''')
    return raw("\n".join(out))
