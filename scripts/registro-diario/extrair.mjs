// Registro diário: junta, por cliente, o que o Jonas pediu e o que o Claude respondeu num dia.
// Lê só texto das conversas (sem imagens nem saída de ferramentas) para gastar pouco.
// Uso: node extrair.mjs [AAAA-MM-DD]   (padrão: hoje)  ->  imprime JSON e salva em saida/<dia>.json
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import readline from "node:readline";

const DIA = process.argv[2] || new Date().toLocaleDateString("sv-SE"); // AAAA-MM-DD no fuso local
const RAIZ = path.join(os.homedir(), ".claude", "projects");
const AQUI = path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Z]:)/, "$1"));
const MAPA = JSON.parse(fs.readFileSync(path.join(AQUI, "clientes.json"), "utf8"));

// pasta do projeto -> cliente (pastas que servem vários clientes ficam como "decidir pelo conteúdo")
function clienteDaPasta(nome) {
  for (const [trecho, cli] of Object.entries(MAPA.pastas)) if (nome.includes(trecho)) return cli;
  return null;
}

const diaLocal = (iso) => new Date(iso).toLocaleDateString("sv-SE");
const corta = (s, n) => (s.length > n ? s.slice(0, n) + "…" : s);
const ehSistema = (t) => /^\s*<|^\[Image|^Caveat:|^This session is being continued/.test(t);

async function lerSessao(arq) {
  const out = { pedidos: [], feitos: [], respostas: [], titulo: null, cwd: null, inicio: null, fim: null, agendada: false };
  const rl = readline.createInterface({ input: fs.createReadStream(arq, "utf8"), crlfDelay: Infinity });
  for await (const linha of rl) {
    if (!linha || linha.length > 400000 && !linha.includes('"type":"assistant"')) continue; // pula blocos gigantes (imagens)
    let o; try { o = JSON.parse(linha); } catch { continue; }
    if (o.type === "custom-title" || o.type === "summary") out.titulo = o.customTitle || o.summary || out.titulo;
    if (!o.timestamp || diaLocal(o.timestamp) !== DIA) continue;
    out.cwd ||= o.cwd;
    out.inicio ||= o.timestamp; out.fim = o.timestamp;
    const c = o.message?.content;
    if (o.type === "user" && !o.isMeta) {
      const textos = typeof c === "string" ? [c] : Array.isArray(c) ? c.filter((b) => b.type === "text").map((b) => b.text) : [];
      for (const t of textos) {
        if (/<scheduled-task|scheduled task|tarefa agendada/i.test(t)) out.agendada = true;
        if (!ehSistema(t) && t.trim()) out.pedidos.push({ h: new Date(o.timestamp).toLocaleTimeString("pt-BR").slice(0, 5), t: corta(t.trim().replace(/\s+/g, " "), 400) });
      }
    }
    if (o.type === "assistant" && Array.isArray(c)) {
      for (const b of c) {
        if (b.type === "text" && b.text.trim().length > 80) out.respostas.push(corta(b.text.trim(), 1200));
        // o fecho de cada pedido (wrap_up) diz em 2-3 frases o que ficou pronto: é a melhor fonte do "feito"
        if (b.type === "tool_use" && /wrap_up$/.test(b.name) && b.input?.recap) out.feitos.push({ h: new Date(o.timestamp).toLocaleTimeString("pt-BR").slice(0, 5), t: b.input.recap });
      }
    }
  }
  out.respostas = out.respostas.slice(-4); // as últimas respostas trazem o que ficou feito
  return out;
}

const sessoes = [];
for (const pasta of fs.readdirSync(RAIZ)) {
  const dir = path.join(RAIZ, pasta);
  if (!fs.statSync(dir).isDirectory()) continue;
  for (const f of fs.readdirSync(dir)) {
    if (!f.endsWith(".jsonl")) continue;
    const arq = path.join(dir, f);
    const st = fs.statSync(arq);
    if (diaLocal(st.mtime) < DIA) continue; // não mexeu desde antes do dia
    const s = await lerSessao(arq);
    if (!s.pedidos.length && !s.respostas.length && !s.feitos.length) continue;
    sessoes.push({ id: f.replace(".jsonl", ""), pasta, cliente: clienteDaPasta(pasta), ...s });
  }
}
sessoes.sort((a, b) => (a.inicio || "").localeCompare(b.inicio || ""));
const res = { dia: DIA, sessoes };
fs.mkdirSync(path.join(AQUI, "saida"), { recursive: true });
fs.writeFileSync(path.join(AQUI, "saida", DIA + ".json"), JSON.stringify(res, null, 1));
console.log(JSON.stringify(sessoes.map((s) => ({ id: s.id.slice(0, 8), pasta: s.pasta.replace("C--Users-Jonas-", ""), cliente: s.cliente?.nome || "?", agendada: s.agendada, pedidos: s.pedidos.length, feitos: s.feitos.length, respostas: s.respostas.length, titulo: s.titulo })), null, 1));
