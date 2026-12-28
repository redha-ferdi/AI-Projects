/* pinkred-aiops | Redha Ferdi | Brand: pinkred | 2026 */
'use strict';
const $=id=>document.getElementById(id);
const e=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pct=v=>v==null?'—':(100*v).toFixed(1)+' %';
let last=null;
const label=v=>v==='ABSTAIN'?'Abstention':v;
const metric=(k,v,sub)=>'<div class="metric"><small>'+e(k)+'</small><b>'+e(v)+'</b><small>'+e(sub)+'</small></div>';
const chips=items=>'<div class="chips">'+items.map(x=>'<span class="chip">'+e(x)+'</span>').join('')+'</div>';
async function info(){
 try{
 const r=await fetch('/api/info');if(!r.ok)throw Error('Informations indisponibles');
 const d=await r.json(),v=d.evaluation;
 $('metrics').innerHTML=metric('Tickets d’entraînement',d.training_count,'4 catégories')+metric('Procédures',d.documents,'corpus synthétique')+metric('Exactitude de test',v.correct+'/'+v.count,'jeu de référence')+metric('Couverture',pct(v.coverage),'prédictions acceptées');
 $('evaluation').innerHTML='<p class="summary">Lignes = catégorie attendue · colonnes = prédiction. Couverture : '+e(pct(v.coverage))+' · exactitude sur les prédictions acceptées : '+e(pct(v.accepted_accuracy))+'.</p><div class="tablewrap"><table><thead><tr><th>Attendu / prédit</th>'+v.labels.map(x=>'<th>'+e(label(x))+'</th>').join('')+'</tr></thead><tbody>'+v.labels.map(a=>'<tr><th>'+e(label(a))+'</th>'+v.labels.map(b=>'<td class="'+(a===b?'diag':'')+'">'+e(v.confusion_matrix[a][b])+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
 }catch(err){$('metrics').textContent=err.message}
}
function display(d){
 let html='';
 if(d.classification){
 const c=d.classification;
 html+='<div class="result-card"><div class="result-head"><strong>'+e(label(c.label))+'</strong><span class="pill '+(c.label==='ABSTAIN'?'warn':'')+'">Validation humaine</span></div><p class="summary">Score du meilleur candidat : '+e(pct(c.model_probability))+' · couverture lexicale : '+e(pct(c.coverage))+' · marge : '+e(pct(c.margin))+'</p>';
 const reasons={'No known terms':'Aucun terme connu','Low vocabulary coverage':'Vocabulaire insuffisant','Low model score':'Score insuffisant','Close competing categories':'Catégories trop proches','Candidate identified':'Catégorie candidate identifiée'};
 html+='<p>'+e(reasons[c.reason]||c.reason)+'</p>';
 for(const p of c.probabilities||[]) html+='<div class="barrow"><span>'+e(p.label)+'</span><div class="bar" role="progressbar" aria-label="'+e(p.label)+'" aria-valuenow="'+Math.round(p.score*100)+'"><progress value="'+Math.round(p.score*100)+'" max="100"></progress></div><strong>'+e(pct(p.score))+'</strong></div>';
 if(c.evidence?.length) html+='<h3>Termes déterminants (écart log-vraisemblance)</h3>'+chips(c.evidence.map(x=>x.term+' '+(x.log_advantage>=0?'+':'')+x.log_advantage.toFixed(2)));
 if(c.unknown_terms?.length)html+='<h3>Termes hors vocabulaire</h3>'+chips(c.unknown_terms);
 html+='</div>';
 }
 if(d.knowledge){
 const k=d.knowledge;
 html+='<h3>Sources '+(k.sources.some(s=>'cosine_similarity' in s)?'hybrides':'BM25')+' · '+k.sources.length+'</h3>';
 if(!k.found)html+='<div class="result-card">'+e(k.message)+'</div>';
 for(const s of k.sources) html+='<article class="source"><h3>'+e(s.id+' · '+s.title)+'</h3><small>Score BM25 '+e((s.bm25_score??('cosine_similarity' in s?0:s.score)).toFixed(2))+' · similarité '+e(s.cosine_similarity??'—')+' · couverture '+e(pct(s.coverage))+' · '+e(s.matched_terms.join(', '))+'</small><p>'+e(s.excerpt)+'</p></article>';
 if(k.generation)html+='<div class="result-card"><h3>Synthèse Ollama · à vérifier</h3><p class="report">'+e(k.generation.answer)+'</p><p class="summary">Références : '+e(k.generation.citations.join(', '))+' · citations contrôlées syntaxiquement, fidélité non vérifiée.</p></div>';
 if(k.retrieval_warning)html+='<p class="summary">'+e(k.retrieval_warning)+'</p>';
 if(k.generation_error)html+='<div class="result-card"><span class="pill warn">Mode extractif conservé</span><p>'+e(k.generation_error)+'</p></div>';
 }
 $('result').innerHTML=html;for(const x of $('result').querySelectorAll('[data-width]')) x.style.width=x.dataset.width+'%';
 $('export').disabled=false;
}
$('rag').addEventListener('change',()=>{$('modelbox').hidden=!$('rag').checked;$('model').required=$('rag').checked});
$('hybrid').addEventListener('change',()=>{$('embeddingbox').hidden=!$('hybrid').checked;$('embedding').required=$('hybrid').checked});
$('mode').addEventListener('change',()=>{if($('mode').value==='classify'){$('hybrid').checked=false;$('hybrid').dispatchEvent(new Event('change'));$('hybrid').disabled=true;$('rag').checked=false;$('rag').dispatchEvent(new Event('change'));$('rag').disabled=true}else {$('rag').disabled=false;$('hybrid').disabled=false}});
document.querySelectorAll('[data-example]').forEach(b=>b.addEventListener('click',()=>{$('text').value=b.dataset.example;$('text').focus()}));
$('form').addEventListener('submit',async ev=>{
 ev.preventDefault();$('submit').disabled=true;$('export').disabled=true;last=null;$('feedback').textContent='Analyse en cours…';
 try{
 const payload={text:$('text').value,mode:$('mode').value};if($('rag').checked)payload.ollama_model=$('model').value.trim();
 if($('hybrid').checked)payload.embedding_model=$('embedding').value.trim();
 const r=await fetch('/api/analyze',{method:'POST',headers:{'Content-Type':'application/json','X-Local-Client':'ai-projects'},body:JSON.stringify(payload)});
 const d=await r.json();if(!r.ok)throw Error(d.error||'Analyse impossible');
 last=d;display(d);$('feedback').textContent='Analyse terminée · aucune action exécutée.';
 }catch(err){$('feedback').textContent=err.message;$('result').textContent='Analyse indisponible.'}
 finally{$('submit').disabled=false;}
});
$('export').addEventListener('click',()=>{if(!last)return;const u=URL.createObjectURL(new Blob([JSON.stringify(last,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=u;a.download='pinkred-aiops-result.json';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)});
info();
