// Livro da Creuza: o registro organizado de tudo o que a agência faz, cliente por cliente.
// É a fonte de verdade (a Colmeia é a vitrine). Um arquivo por cliente e por mês:
//   reports/<slug>/registro/AAAA-MM.json  (dados)   e   AAAA-MM.md  (leitura, agrupado por área)
// Uso:
//   node livro.mjs gravar <entradas.json>     grava ou atualiza (pelo id) e refaz o .md de cada cliente/mês tocado
//   node livro.mjs mes AAAA-MM                 visão geral da agência: reports/beekeeper/registro/AAAA-MM_visao-geral.md
//   node livro.mjs areas                       lista as áreas e subáreas aceitas
import fs from "node:fs";
import path from "node:path";

const RAIZ = "C:/Users/Jonas/Documents/Beekeeper-AI/reports";

export const AREAS = {
  "Tráfego pago": ["Meta Ads", "Google Ads", "Rastreamento e CRM", "Leitura e relatório"],
  "Conteúdo": ["Vídeo", "Arte e carrossel", "Stories", "Texto e roteiro", "Pauta e ideias", "Publicação"],
  "Busca e Google": ["Perfil do Google", "Avaliações", "Blog", "SEO do site", "IA e Bing"],
  "Site e páginas": ["Landing page", "Site", "Técnico"],
  "Atendimento": ["Reunião", "Visita", "Conversa com o cliente", "Vendas do cliente", "Proposta e contrato"],
  "Relatórios e estudos": ["Relatório", "Análise", "Pesquisa"],
  "Gestão da agência": ["Financeiro", "Prospecção", "Ferramentas", "Marketing da Beekeeper", "Organização"],
};
const STATUS = {
  feito: "✅ Feito",
  em_revisao: "👀 Esperando aprovação do Jonas",
  pendente_jonas: "⏳ Esperando o Jonas",
  aguardando_cliente: "📨 Esperando o cliente",
  travado: "⛔ Travado",
};
// área/subárea -> tipo da Colmeia
export function tipoColmeia(area, sub) {
  if (area === "Tráfego pago") return sub === "Leitura e relatório" ? "Relatório" : "Campanha";
  if (area === "Conteúdo") return sub === "Vídeo" ? "Vídeo" : sub === "Arte e carrossel" || sub === "Stories" ? "Arte" : "Outro";
  if (area === "Busca e Google") return sub === "Perfil do Google" || sub === "Avaliações" ? "Google Meu Negócio" : "Site";
  if (area === "Site e páginas") return sub === "Landing page" ? "Landing page" : "Site";
  if (area === "Atendimento") return sub === "Reunião" || sub === "Visita" ? "Reunião" : "Atendimento";
  if (area === "Relatórios e estudos") return "Relatório";
  return "Outro";
}

const CAMPOS = ["id", "data", "slug", "cliente", "area", "subarea", "titulo", "status"];
function validar(e) {
  const falta = CAMPOS.filter((c) => !e[c]);
  if (falta.length) throw new Error(`${e.id || "?"}: falta ${falta.join(", ")}`);
  if (!AREAS[e.area]) throw new Error(`${e.id}: área inválida "${e.area}"`);
  if (!AREAS[e.area].includes(e.subarea)) throw new Error(`${e.id}: subárea "${e.subarea}" não é de "${e.area}"`);
  if (!STATUS[e.status]) throw new Error(`${e.id}: status inválido "${e.status}"`);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(e.data)) throw new Error(`${e.id}: data inválida`);
  if (/—|–/.test(e.titulo + (e.resultado || ""))) throw new Error(`${e.id}: sem travessão no texto`);
}
const arq = (slug, mes, ext) => path.join(RAIZ, slug, "registro", `${mes}.${ext}`);
const ler = (f) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : []);
const dm = (d) => d.slice(8, 10) + "/" + d.slice(5, 7);

