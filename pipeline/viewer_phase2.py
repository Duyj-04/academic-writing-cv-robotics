from present_phase2 import *
def build():
    opts={'all':'全体',**dict(zip(KEYS,NAMES)),**{k:k.split('/')[1] for k in g if k.startswith('venue/')}}
    data=dict(pages={k:g[k] for k in opts},options=opts,lex={k:L[k] for k in ('style','technical','base_verbs','base_links','paragraph_initial','constructions')},
              tex={**T['families'],**T['venues']},rates=RATES,fmt=fmt['pooled'],mets=METS,sections=dict(zip(S_NAMES,secs)),domains=MATRIX)
    shell="""<!DOCTYPE html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>论文用语与结构 · 阶段 2</title><style>
*{box-sizing:border-box}body{margin:0;background:#f4f5f1;color:#192f39;font:15px/1.65 'Segoe UI','Microsoft YaHei',sans-serif;font-variant-numeric:tabular-nums}header{background:#112e38;color:#f4f7f5}main,.inner{max-width:1260px;margin:auto;padding:24px 3vw}header a{color:#c5e6d9}a{color:#08615d;text-underline-offset:4px}h1{font-size:clamp(24px,3.3vw,39px);font-weight:650;letter-spacing:-.7px;margin:10px 0 4px}h2{font-size:21px;margin:0}header small{color:#9ed3c5;letter-spacing:1.6px}header p{color:#c7d8dc;margin:4px 0 12px}nav,.controls{display:flex;flex-wrap:wrap;gap:8px;align-items:center}button,select,input{border:1px solid #cbd5d3;font:inherit;padding:8px 14px;background:white;color:inherit;border-radius:6px}button,select{cursor:pointer}button.active{color:#fff;background:#08685d;border-color:#08685d}button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #dd8c39}section{margin-top:22px;background:white;border:1px solid #dce2e0;border-radius:10px;padding:20px}p{margin:9px 0 16px;color:#54676e}.controls{margin:12px 0}.scroll{overflow:auto;max-height:65vh;border:1px solid #dce2e0}table{border-collapse:collapse;white-space:nowrap;width:100%}td,th{text-align:right;padding:9px 12px;border-bottom:1px solid #e5ebe9}th{position:sticky;top:0;background:#e4efeb;color:#254647;font-size:13px;z-index:1}td:first-child,th:first-child{text-align:left}td:nth-child(2){font-weight:600}tbody tr:hover{background:#f4f8f6}em{font-style:normal;color:#09655b;font-weight:600}.uncertain{color:#95500e;font-weight:600}.note{font-size:13px;margin-top:16px}.bar{display:inline-block;height:7px;background:#248b7c;border-radius:2px;margin-right:8px;vertical-align:middle}footer{padding:14px 0;color:#5b7079;font-size:13px}.mark{float:right;font-size:14px}.sub{font-weight:normal;font-size:13px;color:#46616a}
@media(max-width:650px){main{padding:12px}section{padding:12px}th,td{padding:7px}input,select{max-width:100%}.mark{float:none;display:block}button{font-size:14px}}
</style><header><div class="inner"><span class="mark"><a href="report.md">报告与方法</a>　<a href="paper_metrics.csv">逐篇数据</a></span><small>PHASE 02　 /　 2019–2026</small><h1>论文写作的量化证据</h1><p>1,323 篇全文　·　15 个刊会　·　978 篇 TeX 原稿</p></div></header>
<main><nav id="nav"></nav><section><h2 id="head"></h2><div class="controls" id="buttons"></div><p id="lead"></p><div class="scroll" id="scroll"><table><thead id="thead"></thead><tbody id="tbody"></tbody></table></div><p id="foot" class="note"></p></section>
<footer>跨年代差异无法识别单篇论文是否使用了生成式工具。　</footer></main><script>const D="""+json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    js=r"""
const $=id=>document.getElementById(id),fmt=(n,d=1)=>n==null?'—':n.toLocaleString('en-US',{maximumFractionDigits:d}),pct=n=>fmt(n)+'%',delta=(a,b)=>fmt(a)+' → '+fmt(b);
const lexNames={style:'文体候选',technical:'技术与主题',base_verbs:'早期动词',base_links:'早期句首衔接',paragraph_initial:'段首表达',constructions:'句内搭配'};
function select(id,dict,fn,v){
 const el=document.createElement('select');el.id=id;el.setAttribute('aria-label',id);
 for(const [val,key] of Object.entries(dict))el.add(new Option(key,val));
 if(v)el.value=v;el.onchange=fn;$('buttons').append(el);return el
}
function draw(cols,rows,intro,foot){
 $('thead').innerHTML='<tr>'+cols.map(t=>'<th>'+t+'</th>').join('')+'</tr>';
 $('tbody').innerHTML=rows.map(r=>'<tr>'+r.map(c=>'<td>'+c+'</td>').join('')+'</tr>').join('');
 $('scroll').scrollTop=0;$('lead').textContent=intro;$('foot').textContent=foot
}
function lexical(){
 const kind=select('词库',lexNames,refresh),domain=select('样本范围',{all:'全部论文',Robotics:'机器人',CV:'CV','ML-Vision-Embodied':'ML 视觉与具身'},refresh)
 const search=document.createElement('input');search.type='search';search.placeholder='输入词或短语';search.oninput=refresh;$('buttons').append(search);
 function refresh(){
  const rows=D.lex[kind.value].map((x,i)=>[x,i+1]).filter(([x])=>x.term.includes(search.value.trim().toLowerCase()));
  const r=rows.map(([x,i])=>{const y=x[domain.value];return [i,x.term,x.kind,delta(y.early_count,y.late_count),delta(y.early_ppm,y.late_ppm),delta(y.early_df_pct,y.late_df_pct),fmt(y.log_odds,3),fmt(y.z,2),'<i class="bar" style="width:'+Math.min(100,y.late_df_pct)+'px"></i>'+pct(y.late_df_pct)]});
  draw(['总榜排名','表达','口径','次数','每百万词','覆盖率 %','对数优势比','Z','近年覆盖率'],r,rows.length+' 项。左为 2019–2022，右为 2023–2026。切换领域保留全体排名，便于检查同一项在三个桶中的方向。','文体候选按 Z 排序。技术项、段首和句内搭配另列。早期动词与衔接按基线覆盖率排序。没有命中可能是词表或过滤条件所致。')
 }refresh()
}
function sections(){
 const group=select('分组',D.options,refresh,'domain/Robotics')
 function refresh(){
 const x=D.pages[group.value],r=Object.entries(D.sections).map(([key,label])=>{const z=x.sections[key];return [label,z.papers,fmt(z.words.median),fmt(z.words.q1)+' – '+fmt(z.words.q3),pct(z.share_pct.median),fmt(z.sentence.median),pct(z.voice.active_pct),fmt(z.citations.keys_per100,2),pct(z.citations.grouped_pct)]});
 draw(['章节','篇数','中位词数','Q1 – Q3','中位占比','中位句长','主动比例','引用 / 百词','群组比例'],r,D.options[group.value]+' · '+x.n+' 篇。正文中位 '+fmt(x.sections.all.words.median)+' 词。各章只统计切出的非空样本。','标题出现率　Limitations '+pct(x.explicit.limitations.pct)+'　Failure Cases '+pct(x.explicit.failure_cases.pct)+'　Problem Formulation '+pct(x.explicit.problem_formulation.pct)+'。主动比例分母为主句语态可判定的句子。')
 }refresh()
}
function tex(){
 const names=Object.fromEntries(Object.keys(D.tex).map(k=>[k,k+' · '+D.tex[k].n+' 篇']));
 const a=select('左组',names,refresh,'IEEE'),b=select('右组',names,refresh,'CV'),c=select('对照组',names,refresh,'ML');
 function refresh(){let ar=[a.value,b.value,c.value];draw(['指标',...ar],Object.entries(D.rates).map(([k,t])=>[t,...ar.map(v=>{let z=D.tex[v].rates[k];return z.denominator?pct(z.pct)+'　'+z.n+'/'+z.denominator:'—'})]),'选择三个分组或刊会进行比较。分子和分母随指标显示。','IEEE 按约定包含 IJRR。其他组为 RSS、CoRL、IJCV。强调数字不等于标出最优值。')}refresh()
}
function compare(){
 draw(['指标','TeX / HTML','TeX 均值','HTML 均值','差值 95% CI','差异 q','等效 q','结论'],D.fmt.map(x=>[D.mets[x.metric],x.n_tex+' / '+x.n_html,fmt(x.tex_mean,2),fmt(x.html_mean,2),x.ci95.map(z=>fmt(z,2)).join(' 至 '),fmt(x.bh_q,3),x.tost_bh_q<.001?'&lt;0.001':fmt(x.tost_bh_q,3),x.tost_bh_q<.05?'<em>界内等效</em>':'<span class="uncertain">未证实等效</span>']),'同刊会、同年代分层后比较独立样本，差值为 HTML 减 TeX。11 项中有 8 项通过等效检验。','等效界限取章节字数 ±10%、句长 ±1 词、引用密度 ±15%。等效检验使用 TOST 和 BH 校正。')
}
const buttons=[];for(const [t,fun] of [['文体与技术词',lexical],['章节与句长',sections],['TeX 宏习惯',tex],['格式校验',compare]]){
 const b=document.createElement('button');b.textContent=t;b.onclick=()=>{buttons.forEach(x=>x.classList.toggle('active',x===b));$('head').textContent=t;$('buttons').replaceChildren();fun()};buttons.push(b);$('nav').append(b)
}buttons[0].click();
</script></html>"""
    (E/'review.html').write_text(shell+js,encoding='utf8')
if __name__=='__main__':build()
