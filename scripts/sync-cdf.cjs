"use strict";
// Source-driven, teaching-only CDF export. Do not copy protected assessment banks.
const exporter=(function buildExporter(){
 const P="project/learning/", ROOT="DATA SCIENCE/Common Data Foundations/", BASE=ROOT;
 const groups={
 core:["public_content/v22_source.json","public_content/v4_teaching.json","foundation_expanded.py","course_contents.py","foundation_v3.json","foundation_progression.py","curriculum_v5/teaching_depth.json","templates/learning/data_formats.html","templates/learning/data_format_reading.html","templates/learning/cdf_join_null.html","templates/dictionaries_nested_lesson.html","static/public_learning/v22_source.js","static/learning/dictionaries_nested.js"],
 professional:["professional_content/df_original.md","professional_content/df_visual_extension.md","professional_content/sql_mastery.json","curriculum_v5/teaching_depth.json","static/learning/df_professional.js","static/learning/sql_mastery.js"],
 supplements:["foundation_teaching.json","foundation_guided.json","foundation_videos.json","templates/foundation_beginner_primer.html","templates/foundation_answer_format.html","foundation_v3.json"],
 data:["participants.csv","participant.json","participants.json","participants.xml","sensor.xml"].map(n=>"static/public_learning/data_formats/"+n)
 };
 const modnames=["Introduction to Data","Python Programming","Numerical Computing — NumPy","Data Manipulation — Pandas","Data Quality and Integration","Visualization and Analysis","Reliable Data Practices","Relational Databases and SQL","Applied and Inferential Statistics","Data Engineering and Cloud Infrastructure","Business Intelligence and Data Storytelling","Professional Data+ Preparation"];
 const slugs=["00-introduction-to-data","01-python-programming","02-numpy","03-pandas","04-data-quality-and-integration","05-visualization-and-analysis","06-reliable-data-practices","07-relational-databases-and-sql","08-applied-and-inferential-statistics","09-data-engineering-and-cloud","10-business-intelligence-and-storytelling","11-professional-data-preparation"];
 const file=n=>BASE+slugs[n]+"/README.md";
 const sourceLink=p=>"https://github.com/learnxul-lang/BIH-competence-tracker/blob/main/"+P+p;
 const noPractice=new Set(["classify","type-predict","quiz","stats-assessment"]);
 const get=(f,p)=>{if(typeof f[P+p]!=="string")throw Error("Missing source: "+p);return f[P+p]};
 const json=(f,p)=>JSON.parse(get(f,p));
 const decode=s=>String(s).replace(/&(#x[0-9a-f]+|#\d+|amp|lt|gt|quot|apos|nbsp|times|minus|le|ge|ndash|mdash|rarr|bull);/gi,(m,k)=>{if(k[0]==="#")return String.fromCodePoint(k[1].toLowerCase()==="x"?parseInt(k.slice(2),16):Number(k.slice(1)));return ({amp:"&",lt:"<",gt:">",quot:'"',apos:"'",nbsp:" ",times:"×",minus:"−",le:"≤",ge:"≥",ndash:"–",mdash:"—",rarr:"→",bull:"•"})[k]??m});
 const plain=s=>decode(String(s).replace(/<[^>]*>/g,"")).replace(/\s+/g," ").trim();
 const fence=(s,lang="")=>{const t=String(s).trimEnd();const mark="`".repeat(Math.max(3,...Array.from(t.matchAll(/`+/g),x=>x[0].length+1)));return "\n\n"+mark+lang+"\n"+t+"\n"+mark+"\n\n"};
 const head=(n,title)=>"# Module "+String(n).padStart(2,"0")+" — "+title+"\n\n> Website-aligned teaching edition. Worked teaching examples are included; graded tasks, protected practice/answers and assessment runtimes remain in the BIH member workspace. Static snapshots illustrate default simulation states; use the website for interactions.\n\n[Course contents](../README.md)\n\n";
 const append=(a,b)=>a.trimEnd()+"\n\n"+b.trim()+"\n";
 function renderTemplate(s,topic){
   s=s.replace(/{% for value in "12345" %}([\s\S]*?){% endfor %}/g,(_,block)=>[148,116,84,52,20].map(n=>block.replace(/{% if value == '1' %}[\s\S]*?{% endif %}/g,String(n))).join(""));
   let active=true, stack=[];
   const test=expr=>{const matches=[...expr.matchAll(/topic == "([^"]+)"/g)];if(!matches.length)throw Error("Unhandled template expression: "+expr);return matches.some(x=>x[1]===topic)};
   let out="";
   for(const part of s.split(/({%[\s\S]*?%})/g)){
     if(!part.startsWith("{%")){if(active)out+=part;continue}
     const cmd=part.slice(2,-2).trim();
     if(cmd.startsWith("if ")){const hit=test(cmd.slice(3));stack.push({parent:active,hit});active=active&&hit}
     else if(cmd.startsWith("elif ")){const top=stack.at(-1),hit=!top.hit&&test(cmd.slice(5));top.hit=top.hit||hit;active=top.parent&&hit}
     else if(cmd==="else"){const top=stack.at(-1);active=top.parent&&!top.hit;top.hit=true}
     else if(cmd==="endif"){active=stack.pop().parent}
     else if(cmd.startsWith("static ")&&active){const match=cmd.match(/'public_learning\/data_formats\/([^']+)'/);if(!match)throw Error("Unexpected static tag");out+="../datasets/"+match[1]}
     else if(cmd==="load static"){}
     else if(!active){}
     else throw Error("Unhandled Django template: "+cmd)
   }
   if(stack.length)throw Error("Unbalanced template");return out;
 }
 function runtimeSnapshots(f,run){
   const win={};const raw=get(f,"static/public_learning/v22_source.js");
   const patched=raw.replace(/mountAll\(\);\s*\}\)\(\);\s*$/,"window.exportSpecs=specs;\n})();");
   if(patched===raw)throw Error("V2.2 runtime hook changed");
   run(patched,{window:win,document:{}});
   const result={};
   for(const [id,x] of Object.entries(win.exportSpecs)){
     if(noPractice.has(id))continue;
     const state=Object.fromEntries(x.controls.map(c=>[c.key,c.value]));
     result[id]={title:x.title,note:x.note,inputs:x.controls.map(c=>`${c.label}: ${c.value}${c.options?" (options: "+c.options.join(", ")+")":c.min!==undefined?` (range ${c.min}–${c.max})`:""}`),html:x.fn(state)};
   }
   return result;
 }
 function dictionarySnapshots(f,run){
   const cards={};
   const element=()=>({innerHTML:"",dataset:{},querySelector(){return element()},addEventListener(){},querySelectorAll(){return []}});
   function card(id){if(!cards[id]){const nodes={};cards[id]={nodes,querySelector(sel){return nodes[sel]??(nodes[sel]=element())},addEventListener(){},querySelectorAll(){return []}}}return cards[id]}
   const root={querySelector(sel){const m=sel.match(/data-dn-sim="([^"]+)"/);return m?card(m[1]):sel==="[data-dn-school-path]"?card("school-path"):null}};
   run(get(f,"static/learning/dictionaries_nested.js"),{document:{querySelector(){return root},activeElement:null}});
   return Object.fromEntries(Object.entries(cards).map(([id,c])=>[id,["[data-dn-view]","[data-dn-output]"].map(k=>c.nodes[k]?.innerHTML||"").join("\n")]));
 }
 function professionalSnapshots(f,run){
   const win={},raw=get(f,"static/learning/df_professional.js");
   const pos=raw.lastIndexOf('document.querySelectorAll("[data-df-visual]")');
   if(pos<0)throw Error("Professional runtime hook changed");
   run(raw.slice(0,pos)+"window.exportVisuals={staticVisuals,interactives};\n})();",{window:win,document:{}});
   const result={};
   for(const [id,fn] of Object.entries(win.exportVisuals.staticVisuals)){if(!noPractice.has(id))result[id]={html:fn(),inputs:[]}}
   for(const [id,x] of Object.entries(win.exportVisuals.interactives)){if(!noPractice.has(id))result[id]={title:x.title,html:x.draw({...x.initial}),inputs:Object.entries(x.initial).map(([k,v])=>`${k}: ${v}`)}}
   return result;
 }
 function sqlSnapshots(f,run,rows){
 const escape=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
 class Element{
   constructor(tag){this.tag=tag;this.children=[];this.attrs={};this.dataset={};this.style={};this._text="";this.className=""}
   set textContent(v){this._text=String(v);this.children=[]}
   get textContent(){return this._text+this.children.map(c=>c.textContent).join("")}
   set value(v){this._value=String(v)}
   get value(){return this._value??(this.tag==="select"?this.children[0]?.value??"":"")}
   append(...items){this.children.push(...items)}
   replaceChildren(...items){this.children=items;this._text=""}
   setAttribute(k,v){this.attrs[k]=String(v)}
   addEventListener(){} dispatchEvent(){} focus(){}
 }
 const root=new Element("div"),editor=new Element("textarea");
 const document={body:{classList:{contains: name=>name==="public-classroom-v13"}},createElement:tag=>new Element(tag),createElementNS:(_,tag)=>new Element(tag),querySelector:()=>null,getElementById:id=>id==="sql-visual-cards"?root:id==="sql-code"?editor:id==="sql-visuals"?{textContent:JSON.stringify(rows)}:null};
 run(get(f,"static/learning/sql_mastery.js"),{document});
 function html(el){
   const attrs={...el.attrs};if(el.className)attrs.class=el.className;if(el.tag==="svg")attrs.xmlns="http://www.w3.org/2000/svg";
   return `<${el.tag}${Object.entries(attrs).map(([k,v])=>` ${k}="${escape(v)}"`).join("")}>${escape(el._text)}${el.children.map(html).join("")}</${el.tag}>`;
 }
 const result={};
 for(const card of root.children){
   const id=card.dataset.sqlVisual,controls=card.children.find(x=>x.className==="sql-controls"),output=card.children.find(x=>x.className==="sql-result");
   if(!id||!output)throw Error("Missing SQL visual output");
   const inputs=(controls?.children||[]).map(label=>{
     const field=label.children.find(x=>x.tag==="select"||x.tag==="input");
     if(!field)return label.textContent;
     const labelText=label._text||label.children.find(x=>x.tag==="span")?.textContent||"Input";
     const value=field.tag==="select"?field.children[0]?.textContent:field.value;
     return labelText.trim()+": "+value;
   });
   result[id]={inputs,html:output.children.map(html).join("")};
 }
 if(Object.keys(result).length!==rows.length)throw Error("SQL visual count mismatch");return result;
}
 function htmlConverter(outputs,n){
   let count=0;
   return function convert(input,scope="visual"){
     let s=String(input),tokens=[];
     const hold=x=>`@@CDFTOKEN${tokens.push(x)-1}@@`;
     s=s.replace(/<svg\b[\s\S]*?<\/svg>/gi,svg=>{
       const label=decode(svg.match(/aria-label="([^"]+)"/)?.[1]||svg.match(/<title>(.*?)<\/title>/)?.[1]||"Teaching diagram");
       if(/<script\b|\bon\w+\s*=|<foreignObject\b|(?:href|src)\s*=\s*["'](?:https?:|javascript:|data:)/i.test(svg))throw Error("Unsafe SVG: "+label);
       if(!/\bxmlns=/.test(svg))svg=svg.replace("<svg","<svg xmlns=\"http://www.w3.org/2000/svg\"");
       // The source uses currentColor in its inline SVG; set a neutral readable standalone color.
       svg=svg.replace("<svg ","<svg color=\"#334155\" ");
       const name=scope.replace(/[^a-z0-9-]/gi,"-").toLowerCase()+"-"+(++count)+".svg";
       outputs[BASE+slugs[n]+"/diagrams/"+name]=svg+"\n";
       return hold("\n\n!["+label.replace(/[\[\]]/g,"")+"](diagrams/"+name+")\n\n");
     });
     s=s.replace(/<pre\b[^>]*>([\s\S]*?)<\/pre>/gi,(_,body)=>{const lang=body.match(/class=["'][^"']*language-([a-z0-9]+)/i)?.[1]||"";return hold(fence(decode(body.replace(/^\s*<code[^>]*>/i,"").replace(/<\/code>\s*$/i,"")),lang))});
     s=s.replace(/<table\b[^>]*>([\s\S]*?)<\/table>/gi,(_,body)=>{
       const rows=[...body.matchAll(/<tr\b[^>]*>([\s\S]*?)<\/tr>/gi)].map(m=>[...m[1].matchAll(/<t[dh]\b[^>]*>([\s\S]*?)<\/t[dh]>/gi)].map(c=>plain(c[1]).replace(/\|/g,"\\|")));
       if(!rows.length)return "";
       const width=Math.max(...rows.map(r=>r.length));const row=r=>"| "+Array.from({length:width},(_,i)=>r[i]||"").join(" | ")+" |";
       const header=/<th\b/i.test(body)?rows.shift():Array.from({length:width},(_,i)=>"Column "+(i+1));
       return hold("\n\n"+row(header)+"\n"+row(Array(width).fill("---"))+"\n"+rows.map(row).join("\n")+"\n\n");
     });
     s=s.replace(/<div class="barrow">([\s\S]*?)<\/div><b>([\s\S]*?)<\/b><\/div>/g,(_,a,b)=>"\n"+plain(a)+" — "+plain(b)+"\n");
     s=s.replace(/<a\b[^>]*href=["']([^"']+)["'][^>]*>([\s\S]*?)<\/a>/gi,(_,url,label)=>{if(url.startsWith("javascript:"))return plain(label);if(url.startsWith("#"))return plain(label);return hold("["+plain(label)+"]("+decode(url).replace(/ /g,"%20")+")")});
     s=s.replace(/<code\b[^>]*>([\s\S]*?)<\/code>/gi,(_,c)=>hold("`"+decode(c).replace(/`/g,"\\`")+"`"));
     s=s.replace(/<h([1-6])\b[^>]*>([\s\S]*?)<\/h\1>/gi,(_,level,title)=>"\n\n"+"#".repeat(Math.min(6,Number(level)+3))+" "+plain(title)+"\n\n");
     s=s.replace(/<(?:strong|b)\b[^>]*>([\s\S]*?)<\/(?:strong|b)>/gi,(_,body)=>"**"+body+"**").replace(/<(?:em|i)\b[^>]*>([\s\S]*?)<\/(?:em|i)>/gi,(_,body)=>"*"+body+"*");
     s=s.replace(/<button\b[^>]*>[\s\S]*?<\/button>/gi,"").replace(/<(?:input|select)\b[^>]*>[\s\S]*?<\/select>/gi,"").replace(/<input\b[^>]*>/gi,"").replace(/<noscript\b[^>]*>[\s\S]*?<\/noscript>/gi,"");
     s=s.replace(/<li\b[^>]*>/gi,"\n- ").replace(/<\/li>/gi,"\n").replace(/<br\s*\/?>/gi,"\n").replace(/<hr\b[^>]*>/gi,"\n\n---\n\n").replace(/<\/?(?:p|section|article|div|details|summary|figcaption|figure|nav|ul|ol|dl|dt|dd|output|label)\b[^>]*>/gi,"\n").replace(/<\/?(?:span|small|sup|sub|mark)\b[^>]*>/gi," ").replace(/<[^>]*>/g,"");
     s=decode(s).replace(/[ \t]+\n/g,"\n").replace(/\n[ \t]+/g,"\n").replace(/\n{3,}/g,"\n\n");
     // Nested tokens (e.g. a table inside a simulation) are restored until stable.
     for(let i=0;i<5&&/@@CDFTOKEN\d+@@/.test(s);i++)s=s.replace(/@@CDFTOKEN(\d+)@@/g,(_,k)=>tokens[Number(k)]);
     return s.trim();
   }
 }
 function depthText(d){if(!d)return "";return `#### ${d.title}\n\n${d.explanation}\n\n${d.application}${d.code?fence(d.code,d.key.startsWith("sql-")?"sql":"python")+"**Output**"+fence(d.output??"","text"):""}\n`}
 function pystr(s){s=s.trim();if(s[0]==='"')return JSON.parse(s);if(s[0]!=="'")throw Error("Unexpected Python literal");return s.slice(1,-1).replace(/\\(n|r|t|\\|'|")/g,(_,k)=>({n:"\n",r:"\r",t:"\t","\\":"\\","'":"'","\"":'"'})[k])}
 function focusNotes(f){const text=get(f,"foundation_progression.py").split("\ndef focused_note")[0],result={};for(const m of text.matchAll(/"((?:lab-)\d+)": \{([\s\S]*?)\n    \},/g)){const fields={};for(const v of m[2].matchAll(/^\s+"(title|intro|code|output|transfer)": (.+),$/gm))fields[v[1]]=pystr(v[2]);fields.steps=[...m[2].matchAll(/^\s+\(("(?:[^"\\]|\\.)*"), ("(?:[^"\\]|\\.)*")\),$/gm)].map(v=>[JSON.parse(v[1]),JSON.parse(v[2])]);if(!fields.title||!fields.code||!fields.steps.length)throw Error("Failed to parse focus "+m[1]);result[m[1]]=fields}return result}
 function focusText(x){if(!x)return "";return `#### ${x.title}\n\n${x.intro}\n\n${x.steps.map(([a,b])=>`##### ${a}\n\n${b}`).join("\n\n")}\n\n**Worked example**${fence(x.code,"python")}**Output**${fence(x.output,"text")}**Apply your understanding:** ${x.transfer}\n`}
 function snapshotText(s,conv,id){if(!s)return `\n\n**Website simulation — ${id.replace(/-/g," ")}.** See the interactive lesson on the website; no static result was exported.\n\n`;return `\n\n**${s.title||id.replace(/-/g," ")} — static default state**\n\n${s.note||""}\n\n${s.inputs?.length?"Inputs: "+s.inputs.join("; ")+".\n\n":""}${conv(s.html,id)}\n\n`}
 function generateCore(f,run){
   const out={},catalog=json(f,"public_content/v4_teaching.json"),original=json(f,"public_content/v22_source.json"),labs=json(f,"foundation_v3.json"),depth=Object.fromEntries(json(f,"curriculum_v5/teaching_depth.json").map(x=>[x.key,x])),focus=focusNotes(f);
   const mapped=get(f,"foundation_expanded.py").split("UNIT_LESSONS = {")[1].split("\n}")[0];
   const owners={};for(const m of mapped.matchAll(/"(lab-\d+)":\s*\[([\s\S]*?)\]/g)){for(const k of m[2].matchAll(/"(v4-[^"]+)"/g))if(!owners[k[1]])owners[k[1]]=m[1]}
   Object.assign(owners,{"v4-04-data-cleaning":"lab-20","v4-04-types-dates-and-valid-ranges":"lab-23","v4-08-rules-and-testing":"lab-32"});
   const titles=[...get(f,"course_contents.py").matchAll(/^\s*\("([^"]+)", \(/gm)].map(x=>x[1]);if(JSON.stringify(titles)!==JSON.stringify(modnames))throw Error("Website module map changed: update exporter");
   if(catalog.lessons.length!==43||labs.labs.length!==34||Object.keys(depth).length!==64)throw Error("Curriculum count changed: update exporter");
   const sourceMap=Object.fromEntries(catalog.lessons.map(r=>[r.id,r])),visuals=runtimeSnapshots(f,run),dict=dictionarySnapshots(f,run);
   const docs=Array.from({length:12},(_,n)=>head(n,modnames[n])),conv=Array.from({length:12},(_,n)=>htmlConverter(out,n)),seen=[],depthSeen=[],simulationIds=new Set(),dictIds=new Set();
   const rawSource=id=>{const items=original.parts[id];if(!items)throw Error("Missing original blocks "+id);return items.filter(p=>Object.hasOwn(p,"html")).map(p=>p.html).join("\n")};
   const insertVisuals=(html,n)=>html.replace(/<div\b[^>]*data-v22-demo="([^"]+)"[^>]*>\s*<\/div>/g,(_,id)=>{if(noPractice.has(id)||original.private_demo_ids.includes(id))return "<p>Interactive reinforcement is available in the BIH member workspace.</p>";if(!visuals[id])throw Error("Missing public visual "+id);simulationIds.add(id);const x=visuals[id];return `<section><h4>${x.title} — static default state</h4><p>${x.note}</p><p>Inputs: ${x.inputs.join("; ")}</p>${x.html}</section>`});
   const readTopics={"v4-01-functions-modules-and-classes":"python","v4-02-arrays-and-vectorisation":"numpy","v4-03-loading-and-inspecting-data":"pandas","v4-06-bar-and-line-charts":"matplotlib","v4-07-exploratory-data-analysis":"eda"};
   function topicText(id,n,override=null){
     const row=sourceMap[id];if(!row)throw Error("Unknown lesson "+id);
     if(override===null){if(seen.includes(id))throw Error("Duplicate topic "+id);seen.push(id)}
     let html=override??rawSource(id);
     if(override===null){
       if(id==="v4-00-structure-sources-and-observations"){const extra=get(f,"templates/learning/data_formats.html");const anchor="<p>Sources include";html=html.includes(anchor)?html.replace(anchor,extra+anchor):html+extra}
       if(readTopics[id])html+=renderTemplate(get(f,"templates/learning/data_format_reading.html"),readTopics[id]);
       if(id==="v4-05-merging")html+=get(f,"templates/learning/cdf_join_null.html");
     }
     let content=conv[n](insertVisuals(html,n),id);
     if(depth[id]&&override===null){content=append(content,depthText(depth[id]));depthSeen.push(id)}
     return `### ${row.title}\n\n<!-- lesson:${id} -->\n\n${content}\n`;
   }
   docs[0]=append(docs[0],"## Course guide\n\n> Historical V2.2 source overview. Its original ten-module roadmap and nine supplementary labs are preserved for context; use the current 12-module navigation and official V3 progression above.\n\n"+conv[0](insertVisuals(rawSource("source-overview").replace("Python for Data — Common Foundations V2.2","Common Data Foundations"),0),"course-guide"));
   for(const row of catalog.lessons.filter(r=>r.id.startsWith("v4-00-")))docs[0]=append(docs[0],topicText(row.id,0));
   docs[1]=append(docs[1],topicText("v4-01-setup-and-first-program",1));
   for(const lab of labs.labs){
     const k="lab-"+lab.id,n=lab.phase;
     docs[n]=append(docs[n],`## Lab ${lab.id} learning notes — ${lab.title}\n\n<!-- unit:${k} -->`);
     if(focus[k])docs[n]=append(docs[n],focusText(focus[k]));
     if(k==="lab-06"){
       let html=get(f,"templates/dictionaries_nested_lesson.html");
       // Insert every actual default simulation output next to its original card.
       html=html.replace(/(<div\b[^>]*data-dn-sim="([^"]+)"[^>]*>)/g,(_,start,id)=>{if(!dict[id])throw Error("Missing dictionary simulation "+id);dictIds.add(id);return start+"<p>Static default state</p>"+dict[id]});
       html=html.replace(/(<div\b[^>]*data-dn-school-path[^>]*>)/g,(_,start)=>start+(dict["school-path"]||""));
       docs[n]=append(docs[n],conv[n](html,"dictionaries-nested"));
       if(depth[k]){docs[n]=append(docs[n],depthText(depth[k]));depthSeen.push(k)}
       const originalCollection=rawSource("v4-01-collections");const split=originalCollection.search(/<h[1-6]>Dictionaries: keys, values and nested records<\/h[1-6]>/);
       if(split>=0)docs[n]=append(docs[n],"### Original dictionary reference examples\n\n"+conv[n](insertVisuals(originalCollection.slice(split),n),"dictionary-reference"));
       continue;
     }
     for(const row of catalog.lessons.filter(r=>owners[r.id]===k&&!r.id.startsWith("v4-00-")&&r.id!=="v4-01-setup-and-first-program"&&r.id!=="v4-09-integrated-data-investigation")){
       if(k==="lab-05"&&row.id==="v4-01-collections"){
         const html=rawSource(row.id),split=html.search(/<h[1-6]>Dictionaries: keys, values and nested records<\/h[1-6]>/);if(split<0)throw Error("Collections split missing");
         docs[n]=append(docs[n],topicText(row.id,n,html.slice(0,split)));seen.push(row.id);
       }else docs[n]=append(docs[n],topicText(row.id,n));
     }
     if(depth[k]){docs[n]=append(docs[n],depthText(depth[k]));depthSeen.push(k)}
   }
   docs[11]=append(docs[11],"## Integrated project preparation\n\n"+topicText("v4-09-integrated-data-investigation",11));
   if(seen.length!==43||new Set(seen).size!==43||new Set(depthSeen).size!==38||dictIds.size!==9)throw Error("Core coverage mismatch: "+JSON.stringify({topics:seen.length,depth:depthSeen.length,dict:dictIds.size}));
   for(let n=0;n<12;n++)out[file(n)]=docs[n];
   out[BASE+"core-coverage.json"]=JSON.stringify({publicLessonIds:seen,officialLabIds:labs.labs.map(l=>"lab-"+l.id),v5TeachingIds:depthSeen,sourcePublicVisualIds:[...simulationIds].sort(),dictionaryVisualIds:[...dictIds].sort(),privateBlocksExcluded:true},null,2)+"\n";
   return out;
 }
 function generateProfessional(f,run){
   const out={},original=get(f,"professional_content/df_original.md"),ext=get(f,"professional_content/df_visual_extension.md"),sql=json(f,"professional_content/sql_mastery.json"),depth=Object.fromEntries(json(f,"curriculum_v5/teaching_depth.json").map(x=>[x.key,x])),visuals=professionalSnapshots(f,run),sqlVisuals=sqlSnapshots(f,run,sql.flatMap(row=>row.visuals));
   const bySection=s=>Object.fromEntries([...s.matchAll(/^# (DF\d{3}) — .+$/gm)].map((m,i,a)=>[m[1].toLowerCase(),s.slice(m.index,a[i+1]?.index??s.length).trim()]));
   const a=bySection(original),b=bySection(ext),map={df004:4,df002:6,df003:6,df001:7,df005:8,df006:9,df008:9,df007:10,df009:10,df010:11};
   const docs={},conv=Array.from({length:12},(_,n)=>htmlConverter(out,n)),ids=[],visualIds=new Set(),sqlVisualIds=[];
   function mdVisuals(md,n){
     // Keep the original Markdown, changing only heading nesting, math delimiters and visual slots.
     return md.replace(/^# /gm,"## ").replace(/\\\[([\s\S]*?)\\\]/g,(_,x)=>"\n\n$$\n"+x.trim()+"\n$$\n\n").replace(/\\\((.*?)\\\)/g,(_,x)=>"$"+x+"$").replace(/^\[\[visual:([a-z0-9-]+)\]\]$/gm,(_,id)=>{
       if(noPractice.has(id))return "**Interactive practice:** available in the BIH member workspace.";
       if(!visuals[id])throw Error("Missing professional visual "+id);visualIds.add(id);return snapshotText(visuals[id],conv[n],id);
     });
   }
   if(Object.keys(a).length!==10||Object.keys(b).length!==10||sql.length!==16)throw Error("Professional coverage changed");
   for(const [id,n] of Object.entries(map)){
     const title=a[id].split("\n")[0].replace(/^# /,"");
     let content=`<!-- professional:${id} -->\n\n`+mdVisuals(a[id],n)+"\n\n### Additional teaching and visual examples\n\n"+mdVisuals(b[id],n)+"\n\n"+depthText(depth[id]);
     ids.push(id);docs[n]=append(docs[n]||"",content);
     if(id==="df001"){
       for(const row of sql){
         let item=`## ${row.number} — ${row.title}\n\n<!-- sql:${row.id} -->\n\n${mdVisuals(row.notes,n)}\n\n${depthText(depth[row.id])}`;
         ids.push(row.id);
         for(const v of row.visuals){sqlVisualIds.push(v.id);item=append(item,`#### ${v.title} — static teaching guide\n\n${v.caption}\n\n${v.items.length?v.items.map(x=>"- "+x.replace(/\|/g," — ")).join("\n")+"\n":""}${v.sql?"**Worked query**"+fence(v.sql,"sql"):""}\n${snapshotText(sqlVisuals[v.id],conv[n],v.id)}\n*Use the website SQL lesson for interactive controls and execution.*`)}
         docs[n]=append(docs[n],item);
       }
     }
   }
   for(const [n,doc] of Object.entries(docs))out[BASE+slugs[Number(n)]+"/professional-notes.md"]=doc;
   out[BASE+"professional-coverage.json"]=JSON.stringify({professionalLessonIds:Object.keys(a),sqlLessonIds:sql.map(x=>x.id),v5TeachingIds:ids,professionalVisualIds:[...visualIds].sort(),sqlVisualIds,privatePracticeExcluded:true},null,2)+"\n";
   return out;
 }
 function generateSupplements(f){
   const out={},teach=json(f,"foundation_teaching.json"),guided=json(f,"foundation_guided.json"),videos=json(f,"foundation_videos.json"),labs=json(f,"foundation_v3.json");
   const conv=htmlConverter(out,1);
   let doc="# Supplementary and fallback teaching notes\n\nThese are the website's original core teaching explanations and guided examples, displayed when expanded teaching is unavailable or during demonstration. They are not additional mandatory laboratories. Independent exercises, answer reveals and official contracts are excluded.\n";
   for(const l of labs.labs){
     const a=teach[l.id],g=guided[l.id];if(!a||!g)throw Error("Missing supplementary teaching "+l.id);
     doc=append(doc,`## Lab ${l.id} — ${l.title}\n\n${a.explanation.join("\n\n")}\n\n**Analogy:** ${a.analogy}\n\n### Syntax\n\n${a.syntax.map(x=>"- `"+x.code+"`: "+x.meaning).join("\n")}\n\n### Worked example${fence(l.example,"python")}\n### Trace\n\n${a.trace.map(x=>"- **"+x.label+":** "+x.state+" — "+x.detail).join("\n")}\n\n### Common mistakes\n\n${a.mistakes.map(x=>"- "+x.mistake+" — "+x.fix).join("\n")}\n\n**Career application:** ${a.career}\n\n### Guided demonstration: ${g.title}${fence(g.code,"python")}**Output**${fence(g.output,"text")}${g.steps.map(x=>"- "+x).join("\n")}`);
   }
   doc=append(doc,"## Beginner primer\n\n"+conv(get(f,"templates/foundation_beginner_primer.html"),"beginner-primer"));
   doc=append(doc,"## Companion videos\n\n"+Object.entries(videos).map(([group,rows])=>"### "+group+"\n\n"+rows.map(x=>"- ["+(x.title||x.label||x.id)+"](https://www.youtube.com/watch?v="+x.id+")").join("\n")).join("\n\n"));
   out[BASE+"supplementary-teaching.md"]=doc;
   return out;
 }
 function generateData(f){return Object.fromEntries(groups.data.map(p=>[BASE+"datasets/"+p.split("/").at(-1),get(f,p)]))}
 function index(out,hashes){
   const core=JSON.parse(out[BASE+"core-coverage.json"]),prof=JSON.parse(out[BASE+"professional-coverage.json"]);
   const allDepth=[...core.v5TeachingIds,...prof.v5TeachingIds];if(allDepth.length!==64||new Set(allDepth).size!==64||prof.sqlLessonIds.length!==16||prof.professionalLessonIds.length!==10)throw Error("Full curriculum coverage failure");
   for(let n=0;n<12;n++){
     const sub=BASE+slugs[n]+"/professional-notes.md";if(out[sub])out[file(n)]=append(out[file(n)],"## Professional teaching and applications\n\n[Read the complete professional teaching and SQL notes for this module](professional-notes.md).");
   }
   out[BASE+"README.md"]="# Common Data Foundations (CDF)\n\n**Beginner to Intermediate Competency Programme**\n\nA comprehensive, practice-driven programme designed to develop foundational and intermediate competencies in Python programming, data processing, data manipulation, visualisation and exploratory data analysis, preparing learners for specialised data career pathways.\n\nThis edition is generated from the same public teaching sources that the website assembles. V3 remains the official assessment version. V4/V5 teaching is subject to website publication and assessment activation settings. Static diagrams preserve default render states; GitHub Markdown cannot run the website's interactive JavaScript or Python/SQL studio. Protected questions, answer reveals, learner records, graded lab contracts and private runtime blocks are excluded.\n\n## Course contents\n\n"+modnames.map((m,i)=>`- [Module ${String(i).padStart(2,"0")} — ${m}](${slugs[i]}/README.md)`).join("\n")+"\n- [Supplementary and fallback teaching](supplementary-teaching.md)\n- [Synthetic data files](datasets/)\n- [Historical course references](Course%20history.md)\n\nThe final capstone remains in the official website workspace.\n\n## Export verification\n\n- 43 original teaching lesson IDs; 34 official laboratory teaching units.\n- 64 V5 teaching additions integrated by owning topic; 10 professional topics and 16 SQL lessons.\n- "+core.sourcePublicVisualIds.length+" source-runtime visual default states, "+core.dictionaryVisualIds.length+" dictionary simulation default states, "+prof.professionalVisualIds.length+" professional visual default states, "+prof.sqlVisualIds.length+" SQL visual default states and worked-query guides.\n- "+Object.keys(out).filter(p=>p.endsWith(".svg")).length+" standalone SVG diagram assets (embedded in the relevant notes).\n- [Core coverage](core-coverage.json) · [Professional coverage](professional-coverage.json) · [Source integrity manifest](source-manifest.json).\n\nSource of truth: [BIH Competence Tracker](https://github.com/learnxul-lang/BIH-competence-tracker). Generated files are checked by `scripts/sync-cdf.cjs`; update the source rather than hand-editing generated notes.\n";
   out[BASE+"source-manifest.json"]=JSON.stringify({schema:1,sourceRepository:"learnxul-lang/BIH-competence-tracker",sourceBlobs:Object.fromEntries(Object.entries(hashes).sort(([a],[b])=>a<b?-1:a>b?1:0)),files:Object.keys(out).sort()},null,2)+"\n";
   return out;
 }
 return {P,ROOT,BASE,groups,generateCore,generateProfessional,generateSupplements,generateData,index};
})();
module.exports=exporter;
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),vm=require("node:vm");
 const [src,dst,mode="--check"]=process.argv.slice(2);if(!src||!dst||!["--check","--write"].includes(mode))throw Error("Usage: node scripts/sync-cdf.cjs <tracker checkout> <learning resources checkout> --check|--write");
 const files={},hashes={};for(const p of new Set(Object.values(exporter.groups).flat().map(x=>exporter.P+x))){const raw=fs.readFileSync(path.join(src,p));files[p]=raw.toString("utf8");hashes[p]=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");}
 const run=(code,globals)=>vm.runInNewContext(code,globals,{timeout:5000,contextCodeGeneration:{strings:false,wasm:false}});
 const out=exporter.index({...exporter.generateCore(files,run),...exporter.generateProfessional(files,run),...exporter.generateSupplements(files),...exporter.generateData(files)},hashes);
 const base=path.join(dst,exporter.BASE);function walk(dir){return fs.existsSync(dir)?fs.readdirSync(dir,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(dir,e.name)):[path.join(dir,e.name)]):[]}
 const historical=new Set(["Course history.md","V2.2 Teaching Lessons.json","V4 Curriculum and Infrastructure Strategy.md","V5 Teaching Depth.md","modules"]);
 const stale=walk(base).filter(p=>!historical.has(path.relative(base,p).split(path.sep)[0])).map(p=>path.relative(dst,p).split(path.sep).join("/")).filter(p=>!(p in out));
 // JavaScript engines can differ by a few ULPs in trig/exp results. Compare SVG geometry at
 // 1e-6 coordinate units (far below one displayed pixel), not raw floating-point strings.
 // Other attributes, diagram labels, Markdown, datasets and source hashes remain exact.
 const geometry=s=>s.replace(/\b(d|points|transform|x|y|x1|x2|y1|y2|cx|cy|r|rx|ry|width|height|viewBox|stroke-width|stroke-dasharray)="([^"]*)"/g,(_,name,value)=>name+'="'+value.replace(/-?(?:\d+\.\d{7,}(?:e[+-]?\d+)?|\d+(?:\.\d+)?e[+-]?\d+)/gi,v=>String(Number(Number(v).toFixed(6))))+'"');
 const same=(p,a,b)=>p.endsWith(".svg")?geometry(a)===geometry(b):a===b;
 const changed=Object.entries(out).filter(([p,c])=>!fs.existsSync(path.join(dst,p))||!same(p,fs.readFileSync(path.join(dst,p),"utf8"),c)).map(([p])=>p);
 if(mode==="--check"){if(stale.length||changed.length){console.error("CDF drift:",{changed,stale});process.exitCode=1;}else console.log("CDF parity verified:",Object.keys(out).length,"files");}
 else {for(const p of stale)fs.unlinkSync(path.join(dst,p));for(const [p,c] of Object.entries(out)){const dest=path.join(dst,p);fs.mkdirSync(path.dirname(dest),{recursive:true});fs.writeFileSync(dest,c)}console.log("CDF exported:",Object.keys(out).length,"files");}
}