function markdown(slug, mes, lista) {
  const nome = lista[0]?.cliente || slug;
  const feitos = lista.filter((e) => e.status === "feito");
  const abertos = lista.filter((e) => e.status !== "feito");
  let md = `# ${nome}: o que foi feito em ${mes.slice(5)}/${mes.slice(0, 4)}\n\n`;
  md += `${feitos.length} entregas feitas e ${abertos.length} em aberto. Gerado pela Creuza a partir das conversas; a fonte é \`${mes}.json\`.\n\n`;
  // resumo por área
  md += `| Área | Feitas | Em aberto |\n|---|---|---|\n`;
  for (const a of Object.keys(AREAS)) {
    const f = feitos.filter((e) => e.area === a).length, o = abertos.filter((e) => e.area === a).length;
    if (f || o) md += `| ${a} | ${f} | ${o} |\n`;
  }
  // entregas do mês
  const ent = {};
  for (const e of feitos) if (e.entregaDoMes) (ent[e.entregaDoMes] ||= []).push(dm(e.data));
  if (Object.keys(ent).length) {
    md += `\n## Entregas do contrato\n`;
    for (const [k, v] of Object.entries(ent)) md += `- ${k}: ${v.length} (${v.join(", ")})\n`;
  }
  // por área e subárea
  for (const a of Object.keys(AREAS)) {
    const da = lista.filter((e) => e.area === a);
    if (!da.length) continue;
    md += `\n## ${a}\n`;
    for (const s of AREAS[a]) {
      const ds = da.filter((e) => e.subarea === s).sort((x, y) => x.data.localeCompare(y.data));
      if (!ds.length) continue;
      md += `\n### ${s}\n`;
      for (const e of ds) {
        md += `- **${dm(e.data)}** ${STATUS[e.status].split(" ")[0]} ${e.titulo}`;
        if (e.resultado) md += `. ${e.resultado}`;
        const nums = Object.entries(e.numeros || {});
        if (nums.length) md += ` _(${nums.map(([k, v]) => `${k}: ${v}`).join("; ")})_`;
        if (e.status !== "feito" && e.motivo) md += ` **Pendente:** ${e.motivo}`;
        if ((e.arquivos || []).length) md += ` Arquivos: ${e.arquivos.map((x) => "`" + x + "`").join(", ")}`;
        md += `\n`;
      }
    }
  }
  if (abertos.length) {
    md += `\n## Em aberto\n`;
    for (const e of abertos.sort((x, y) => x.data.localeCompare(y.data))) md += `- ${STATUS[e.status]}: ${e.titulo} (${dm(e.data)})${e.motivo ? `. ${e.motivo}` : ""}\n`;
  }
  return md;
}

function gravar(fonte) {
  const novas = JSON.parse(fs.readFileSync(fonte, "utf8"));
  novas.forEach(validar);
  const tocados = new Set();
  for (const e of novas) {
    const mes = e.data.slice(0, 7), f = arq(e.slug, mes, "json");
    fs.mkdirSync(path.dirname(f), { recursive: true });
    const lista = ler(f);
    const i = lista.findIndex((x) => x.id === e.id);
    if (i >= 0) lista[i] = { ...lista[i], ...e, atualizadoEm: new Date().toISOString() };
    else lista.push({ ...e, gravadoEm: new Date().toISOString() });
    fs.writeFileSync(f, JSON.stringify(lista, null, 1));
    tocados.add(e.slug + "|" + mes);
  }
  for (const t of tocados) {
    const [slug, mes] = t.split("|");
    fs.writeFileSync(arq(slug, mes, "md"), markdown(slug, mes, ler(arq(slug, mes, "json"))));
  }
  console.log(`gravadas ${novas.length} entradas em ${tocados.size} livro(s): ${[...tocados].join(", ")}`);
}

function mes(m) {
  const linhas = [];
  for (const slug of fs.readdirSync(RAIZ)) {
    const f = arq(slug, m, "json");
    if (!fs.existsSync(f)) continue;
    const l = ler(f);
    linhas.push({ slug, nome: l[0]?.cliente || slug, l });
  }
  let md = `# Beekeeper: visão geral de ${m.slice(5)}/${m.slice(0, 4)}\n\nGerado pela Creuza. Cada cliente tem o detalhe em \`reports/<cliente>/registro/${m}.md\`.\n\n`;
  const areas = Object.keys(AREAS);
  md += `| Cliente | ${areas.join(" | ")} | Feitas | Em aberto |\n|---|${areas.map(() => "---").join("|")}|---|---|\n`;
  for (const { nome, l } of linhas.sort((a, b) => b.l.length - a.l.length)) {
    const f = l.filter((e) => e.status === "feito");
    md += `| ${nome} | ${areas.map((a) => f.filter((e) => e.area === a).length || "").join(" | ")} | ${f.length} | ${l.length - f.length} |\n`;
  }
  const out = path.join(RAIZ, "beekeeper", "registro", `${m}_visao-geral.md`);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  fs.writeFileSync(out, md);
  console.log("visão geral em " + out);
}

const [cmd, a1] = process.argv.slice(2);
if (cmd === "gravar") gravar(a1);
else if (cmd === "mes") mes(a1);
else if (cmd === "areas") console.log(JSON.stringify(AREAS, null, 1));
else console.log("uso: node livro.mjs gravar <entradas.json> | mes AAAA-MM | areas");
