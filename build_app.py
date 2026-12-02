"""Gera o aplicativo de estudo (uma página HTML) na Área de Trabalho.

Uso: python build_app.py
Rode de novo sempre que mudar o questions.json.
"""

import json
from pathlib import Path

HERE = Path(__file__).parent
QUESTIONS = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))
OUTPUT = Path.home() / "Desktop" / "Quiz AWS.html"

HTML = r"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quiz AWS</title>
<style>
:root{
  --bg:#f5f6f8; --card:#ffffff; --text:#16191f; --muted:#5f6b7a; --line:#e3e6ea;
  --accent:#ff9900; --accent-ink:#16191f; --navy:#232f3e;
  --ok:#1d8102; --ok-bg:#e9f7e6; --bad:#d13212; --bad-bg:#fdecea;
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#0f1419; --card:#1a2029; --text:#e8eaed; --muted:#9aa4b2; --line:#2c3440;
    --accent:#ff9900; --accent-ink:#16191f; --navy:#0b0f14;
    --ok:#5fd35f; --ok-bg:#16301a; --bad:#ff7b6b; --bad-bg:#3a1a17;
  }
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.5 "Segoe UI",system-ui,sans-serif}
header{background:var(--navy);color:#fff;padding:18px 16px}
header .wrap{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
header h1{font-size:20px;margin:0;font-weight:600}
header .tag{background:var(--accent);color:var(--accent-ink);font-weight:700;font-size:12px;padding:2px 8px;border-radius:4px}
nav{display:flex;gap:4px;margin-left:auto}
nav button{background:transparent;border:0;color:#c9d1db;font:inherit;padding:8px 14px;border-radius:6px;cursor:pointer}
nav button.on{background:rgba(255,255,255,.12);color:#fff}
.wrap{max-width:860px;margin:0 auto}
main{padding:20px 16px 48px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:20px;margin-bottom:16px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:16px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px}
.stat b{display:block;font-size:24px}
.stat span{color:var(--muted);font-size:13px}
.toolbar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
select,.btn{font:inherit;padding:8px 12px;border-radius:6px;border:1px solid var(--line);background:var(--card);color:var(--text)}
.btn{cursor:pointer}
.btn.primary{background:var(--accent);border-color:var(--accent);color:var(--accent-ink);font-weight:600}
.domain{font-size:13px;color:var(--muted);margin-bottom:6px}
.q{font-size:18px;font-weight:600;margin:0 0 16px}
.opt{display:block;width:100%;text-align:left;font:inherit;color:var(--text);background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 14px;margin-bottom:8px;cursor:pointer}
.opt:hover:not(:disabled){border-color:var(--accent)}
.opt:disabled{cursor:default}
.opt.right{border-color:var(--ok);background:var(--ok-bg)}
.opt.wrong{border-color:var(--bad);background:var(--bad-bg)}
.feedback{margin-top:12px;padding:12px 14px;border-radius:8px;display:none}
.feedback.right{display:block;background:var(--ok-bg);color:var(--ok)}
.feedback.wrong{display:block;background:var(--bad-bg);color:var(--bad)}
.feedback p{margin:4px 0 0;color:var(--text)}
.next{margin-top:14px}
.bars .row{display:grid;grid-template-columns:150px 1fr 60px;gap:10px;align-items:center;margin:8px 0;font-size:14px}
.bar{height:8px;background:var(--line);border-radius:4px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--accent)}
h2{font-size:17px;margin:0 0 12px}
.flow{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:8px 0}
.flow div{border:1px solid var(--line);border-radius:8px;padding:10px 12px;font-size:14px;flex:1;min-width:150px}
.flow div b{display:block}
.flow .arrow{border:0;flex:0;min-width:0;color:var(--muted);padding:0}
ul{margin:0;padding-left:20px} li{margin:4px 0}
a{color:var(--accent)}
code{background:var(--bg);padding:1px 6px;border-radius:4px;font-size:14px}
.muted{color:var(--muted);font-size:14px}
.hidden{display:none}
@media (max-width:560px){.bars .row{grid-template-columns:100px 1fr 48px}nav{margin-left:0}}
</style>
</head>
<body>
<header><div class="wrap">
  <span class="tag">CLF-C02</span><h1>Quiz AWS Cloud Practitioner</h1>
  <nav><button data-tab="praticar" class="on">Praticar</button><button data-tab="progresso">Progresso</button><button data-tab="bot">Meu bot</button></nav>
</div></header>

<main class="wrap">

<section id="praticar">
  <div class="toolbar">
    <select id="filtro">
      <option value="">Todos os domínios</option>
      <option>Conceitos de Nuvem</option><option>Segurança</option><option>Tecnologia</option><option>Cobrança</option>
      <option value="__erros">Só as que errei</option>
    </select>
    <button class="btn" id="pular">Pular</button>
  </div>
  <div class="card" id="quiz"></div>
</section>

<section id="progresso" class="hidden">
  <div class="stats">
    <div class="stat"><b id="sRespondidas">0</b><span>respondidas</span></div>
    <div class="stat"><b id="sAcerto">0%</b><span>de acerto</span></div>
    <div class="stat"><b id="sVistas">0/0</b><span>questões diferentes vistas</span></div>
    <div class="stat"><b id="sErros">0</b><span>para revisar</span></div>
  </div>
  <div class="card bars"><h2>Acerto por domínio</h2><div id="porDominio"></div>
    <p class="muted">Na prova, o peso é: Tecnologia 34%, Segurança 30%, Conceitos de Nuvem 24% e Cobrança 12%. Para passar, precisa de 700 de 1000 pontos.</p>
  </div>
  <button class="btn" id="zerar">Zerar progresso</button>
</section>

<section id="bot" class="hidden">
  <div class="card">
    <h2>Como o bot funciona</h2>
    <div class="flow">
      <div><b>cron-job.org</b>Dispara a cada 20 min (:00, :20, :40)</div><div class="arrow">→</div>
      <div><b>GitHub Actions</b>Roda o <code>send_question.py</code></div><div class="arrow">→</div>
      <div><b>Telegram</b>Quiz no @awscloudpracticionerbot</div>
    </div>
    <p class="muted">Funciona 24h por dia com o PC desligado. Você toca na alternativa e o Telegram mostra se acertou, junto com a explicação. As __TOTAL__ questões aparecem todas antes de repetir, sempre em ordem embaralhada.</p>
  </div>

  <div class="card">
    <h2>Links</h2>
    <ul>
      <li><a href="https://github.com/Brenonine0/aws-quiz-telegram" target="_blank">Repositório no GitHub</a></li>
      <li><a href="https://github.com/Brenonine0/aws-quiz-telegram/actions" target="_blank">Execuções (aba Actions)</a>: confira se os envios estão dando certo</li>
      <li><a href="https://console.cron-job.org/jobs" target="_blank">cron-job.org</a>: o job "Quiz AWS"</li>
      <li><a href="https://github.com/settings/personal-access-tokens" target="_blank">Chaves do GitHub</a>: a chave "cron-job-aws-quiz"</li>
    </ul>
  </div>

  <div class="card">
    <h2>Tarefas comuns</h2>
    <ul>
      <li><b>Pausar:</b> no cron-job.org, desligue o "Enable job" do "Quiz AWS". Para voltar, ligue de novo.</li>
      <li><b>Enviar uma questão agora:</b> no cron-job.org, clique em Edit e depois em TEST RUN. Ou, no GitHub, abra Actions → "Enviar questao AWS" → Run workflow.</li>
      <li><b>Adicionar questões:</b> edite o <code>questions.json</code>, rode <code>python send_question.py --validate</code> e envie para o GitHub. Rode <code>python build_app.py</code> para atualizar esta página.</li>
    </ul>
  </div>

  <div class="card">
    <h2>Se parar de chegar</h2>
    <ul>
      <li>Abra o <b>HISTORY</b> do job no cron-job.org.</li>
      <li><b>Erro 401:</b> a chave do GitHub não vale mais. Gere outra em "Chaves do GitHub" → cron-job-aws-quiz → Regenerate token e, no cron-job.org (aba ADVANCED), troque o header <code>Authorization</code> por <code>Bearer</code> + espaço + a chave nova.</li>
      <li><b>Execução vermelha no GitHub:</b> o token do bot no Telegram pode ter mudado. Atualize o secret <code>TELEGRAM_BOT_TOKEN</code> em Settings → Secrets and variables → Actions.</li>
    </ul>
  </div>

  <div class="card">
    <h2>Resumo do projeto</h2>
    <ul>
      <li>A ideia era o WhatsApp, mas o Telegram foi escolhido por ser grátis e ter quiz com correção nativa.</li>
      <li>__TOTAL__ questões originais, em português, nos 4 domínios da prova e na proporção dos pesos.</li>
      <li>O agendador do próprio GitHub não disparava, então o cron-job.org passou a chamar o GitHub a cada 20 minutos.</li>
      <li>Segurança: o token do bot fica só nos Secrets do GitHub. A chave do cron-job.org só consegue rodar esse workflow.</li>
      <li>Pasta local: <code>Desktop\aws-quiz-telegram</code></li>
    </ul>
  </div>
</section>

</main>

<script>
const QUESTIONS = __QUESTIONS__;
const KEY = "quiz-aws-progresso";
const DOMINIOS = ["Conceitos de Nuvem","Segurança","Tecnologia","Cobrança"];

function load(){ try{ return JSON.parse(localStorage.getItem(KEY)) || {}; }catch(e){ return {}; } }
function save(){ try{ localStorage.setItem(KEY, JSON.stringify(state)); }catch(e){} }
let state = Object.assign({answers:{}}, load());   // answers[i] = {n: tentativas, ok: acertos, last: bool}

const $ = s => document.querySelector(s);
let current = null, lastIndex = -1;

function shuffle(a){ for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];} return a; }

function pool(){
  const f = $("#filtro").value;
  let idx = QUESTIONS.map((_,i)=>i);
  if(f === "__erros") idx = idx.filter(i => state.answers[i] && state.answers[i].last === false);
  else if(f) idx = idx.filter(i => QUESTIONS[i].d === f);
  return idx;
}

function pick(){
  const p = pool();
  if(!p.length) return null;
  // prioriza as que nunca foram vistas
  const unseen = p.filter(i => !state.answers[i]);
  const from = unseen.length ? unseen : p;
  const choices = from.length > 1 ? from.filter(i => i !== lastIndex) : from;
  return choices[Math.floor(Math.random()*choices.length)];
}

function render(){
  const i = pick();
  const box = $("#quiz");
  if(i === null){
    box.innerHTML = '<p class="q">Nenhuma questão aqui.</p><p class="muted">Você não errou nenhuma questão ainda. Escolha outro filtro.</p>';
    return;
  }
  lastIndex = i;
  const q = QUESTIONS[i];
  const opts = shuffle(q.o.map((t,k)=>({t, right:k===q.c})));
  current = {i, q, opts};
  box.innerHTML = `<div class="domain">${q.d} · questão ${i+1} de ${QUESTIONS.length}</div>
    <p class="q"></p><div id="opts"></div><div class="feedback" id="fb"></div>
    <button class="btn primary next hidden" id="prox">Próxima questão</button>`;
  box.querySelector(".q").textContent = q.q;
  const wrap = box.querySelector("#opts");
  opts.forEach((o,k)=>{
    const b = document.createElement("button");
    b.className = "opt"; b.textContent = "ABCD"[k] + ") " + o.t;
    b.onclick = () => answer(k);
    wrap.appendChild(b);
  });
  $("#prox").onclick = render;
}

function answer(k){
  const {i, q, opts} = current;
  const ok = opts[k].right;
  const buttons = [...document.querySelectorAll(".opt")];
  buttons.forEach((b,j)=>{ b.disabled = true; if(opts[j].right) b.classList.add("right"); });
  if(!ok) buttons[k].classList.add("wrong");
  const a = state.answers[i] || {n:0, ok:0};
  a.n++; if(ok) a.ok++; a.last = ok;
  state.answers[i] = a; save();
  const fb = $("#fb");
  fb.className = "feedback " + (ok ? "right" : "wrong");
  fb.innerHTML = `<b>${ok ? "Acertou!" : "Errou."}</b><p></p>`;
  fb.querySelector("p").textContent = q.e;
  $("#prox").classList.remove("hidden");
  $("#prox").focus();
}

function progress(){
  const ans = state.answers;
  let n=0, ok=0, erros=0;
  const per = {}; DOMINIOS.forEach(d=>per[d]={n:0,ok:0});
  Object.entries(ans).forEach(([i,a])=>{
    n+=a.n; ok+=a.ok; if(a.last===false) erros++;
    const d = QUESTIONS[i] && QUESTIONS[i].d; if(per[d]){ per[d].n+=a.n; per[d].ok+=a.ok; }
  });
  $("#sRespondidas").textContent = n;
  $("#sAcerto").textContent = n ? Math.round(ok/n*100)+"%" : "0%";
  $("#sVistas").textContent = Object.keys(ans).length + "/" + QUESTIONS.length;
  $("#sErros").textContent = erros;
  $("#porDominio").innerHTML = DOMINIOS.map(d=>{
    const p = per[d].n ? Math.round(per[d].ok/per[d].n*100) : 0;
    return `<div class="row"><span>${d}</span><div class="bar"><i style="width:${p}%"></i></div><span>${per[d].n ? p+"%" : "—"}</span></div>`;
  }).join("");
}

document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{
  document.querySelectorAll("nav button").forEach(x=>x.classList.toggle("on", x===b));
  document.querySelectorAll("main section").forEach(s=>s.classList.toggle("hidden", s.id!==b.dataset.tab));
  if(b.dataset.tab==="progresso") progress();
});
$("#filtro").onchange = render;
$("#pular").onclick = render;
$("#zerar").onclick = ()=>{ if(confirm("Apagar todo o seu progresso?")){ state={answers:{}}; save(); progress(); } };
document.addEventListener("keydown", e=>{
  if($("#praticar").classList.contains("hidden")) return;
  const k = "1234abcd".indexOf(e.key.toLowerCase());
  const btns = [...document.querySelectorAll(".opt")];
  if(k>=0 && btns.length && !btns[0].disabled) btns[k%4] && btns[k%4].click();
  // Enter: o botão "Próxima questão" recebe o foco após responder, então o Enter já o aciona
});
render();
</script>
</body>
</html>
"""

page = HTML.replace("__QUESTIONS__", json.dumps(QUESTIONS, ensure_ascii=False)).replace("__TOTAL__", str(len(QUESTIONS)))
OUTPUT.write_text(page, encoding="utf-8")
print(f"Aplicativo gerado em: {OUTPUT}")
