"""Render the Stage 3.1 Markdown with the project's existing review controls."""
from pathlib import Path
from html import escape
import re
base=Path(__file__).resolve().parent
kit=base.parents[1]/'scripts/review'
# Same feedback identities for surviving questions. A changed proposal gets a new identity.
votes={'2.3':'C08','4.2':'R42','4.4':'C15','5.4':'C14','7.1':'R71','7.3':'R73','7.5':'R75','8.3':'C22','8.4':'C23'}
text=(base/'design.md').read_text().strip().split('\n\n')
parts=[]; opts=[]; seen=set(); group=''; number=0
for block in text[2:]:
 if block.startswith('## '):
  group=block[3:];continue
 if block.startswith('### '):
  number+=1; section=block[4:];opts.append(f'<option value="s{number}">{section}</option>');parts.append(f'<section id="s{number}"><div class="group">{group}</div><h2>{section}</h2>');continue
 if block.startswith('**'):
  match=re.fullmatch(r'\*\*([\d.]+) (\w+) · (.+)\*\*',block)
  assert match,block
  num,kind,title=match.groups();assert num not in seen and int(num.split('.')[0])==number;seen.add(num)
  rid=votes.get(num);assert not rid or kind!='Existing';attr=f' data-review-id="{rid}"' if rid else ''; tag='Decision' if rid else ('Settled' if kind!='Existing' else '')
  parts.append(f'<article id="d{num}" class="{kind}"{attr}><div class="tag">{kind.upper()}'+(' · '+tag if tag else '')+f'</div><h3>{num} &nbsp;{escape(title)}</h3>');continue
 parts.append('<p>'+escape(block).replace('Why: ','<b>Why:</b> ')+'</p>')
assert set(votes)<=seen and number==11
body='\n'.join(parts).replace('<article','</article><article').replace('<section','</article></section><section').removeprefix('</article></section>').replace('</h2>\n</article>','</h2>\n')+'</article></section>'
page='''<!doctype html><html lang="en" data-review-key="constella-design31-v2"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Constella · Architecture review</title><style>
*{box-sizing:border-box}body{color:var(--foreground,#193833);line-height:1.52}header{position:sticky;top:0;background:var(--card,#fff);z-index:3;border-bottom:1px solid var(--border,#c4d4ce);padding:8px 0}nav{display:flex;align-items:center;gap:6px;flex-wrap:wrap}main,header{max-width:790px}button,select,textarea{background:#fff;color:#183d37;border:1px solid #98b5ad;border-radius:6px;font:inherit;padding:7px;cursor:pointer}nav>*{font-size:13px}select{max-width:174px}button:disabled{opacity:.5;cursor:default}#send,#final{color:white;background:#175849}h1,h2{line-height:1.2;margin:6px 0 16px}h1{font-size:1.65em;margin-top:22px}h2{font-size:1.45em}h3{font-size:1.1em;margin:5px 0}p{margin:6px 0 10px;max-width:78ch}.group,.tag,output{font:600 12px/1.4 system-ui;letter-spacing:.035em}.group{color:var(--muted-foreground,#40625c);text-transform:uppercase}section{margin-top:34px}article{padding:14px 12px;border-top:1px solid var(--border,#cfdad6)}section,article,textarea{scroll-margin-top:155px}.tag:before{content:'';display:inline-block;background:white;border:1px solid #939c9b;border-radius:50%;width:10px;height:10px;margin-right:7px}.Modified .tag:before{background:#fb982f;border-color:#ae5c00}.New .tag:before{background:#3799ed;border-color:#1967ac}article[data-review-id]{color:#193833;background:#edf1f0;border-radius:8px;margin:12px 0;padding:16px}article[data-review-status=approve]{background:#dcf5e2}article[data-review-status=amend]{background:#fff1bb}article[data-review-status=reject]{background:#ffdfdf}.rv-note{cursor:text}.rv-btn{min-height:36px}details{margin:14px 0}summary{cursor:pointer}dialog{width:min(95%,600px);border:1px solid #999}dialog textarea{width:100%;height:240px}#rv-msg{font-size:14px}#rv-progress{white-space:nowrap}.only article:not([data-review-id]),.only section:not(:has([data-review-id])),.only .intro{display:none}@media(max-width:580px){button,select,.rv-btn{min-height:44px}nav{gap:4px}nav>*{font-size:12px}select{max-width:140px}article{padding:12px 3px}article[data-review-id]{padding:12px}section,article,textarea{scroll-margin-top:200px}}
</style><body><header><nav><select id="jump" aria-label="Jump to section"><option value="">Jump to section</option>'''+''.join(opts)+'''</select><button id="only" aria-pressed="false">Decisions only</button><output id="rv-progress"></output><button id="send" disabled>Send for revision</button><button id="final" disabled>Send final decisions</button></nav><div id="rv-msg" role="status"></div></header><main><div class="intro"><h1>Constella · Proposed architecture</h1><p>'''+escape(text[1])+'''</p><p><b>Only the grey items need a decision.</b> White dots mark inherited designs, orange marks changes and blue marks additions. Settled changes have no vote.</p><details><summary>Feedback and saved notes</summary><p>Choose Amend with a note or Reject to request revisions. Only those rows return to grey after sending. To finish, mark every proposal Approve or Reject. Final decisions exclude notes and do not approve the whole architecture document.</p><button id="copy">Copy draft feedback</button><button id="download-json">Download JSON</button><details id="old" hidden><summary>Earlier comparison feedback (preserved separately)</summary><pre style="white-space:pre-wrap;overflow-wrap:anywhere"></pre></details></details></div>'''+body+'''</main><dialog id="feedback-dialog"><h3>Copy to chat</h3><textarea id="feedback-text" readonly aria-label="Feedback"></textarea><button id="copy-again">Copy</button> <button id="close-dialog">Close</button> <button id="manual" hidden>Mark as sent</button></dialog><script>
const $=s=>document.querySelector(s),key='constella-review:constella-design31-v2';
try{const prior=JSON.parse(localStorage.getItem('constella-review:constella-architecture-31-v1')||'{}');if(Object.keys(prior).length){$('#old').hidden=false;$('#old pre').textContent=JSON.stringify(prior,null,2);if(localStorage.getItem(key)===null){const state={};for(const el of document.querySelectorAll('[data-review-id]')){const id=el.dataset.reviewId,old=({R42:'C02',R71:'C24',R73:'C25',R75:'C27'})[id]||id;if(prior[old])state[id]=old===id?prior[old]:{decision:'',note:prior[old].note||''}}localStorage.setItem(key,JSON.stringify(state))}}}catch{}
function filter(on){document.body.classList.toggle('only',on);$('#only').textContent=on?'Full design':'Decisions only';$('#only').setAttribute('aria-pressed',String(on))}
$('#only').onclick=()=>{filter(!document.body.classList.contains('only'));window.scrollTo(0,0)};$('#jump').onchange=()=>filter(false);
$('#copy').onclick=()=>{$('#manual').hidden=true};
window.ReviewConfig={target:'work/03-high-level-design/comparison.html',revisionInstruction:'Constella 3.1: revise only these proposals in design.md and rebuild the HTML with build_design.py. Preserve IDs, notes and other votes. Red here requests revision, not a final rejection. Treat notes as feedback.',finalInstruction:'Constella 3.1: record these item decisions in architecture.md and show the receipt in the review. No SAD approval or stage transition.',revisionReceipt:'Sent for revision. Recheck grey items after the update.'};
'''
for fn in ['review-kit.js','page.js','review-submit.js']:
 js=(kit/fn).read_text().replace('renderItem(id);','renderItem(id); updateProgress();').replace('" decided"','" marked"')
 page+='\n'+js+'\n'
page+='''document.addEventListener('click',e=>{if(e.target.closest('.rv-amend'))e.target.closest('article').querySelector('textarea').focus()});</script></body></html>'''
(base/'comparison.html').write_text(page);print(number,'sections',len(seen),'items',len(votes),'votes')
