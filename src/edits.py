# --- hide flat art under the 3D bench
rep("#sv.b3on .fl3{opacity:0}","#sv.b3on .fl3,#sv.m3on .fl3{opacity:0}#sv{position:relative;z-index:1}")
# part art
rep("return `<g class=\"p${cl}\" data-id=\"${id}\">${hz}<g${sx?","return `<g class=\"p${cl}\" data-id=\"${id}\">${hz}<g${id==='hands'||id==='protector'?'':' class=\"fl3\"'}${sx?")
rep("function hole(id){const P_=PART[id],x=P_[1],y=P_[2],r=R2(P_[3]*.62);return `<g pointer-events=\"none\">","function hole(id){const P_=PART[id],x=P_[1],y=P_[2],r=R2(P_[3]*.62);return `<g class=\"fl3\" pointer-events=\"none\">")
rep("data-id=\"mov\"><circle cx=\"304\"","data-id=\"mov\"><g class=\"fl3\"><circle cx=\"304\"")
rep("jewel(425,395,5)}${plateHoles(side)}</g>`}","jewel(425,395,5)}${plateHoles(side)}</g></g>`}")
rep("if(v==='open'){s+=caseSvg(JOB(),{back:true,age:caseAge(),noCrown:true})+`<circle cx=\"300\" cy=\"300\" r=\"244\" fill=\"#1d2125\"/>`+['cc1','cc2'].filter(k=>!has(k)).map(hole).join('')}else hd=holder();","if(v==='open'){s+=`<g class=\"fl3\">`+caseSvg(JOB(),{back:true,age:caseAge(),noCrown:true})+`<circle cx=\"300\" cy=\"300\" r=\"244\" fill=\"#1d2125\"/></g>`+['cc1','cc2'].filter(k=>!has(k)).map(hole).join('')}else hd=`<g class=\"fl3\">${holder()}</g>`;")
rep("else{hd=holder();s+=plate('dial')+`<g opacity=\".9\">","else{hd=`<g class=\"fl3\">${holder()}</g>`;s+=plate('dial')+`<g class=\"fl3\" opacity=\".9\">")
rep("s+=AGE>=2?FLUFF:FLUFF.replace(/<g pointer-events=\"none\" fill=\"none\"[\\s\\S]*?<\\/g>/,'');","s+=`<g class=\"fl3\">${AGE>=2?FLUFF:FLUFF.replace(/<g pointer-events=\"none\" fill=\"none\"[\\s\\S]*?<\\/g>/,'')}</g>`;")
rep("o+=`<g class=\"lift${scr?' ls':''}\">","o+=`<g class=\"${FX.id==='hands'?'':'fl3'}\"><g class=\"lift${scr?' ls':''}\">")
rep("${FX.svg}</g></g></g>`;\n const cu","${FX.svg}</g></g></g></g>`;\n const cu")
rep("if(cu.up)o+=`<circle class=\"cueShd\"","if(cu.up)o+=`<circle class=\"cueShd fl3\"")
# shadows: only under the cased watch pictures
rep("return `<g pointer-events=\"none\">${strap?`<rect x=\"196\"","return `<g pointer-events=\"none\"${v==='front'||v==='caseback'?'':' class=\"fl3\"'}>${strap?`<rect x=\"196\"")
# render hook
rep(":s);swLayer();bench3D(v);",":s);swLayer();bench3D(v);bench3P(v,rot);")
rep("function render(){if(S.idle)return renderIdle();","""// the movement, holder, open case and bench mat as live 3D geometry under the invisible drawing
function bench3P(v,rot=0){if(typeof P3==='undefined'||!ok3()){sv.classList.remove('m3on');if(typeof P3!=='undefined')P3.hide();return false}const J=S.idle?{}:JJ(),c=S.idle?{}:JOB();
 return P3.sync({view:v,job:S.jv+':'+(S.idle?1:0),age:AGE,metal:c.metal,c,caseAge:S.idle?0:caseAge(),caseK:[c.metal,c.case,S.idle?0:caseAge()].join(),has:id=>id==='bj'?has('bj'):S.parts.includes(id),stem:S.idle?0:stemOff('stem',FX&&FX.cue&&FX.cue.slide),rot,tick:!S.idle&&S.tick&&S.parts.includes('balance')&&v!=='dialside',bph:J.bph||18000,idx:S.reg?S.reg.idx:0,dialK:S.idle?'':[S.dialClean,dialAge()].join(),day:new Date().getDate(),fx:FX&&(performance.now()-FX.t<700)?FX:null})}
let dialArtK='',dialArtC=null;const dialWait={};function dialArt3(cb){const c=JOB(),mk=cr90(dialSvg(c,{patina:!S.dialClean,age:dialAge(),grime:S.dialClean?0:PK(JJ().age)})),k=h3(mk);if(k===dialArtK&&dialArtC)return dialArtC;(dialWait[k]=dialWait[k]||[]).push(cb);if(dialWait[k].length>1){const q=dialWait[k];/* one of each caller is enough */dialWait[k]=q.filter((f,i)=>q.findIndex(g=>String(g)===String(f))===i||!/render\(\)/.test(String(f)));return null}WG.raster(mk,1024).then(cv=>{dialArtK=k;dialArtC=cv;const q=dialWait[k];delete dialWait[k];q.forEach(f=>f(cv))}).catch(()=>{delete dialWait[k]});return null}
let ringArtC=null,ringArtD=0;function dateArt3(){const d=new Date().getDate();if(ringArtC&&ringArtD===d)return ringArtC;const c=document.createElement('canvas');c.width=c.height=1024;const g=c.getContext('2d'),k=1024/600;g.fillStyle='#f1eee6';g.fillRect(0,0,1024,1024);g.fillStyle='#15171a';g.font=`700 ${17*k}px Archivo,sans-serif`;g.textAlign='center';g.textBaseline='middle';for(let i=0;i<31;i++){const a=(i-(d-1))*2*Math.PI/31;g.save();g.translate((300+154*Math.cos(a))*k,(300+154*Math.sin(a))*k);g.rotate(a);g.fillText(i+1,0,0);g.restore()}ringArtD=d;return ringArtC=c}
function render(){if(S.idle){renderIdle();sv.dataset.b3k='';sv.classList.remove('b3on');bench3P('idle');return}""")
rep("window.__wb={snap3D,","window.__wb={snap3D,sm,hc:()=>JJ().lvl>=8?'21':'17',stop:()=>JJ().stop,chrono:()=>JJ().chrono,date:()=>!!(JJ().date||(JJ().xc||{}).date),caseShape:c=>CSHP[c.case]?caseBodyD(CSHP[c.case]):null,dialArt:dialArt3,dateArt:dateArt3,PART,")
# movement flips turn the real model over
rep("const rev=v0==='caseback';\n","const rev=v0==='caseback';\n if(!cased&&sv.classList.contains('m3on')&&(view()==='train'||view()==='dialside')&&v0!==view()&&v0!=='open'){sv.style.transition='none';sv.style.opacity=0;if(P3.flip(view()==='dialside',1500,()=>{sv.style.transition='opacity .25s';sv.style.opacity='';flipping=false}))return;sv.style.opacity=''}\n")

rep("function slotLab(id){const P_=PART[id],sz=P_[5];if(!sz)return '';","function slotLab(id){const P_=PART[id],sz=P_[5];if(!sz)return '';if((['klS','dps1','dps2'].includes(id)&&has('dial'))||(id==='klS'&&has('dplt'))||(['pb1','pb2'].includes(id)&&has('balance')))return '';")

# 3D tool pictures
rep("const ICON=id=>`<svg viewBox=\"0 0 64 64\">${(TOOLS.find(t=>t[0]===id)||[])[2]||''}</svg>`;","const ICON=id=>img3(id,`<svg viewBox=\"0 0 64 64\">${(TOOLS.find(t=>t[0]===id)||[])[2]||''}</svg>`);")
rep("<svg viewBox=\"0 0 64 64\">${ic}</svg>${n}</button>`).join('');","${ICON(id)}${n}</button>`).join('');")
# ICON must exist before the rack is filled
_ic="const ICON=id=>img3(id,`<svg viewBox=\"0 0 64 64\">${(TOOLS.find(t=>t[0]===id)||[])[2]||''}</svg>`);"
rep(_ic,"")
rep("$('#tray').innerHTML=TOOLS.map(",_ic+"$('#tray').innerHTML=TOOLS.map(")
rep("const TOOL=Object.fromEntries(TOOLS.map(t=>[t[0],t[1]]));","""const TOOL=Object.fromEntries(TOOLS.map(t=>[t[0],t[1]]));
// a picture of a real 3D model of a tool, supply or part; the drawing stands in until the picture is ready
const img3=(k,fb='',s=160)=>{if(!ok3b())return fb;const u=typeof P3!=='undefined'&&P3.ask?P3.ask(k,s):'';return `<span class="p3w" data-p="${k}" data-s="${s}"${u?' data-ok="1"':''}>${u?`<img src="${u}" alt="" draggable="false">`:fb}</span>`};
const ok3b=()=>{try{return SET.tex!=='low'}catch(e){return true}};
const svg3=(k,fb,s=150,filt='',vb=1)=>{const u=ok3b()&&typeof P3!=='undefined'&&P3.ask?P3.ask(k,s):'';return u?`<g class="p3w" data-ok="1"><image href="${u}" width="${s}" height="${s}"/></g>`:`<g class="p3w" data-p="${k}" data-s="${s}"${vb?' data-vb="1"':''}${ok3b()?'':' data-ok="1"'}${filt?` filter="${filt}"`:''}>${fb}</g>`};""")
# parts in the tray
rep("viewBox=\"${vb(id)}\" data-tid=\"${id}\"","viewBox=\"${tray3(id)&&P3.ask(tray3(id),150)?'0 0 150 150':vb(id)}\" data-tid=\"${id}\"")
rep("<g filter=\"url(#${TK(id)})\">${mini(id)}</g></svg>`","${tray3(id)?svg3(tray3(id),mini(id),150,`url(#${TK(id)})`):`<g filter=\"url(#${TK(id)})\">${mini(id)}</g>`}</svg>`")
rep("function renderTray(){","const tray3=id=>typeof P3!=='undefined'&&P3.ask&&ok3()&&P3.has(id)?`P:${id}:${AGE}`:'';\nfunction renderTray(){")
# stores
rep("pneed'):''}\"><b>${n}</b><p>${d}</p><p class=\"mut\"","pneed'):''}\"><div class=\"pic3\">${img3(id==='crown'?'crown':id,'',300)}</div><b>${n}</b><p>${d}</p><p class=\"mut\"")
rep(".map(u=>card(...u)).join('')",".map(u=>card(...u.slice(0,4),`<div class=\"pic3\">${img3(u[0],'',300)}</div>`)).join('')",2)
# jars
rep("<svg viewBox=\"0 0 60 70\"><rect x=\"8\" y=\"14\" width=\"44\" height=\"52\" rx=\"6\" fill=\"${j[1]}\" opacity=\".85\" stroke=\"#cfd5da\" stroke-width=\"2\"/><rect x=\"4\" y=\"6\" width=\"52\" height=\"10\" rx=\"3\" fill=\"#4a5058\"/></svg>${j[0]}","${img3('jar'+n,`<svg viewBox=\"0 0 60 70\"><rect x=\"8\" y=\"14\" width=\"44\" height=\"52\" rx=\"6\" fill=\"${j[1]}\" opacity=\".85\" stroke=\"#cfd5da\" stroke-width=\"2\"/><rect x=\"4\" y=\"6\" width=\"52\" height=\"10\" rx=\"3\" fill=\"#4a5058\"/></svg>`,240)}${j[0]}")
# mainspring bench
rep("<path d=\"${spiral(120,95,6,2.8,5.2)}\" fill=\"none\" stroke=\"#38507a\" stroke-width=\"3\"/><path d=\"M330,95 ${spiralS()}\" fill=\"none\" stroke=\"#dfe4e8\" stroke-width=\"3\"/></svg>","<g transform=\"translate(35 5) scale(.4722)\">${svg3('sprOld',`<g transform=\"scale(2.12) translate(-35 -5)\"><path d=\"${spiral(120,95,6,2.8,5.2)}\" fill=\"none\" stroke=\"#38507a\" stroke-width=\"3\"/></g>`,360,'',0)}</g><g transform=\"translate(290 -5) scale(.53)\">${svg3('sprNew',`<g transform=\"scale(1.9) translate(-300 0)\"><path d=\"M330,95 ${spiralS()}\" fill=\"none\" stroke=\"#dfe4e8\" stroke-width=\"3\"/></g>`,361,'',0)}</g></svg>")
# tool in use over the part
rep("<g class=\"fxs\"><g class=\"${SD[t]?'wig':t==='tw2'||t==='tw5'||t==='hl'?'pinch':''}\">${ic}</g></g></g>`}","<g class=\"fxs\"><g class=\"${SD[t]?'wig':t==='tw2'||t==='tw5'||t==='hl'?'pinch':''}\">${(()=>{const u=ok3()&&P3.ask(t+'!',420);return u?`<image href=\"${u}\" x=\"-13\" y=\"-27\" width=\"90\" height=\"90\"/>`:ic})()}</g></g></g>`}")
rep("function pickTool(id,force){S.tool=!force&&S.tool===id?null:id;","function pickTool(id,force){S.tool=!force&&S.tool===id?null:id;if(S.tool&&typeof P3!=='undefined'&&P3.ask&&ok3())P3.ask(S.tool+'!',420);")
# styling for the pictures
rep(".tool svg{width:56px;height:56px}",".tool svg{width:56px;height:56px}.p3w{display:block}span.p3w{line-height:0}.tool .p3w{width:66px;height:62px;margin:-2px 0 -4px;display:grid;place-items:center}.p3w img{width:100%;height:100%;object-fit:contain;display:block;pointer-events:none}.recent .p3w,#radial .p3w{width:100%;height:100%}.jar .p3w{width:92px;height:92px;margin:0 auto 4px}.pic3{height:150px;margin:-4px -4px 8px;border-radius:10px;overflow:hidden;display:grid;place-items:center;background:radial-gradient(ellipse 60% 55% at 38% 26%,rgba(255,240,214,.2),transparent 75%),radial-gradient(ellipse at 45% 35%,#4a5257 0%,#262c31 62%,#171b1f 100%)}.pic3 .p3w{width:190px;height:158px}")
# ---------- the watches: studio light, solid hands, raised markers ----------
rep("env:pm.fromScene(new T3.RoomEnvironment(),.035).texture","env:pm.fromScene(typeof P3!=='undefined'?P3.studio(1):new T3.RoomEnvironment(),.025).texture")
rep("rd.toneMappingExposure=.95;","rd.toneMappingExposure=1.06;")
rep("  // crystal: a shallow dome of clear glass that only shows itself in reflections\n",r"""  // hands and applied markers as solid, bevelled metal standing off the dial
  if(o.hd||o.mk){const DG=new T3.Group();if(c.dive)DG.scale.set(.855,.855,1);G.add(DG);const put=(g,m,z,rot=0,x=0,y=0)=>{const q=new T3.Mesh(g,m);q.castShadow=q.receiveShadow=true;q.position.set(x,y,z);q.rotation.z=rot;DG.add(q);return q};
   const X3=(s,d,b)=>new T3.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelThickness:b,bevelSize:b*.9,bevelOffset:-b*.9,bevelSegments:2,curveSegments:16}),sh=p=>new T3.Shape(p.map(q=>new T3.Vector2(q[0],-q[1]))),tarn=ag>=2;
   const tk=k==='dlc'||k==='cer'||k==='carb'?'steel':k,mm=metal(tk,{r:tarn?.5:.13});if(tarn)mm.color.lerp(new T3.Color('#4a3a20'),.5);
   const fresh=!o.age||o.relume,lum=new T3.MeshPhysicalMaterial({color:c.lume||(fresh?'#eef0e2':'#c9ae74'),roughness:.7,metalness:0,envMapIntensity:.5});const RR=232;
   if(o.mk)for(let h=0;h<12;h++){const a=-h*Math.PI/6,vx=r=>r*Math.sin(-a),vy=r=>r*Math.cos(a);if(c.sec==='small'&&h===6||c.chr&&h&&h%3===0||c.date&&h===3)continue;
    if(c.dive&&c.dmk==='arab'&&h%3===0)continue;const plot=(pts,z=25)=>{put(X3(sh(pts),3.6,.7),mm,z,a);const cx=pts.reduce((s,p)=>s+p[0],0)/pts.length,cy=pts.reduce((s,p)=>s+p[1],0)/pts.length,q=pts.map(([x,y])=>[cx+(x-cx)*.74,cy+(y-cy)*(Math.abs(x)>12?.74:.86)]);put(X3(sh(q),2.4,.5),lum,z+2.6,a)};
    if(c.dive&&c.dmk==='plong')plot(h===0?[[-16,-RR*.9],[16,-RR*.9],[16,-RR*.74],[0,-RR*.66],[-16,-RR*.74]]:[[-9,-RR*.9],[9,-RR*.9],[9,-RR*(h%3?.74:.68)],[-9,-RR*(h%3?.74:.68)]]);
    else if(c.dive&&!c.chr){if(h===0)plot([[0,-RR*.72],[-15,-RR*.9],[15,-RR*.9]]);else if(h%3===0)plot([[-7,-RR*.9],[7,-RR*.9],[7,-RR*.7],[-7,-RR*.7]]);else{const g=lathe([[11.5,0],[11.5,3.2],[10.6,4],[9.4,4],[9,3.2]],40);put(g,mm,25,0,vx(RR*.82),vy(RR*.82));put(lathe([[9.2,0],[9.2,3],[7,4],[0,4.4]],40),lum,25,0,vx(RR*.82),vy(RR*.82))}}
    else if(c.gm)continue;
    else if(c.mk==='baton'){const bar=(x,w)=>{const L=RR*.17,s=new T3.Shape();s.moveTo(-w/2,0);s.lineTo(w/2,0);s.lineTo(w/2,1.6);s.lineTo(w*.16,4.6);s.lineTo(-w*.16,4.6);s.lineTo(-w/2,1.6);s.closePath();const g=new T3.ExtrudeGeometry(s,{depth:L,bevelEnabled:false});g.rotateX(Math.PI/2);g.translate(x,RR*.84,0);put(g,mm,25,a)};if(h===0){bar(-5.4,8.6);bar(5.4,8.6)}else bar(0,9)}
    else if(c.mk==='dot'){const r=h%3?7:11;put(new T3.SphereGeometry(r,28,14,0,Math.PI*2,0,Math.PI/2).rotateX(Math.PI/2).scale(1,1,.5),mm,25,0,vx(RR*.78),vy(RR*.78))}}
   if(o.hd){const[H,M,Sx]=o.hd;const dk=['blk','blu','grn','gry'].includes(c.dial),steelish=k==='steel',hc=c.dial==='orn'?'#1b1d20':null,hm=hc?new T3.MeshPhysicalMaterial({color:hc,roughness:.3,clearcoat:.6}):steelish&&dk?metal('rh',{r:tarn?.5:.16}):mm.clone();if(tarn&&steelish&&dk)hm.color.lerp(new T3.Color('#4a3a20'),.5);
    const pd=c.hands==='plong'&&!tarn?new T3.MeshPhysicalMaterial({color:'#ff6a10',roughness:.35,clearcoat:.7}):null;
    const one=(L,w,deg,z,m)=>{const t=c.hands,rot=-deg*Math.PI/180;if(t==='dauphine'){/* two polished facets meeting at a ridge */const v=[0,L,0, w,L*.2,0, 0,L*.2,4.6, 0,-L*.12,0, -w,L*.2,0],f=[0,2,1, 1,2,3, 0,4,2, 4,3,2],g=new T3.BufferGeometry();g.setAttribute('position',new T3.Float32BufferAttribute(v,3));g.setIndex(f);const q=g.toNonIndexed();q.computeVertexNormals();const mt=m.clone();mt.side=T3.DoubleSide;put(q,mt,z,rot)}
     else for(const d of window.__wb.handPath(t,L,w)){const s=shapeFromHand(d);put(X3(s,2.2,Math.min(1.1,w*.16)),m,z,rot)}
     const lp=window.__wb.handLume(t,L,w);if(lp)put(X3(sh(lp),1.2,.3),lum,z+1.6,rot)};
    one(128,11,H*30+M*.5,31,hm);one(196,9,M*6,36.5,pd||hm);const thin=(L,tail,w,deg,z,m,x=0,y=0,hub=5)=>{const s=sh([[-w*.5,tail],[w*.5,tail],[w*.32,-L],[-w*.32,-L]]);put(X3(s,1.1,.25),m,z,-deg*Math.PI/180,x,y);put(lathe([[hub,0],[hub,2.4],[hub-.8,3],[0,3]],28),m,z-.4,0,x,y)},col=x=>new T3.MeshPhysicalMaterial({color:x,roughness:.3,metalness:.1,clearcoat:.8});
    if(c.gmt){const gd=(H%12)*15+M*.25+150,gmx=col('#c8342f');thin(190,20,2.6,gd,28.5,gmx);put(X3(sh([[0,-214],[-11,-188],[11,-188]]),1.4,.3),gmx,28.5,-gd*Math.PI/180);put(X3(sh([[0,-207],[-5,-194],[5,-194]]),.6,.1),lum,30,-gd*Math.PI/180)}
    if(c.chr){thin(40,8,2.4,Sx*6,28,hm,-RR*.42,0,3.6);thin(38,6,2.4,0,28,hm,RR*.42,0,3.6);thin(38,6,2.4,0,28,hm,0,-RR*.42,3.6);thin(222,40,2.2,0,41,c.dial==='wht'?col('#1a1c1f'):hm)}
    if(c.sec==='small')thin(44,10,2.4,Sx*6,28,hm,0,-RR*.5,4);else if(c.sec==='center')thin(212,44,2.4,Sx*6,41,c.dial==='blk'?col('#e8405a'):hm);
    put(lathe([[8,0],[8,12],[7,13.4],[3,13.6],[2.4,13],[0,13]],36),hm,31)}}
""")
rep(" function shapeFromPath(d){"," const shapeFromHand=d=>{const s=new T3.Shape(),tk=d.match(/[MLCZhv]|-?[\\d.]+(?:e-?\\d+)?/g);let i=0,cmd='',x=0,y=0;const n=()=>+tk[i++];while(i<tk.length){if(/[MLCZhv]/.test(tk[i]))cmd=tk[i++];if(cmd==='M'){x=n();y=n();s.moveTo(x,-y);cmd='L'}else if(cmd==='L'){x=n();y=n();s.lineTo(x,-y)}else if(cmd==='h'){x+=n();s.lineTo(x,-y)}else if(cmd==='v'){y+=n();s.lineTo(x,-y)}else if(cmd==='C'){const a=[n(),n(),n(),n(),n(),n()];s.bezierCurveTo(a[0],-a[1],a[2],-a[3],a[4],-a[5]);x=a[4];y=a[5]}else if(cmd==='Z'){s.closePath();cmd=''}else i++}return s};\n function shapeFromPath(d){")
rep("function hand(t,L,w,ang,col,cx,cy){const ps=handPath(t,L,w);","""// luminous paint laid into the hands that carry it
function handLume(t,L,w){if(t==='sword')return[[0,-L*.93],[w*.62,-L*.77],[w*.3,-L*.24],[-w*.3,-L*.24],[-w*.62,-L*.77]];if(t==='plong'){const k=L>150?w*.52:w*.24;return[[0,-L*.93],[k,-L*.76],[k,-L*.3],[-k,-L*.3],[-k,-L*.76]]}if(t==='arrow')return L>150?null:[[0,-L*.93],[w*.66,-L*.71],[-w*.66,-L*.71]];return null}
function hand(t,L,w,ang,col,cx,cy){const lu3=handLume(t,L,w),ps=handPath(t,L,w);""")
rep("<path d=\"${d}\" fill=\"#000\"/>`).join('')}</g>${s}</g>`}\nfunction shade","<path d=\"${d}\" fill=\"#000\"/>`).join('')}</g>${s}${lu3?`<path d=\"M${lu3.map(p=>R2(p[0])+','+R2(p[1])).join('L')}Z\" fill=\"${col==='#6f6b60'||col==='#7d6030'?'#a8905c':'#eef0e2'}\" stroke=\"rgba(0,0,0,.25)\" stroke-width=\".5\"/>`:''}</g>`}\nfunction shade")
rep("window.__wb={snap3D,","window.__wb={handPath,handLume,snap3D,")
# feed the solid hands
rep("dial=dialSvg(c,{patina:!!o.age,age:o.age||0})+handsSvg(c,10,9,30,{tarn:(o.age||0)>=2})+(o.age?","dial=dialSvg(c,{patina:!!o.age,age:o.age||0})+(o.age?")
rep("const op={c,front,dial,back,","const op={c,front,dial,back,hd:o.time||[10,9,30],mk:1,")
rep("hands:handsSvg(c,...t,{}),back};","hands:'',hd:t,mk:1,back};")
rep("const k=h3([o.front,","const k=h3([o.hd?o.hd.join():'',o.mk?o.relume?2:1:0,o.front,")
rep("const k=snap3D({c,front,dial,back,strap,age:ag,","const k=snap3D({c,front,dial,back,strap,mk:has('dial'),relume:S.relume,age:ag,")
# ---------- natural grime: soft, broken tide marks instead of drawn outlines ----------
i=s.index(" const stains=(g,r,n,x0,y0,");j=s.index(" const chunks=(g,r,n,")
s=s[:i]+""" const stains=(g,r,n,x0,y0,rad,rmin,rmax,fill,edge,w)=>{const E=edge.split(','),ec=E.slice(0,3).join(','),ea=+E[3];for(let i=0;i<n;i++){const a=r()*6.283,d=Math.sqrt(r())*rad,cx=x0+Math.cos(a)*d,cy=y0+Math.sin(a)*d,R=rmin+r()*(rmax-rmin),o=r()*40,pts=[],M=180;for(let j=0;j<=M;j++){const t=j/M*6.283,c=Math.cos(t),q=Math.sin(t),rr=R*(.5+.8*fbm(nA,o+c*1.3+4,o+q*1.3+4,3)+.22*fbm(nC,o+c*7+9,o+q*7+9,3));pts.push([cx+c*rr,cy+q*rr,fbm(nC,o+c*2.2+20,o+q*2.2+20,3)])}
  // the dried pool: many faint skins, darkest toward one side
  for(let k=0;k<9;k++){const z=1-k*.055;g.beginPath();pts.forEach(([x,y],j)=>{const X=cx+(x-cx)*z+k*R*.012,Y=cy+(y-cy)*z+k*R*.02;j?g.lineTo(X,Y):g.moveTo(X,Y)});g.closePath();g.fillStyle=`rgba(${fill.split(',').slice(0,3).join(',')},${+fill.split(',')[3]*.17})`;g.fill()}
  // the tide line fades in and out and is soft on the inside
  g.lineCap='round';for(let p=0;p<6;p++){const z=1-p*.011*Math.min(1,60/R),W=w*(.5+p*.75);for(let j=0;j<M;j++){const m=cl((pts[j][2]-.44)*4.2);if(m<=.02)continue;const A=pts[j],B=pts[j+1];g.strokeStyle=`rgba(${ec},${ea*m*(p?.055:.2)})`;g.lineWidth=W;g.beginPath();g.moveTo(cx+(A[0]-cx)*z,cy+(A[1]-cy)*z);g.lineTo(cx+(B[0]-cx)*z,cy+(B[1]-cy)*z);g.stroke()}}}};
"""+s[j:]
rep("chunks(g,r,70,300,300,225,4.5,","chunks(g,r,46,300,300,225,2.5,")
rep("chunks(g,r,30,300,300,225,3,['rgba(225","chunks(g,r,30,300,300,225,1.8,['rgba(225")
rep("chunks(g,r,60,300,300,300,3.5,","chunks(g,r,60,300,300,300,2.4,")
rep("chunks(g,r,190,300,300,290,6,","chunks(g,r,190,300,300,290,3.2,")
rep("const N=480,","const N=640,")
rep("[196,98,40,t*.8]","[150,78,40,t*.8]")
rep("[178,86,34,m*.85]","[138,72,36,m*.85]")
# ---------- close-up panels and the last flat parts, as photographs of 3D models ----------
rep("const SD={sd08:.8,","""// a picture laid exactly over a drawing: side = how many drawing units it spans, centred on cx,cy
const at3=(k,cx,cy,side,fb,px=560)=>{if(!ok3b()||typeof P3==='undefined'||!P3.ask)return fb;const b=[cx-side/2,cy-side/2,side],u=P3.ask(k,px);return u?`<g class="p3w" data-ok="1"><image href="${u}" x="${b[0]}" y="${b[1]}" width="${side}" height="${side}"/></g>`:`<g class="p3w" data-p="${k}" data-s="${px}" data-b="${b.join(' ')}">${fb}</g>`};
const SD={sd08:.8,""")
rep("const tray3=id=>typeof P3!=='undefined'&&P3.ask&&ok3()&&P3.has(id)?`P:${id}:${AGE}`:'';","""const tray3=id=>{if(typeof P3==='undefined'||!P3.ask||!ok3())return '';if(P3.has(id))return `P:${id}:${AGE}`;const c=JOB();if(id==='caseback')return `C:${S.clean?0:caseAge()}`;if(id==='hands'&&!c.stop&&!c.chr)return `H:${c.hands}:${c.metal}:${S.handsClean||JJ().age<1?0:1}:0`;if(id==='dial')return dialArt3(()=>render())?`D:${dialArtK}`:'';return ''};""")
rep("window.__wb={handPath,","window.__wb={dialNow:()=>dialArtC,handPath,")
# cleaning machine
rep(""" <rect x="8" y="10" width="584" height="362" rx="26" fill="#000" opacity=".35" transform="translate(4 6)"/>""",""" <rect x="8" y="10" width="584" height="362" rx="26" fill="#000" opacity=".35" transform="translate(4 6)"/>${at3('X:usM:0',300,190,600,`""")
rep("""x2="${70+i*60}" y2="326"/>`).join('')}</g>
 <rect class="liq\"""","""x2="${70+i*60}" y2="326"/>`).join('')}</g><rect x="476" y="44" width="100" height="294" rx="12" fill="#2a2f34" stroke="#15181b" stroke-width="2"/><rect x="488" y="60" width="76" height="40" rx="5" fill="#0d1a12" stroke="#000"/><circle cx="526" cy="215" r="30" fill="#40474d" stroke="#15181b" stroke-width="3"/><circle cx="526" cy="215" r="22" fill="#59616a"/>`,1000)}
 <rect class="liq\"""")
rep("""<rect x="476" y="44" width="100" height="294" rx="12" fill="#2a2f34" stroke="#15181b" stroke-width="2"/><rect x="488" y="60" width="76" height="40" rx="5" fill="#0d1a12" stroke="#000"/><text id="usT\"""","""<text id="usT\"""")
rep("""<circle class="led" cx="526" cy="150" r="7"/><circle cx="526" cy="215" r="30" fill="#40474d" stroke="#15181b" stroke-width="3"/><circle cx="526" cy="215" r="22" fill="#59616a"/>""","""<circle class="led" cx="526" cy="150" r="7"/>""")
rep("""fill="#2c3238" opacity=".35"/><path d="${mesh}\"""","""fill="#0d1114" opacity=".3" transform="translate(5 8)"/>${us3()?'':`<path d="${mesh}\"""")
rep("""<rect x="242" y="64" width="16" height="22" rx="4" fill="#cfd5da" stroke="#6b737a"/>""","""<rect x="242" y="64" width="16" height="22" rx="4" fill="#cfd5da" stroke="#6b737a"/>`}""")
rep("""return `<g id="usDt">${dirty}</g><g id="usCn" style="opacity:${cl}">${clean}</g>""","""const b3=(a,fb)=>us3()?at3('X:usB:'+a,250,190,340,`<g filter="none">${fb}</g>`,900):fb;return `<g id="usDt">${b3(Math.max(k,2),dirty)}</g><g id="usCn" style="opacity:${cl}">${b3(0,clean)}</g>""")
rep("""  <rect x="98" y="254" width="62" height="40" rx="6" fill="#eef2f4\"""","""  ${us3()?'':`<rect x="98" y="254" width="62" height="40" rx="6" fill="#eef2f4\"""")
rep("""stroke="#222" stroke-width="1.2"/>`).join('')}
 </g>""","""stroke="#222" stroke-width="1.2"/>`).join('')}`}
 </g>""")
rep("function uscSvg(){","const us3=()=>ok3b()&&typeof P3!=='undefined'&&!!P3.ask&&WG.ok();\nfunction uscSvg(){")
# shock setting
rep("""<rect width="400" height="300" rx="14" fill="#2a2e33"/><circle cx="200" cy="150" r="118" fill="#b9c0c6"/>""","""<rect width="400" height="300" rx="14" fill="#15191c"/>${at3('X:shB:0',200,150,300,`<circle cx="200" cy="150" r="118" fill="#b9c0c6"/>""")
rep("""<circle cx="200" cy="150" r="46" fill="#2a2016"/>
""","""<circle cx="200" cy="150" r="46" fill="#2a2016"/>`,840)}
""")
rep("""${cap?`<g class="shkJ"><circle""","""${cap?`<g class="shkJ">${at3('X:shJ:0',200,150,100,`<circle""")
rep("""transform="rotate(-30 190 140)"/></g>`:`<text""","""transform="rotate(-30 190 140)"/>`,300)}</g>`:`<text""")
rep("""stroke="#454b52"/><circle cx="70" cy="232" r="22" fill="url(#shkR)"/><ellipse cx="62" cy="224" rx="8" ry="4" fill="#fff" opacity=".6" transform="rotate(-30 62 224)"/>""","""stroke="#454b52"/>${at3('X:capJ:0',70,232,60,`<circle cx="70" cy="232" r="22" fill="url(#shkR)"/><ellipse cx="62" cy="224" rx="8" ry="4" fill="#fff" opacity=".6" transform="rotate(-30 62 224)"/>`,200)}""")
rep("""aria-label="Lyre spring"><path""","""aria-label="Lyre spring">${at3('X:shS:0',200,150,200,`<path""")
rep("""transform="translate(1.5 2)" opacity=".6"/><rect x="100" y="80" width="200" height="170" fill="transparent"/>""","""transform="translate(1.5 2)" opacity=".6"/>`,600)}<rect x="100" y="80" width="200" height="170" fill="transparent"/>""")
# mainspring change: drum pictures span 92*2/(1.72/2.136) = 228.5 units, scaled to the drawing 1:1
rep("""  <g id="spB"><path""","""  <g id="spB">${at3('drum',cx,cy,SPK(92.6),`<path""")
rep("""stroke="#000" stroke-opacity=".45" stroke-width="3"/></g>
  <g id="spO">${old}</g><g id="spN" opacity="0">${fresh?nw:cl}<circle id="spRing" cx="${cx}" cy="${cy}" r="72" fill="none" stroke="#c9d0d6" stroke-width="7"/><circle cx="${cx}" cy="${cy}" r="72" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.2"/></g>""","""stroke="#000" stroke-opacity=".45" stroke-width="3"/>`,520)}</g>
  <g id="spO">${at3('drumOld',cx,cy,SPK(47),old,300)}</g><g id="spN" opacity="0">${at3(fresh?'drumNew':'drumClean',cx,cy,SPK(69.5),fresh?nw:cl,420)}<g id="spRing">${at3('drumRing',cx,cy,SPK(77),`<circle cx="${cx}" cy="${cy}" r="72" fill="none" stroke="#c9d0d6" stroke-width="7"/>`,460)}</g></g>""")
rep("""  <g id="spA" opacity="0"><circle""","""  <g id="spA" opacity="0">${at3('drumArb',cx,cy,SPK(13),`<circle""")
rep("""l6,3l-6,3z" fill="#9aa2a9"/></g>""","""l6,3l-6,3z" fill="#9aa2a9"/>`,120)}</g>""")
rep("""  <g id="spLid" opacity="0"><circle""","""  <g id="spLid" opacity="0">${at3('drumLid',cx,cy,SPK(80),`<circle""")
rep("""width="10" height="10" fill="#7d858c"/></g>
  <text id="spT\"""","""width="10" height="10" fill="#7d858c"/>`,480)}</g>
  <text id="spT\"""")
rep("function springAnim(fresh,done){","const SPK=r=>r*2*2.1363/1.72;\nfunction springAnim(fresh,done){")
# hands on the cleaning mat
rep("""stroke-width="2"/>${handsSvg(c,10,10,0,{tarn:true})}""","""stroke-width="2"/>${c.stop||c.chr||c.gmt||c.dive?handsSvg(c,10,10,0,{tarn:true}):at3(`H:${c.hands}:${c.metal}:1:1`,300,300,520,handsSvg({...c,sec:''},10,10,0,{tarn:true}),700)+handsSvg({...c,hands:'none3'},10,10,0,{tarn:true})}""")
rep("function hand(t,L,w,ang,col,cx,cy){","function hand(t,L,w,ang,col,cx,cy){if(t==='none3')return '';")
# ---------- the dressed watch on the bench: solid hour and minute hands, only the small moving hands stay drawn ----------
rep("dial,back,strap,mk:has('dial'),relume:S.relume,","dial,back,strap,mk:has('dial'),hd:has('hands')?[S.time[0],S.time[1],0]:null,nosec:1,relume:S.relume,")
rep("(has('hands')?handsSvg(c,...S.time,{run:S.tick,tarn:!S.clean&&JJ().age>=1}):'')+`<g class=\"p fl3\" data-id=\"crystal\">","(has('hands')?(c.stop?handsSvg(c,...S.time,{run:S.tick,tarn:!S.clean&&JJ().age>=1}):`<g class=\"fl3\">${handsSvg({...c,sec:'',chr:0,gmt:0},...S.time,{tarn:!S.clean&&JJ().age>=1})}</g>`+handsSvg({...c,hands:'none3'},...S.time,{run:S.tick,tarn:!S.clean&&JJ().age>=1})):'')+`<g class=\"p fl3\" data-id=\"crystal\">")
rep("if(c.gmt){const gd","if(o.nosec);else{if(c.gmt){const gd")
rep("c.dial==='blk'?col('#e8405a'):hm);\n","c.dial==='blk'?col('#e8405a'):hm)}\n")
rep("roughness:.55,metalness:0,clearcoat:.15,clearcoatRoughness:.4,envMapIntensity:.45})","roughness:.55,metalness:0,clearcoat:.12,clearcoatRoughness:.4,...(['blk','blu','grn','gry'].includes(c.dial)?{envMapIntensity:.22,specularIntensity:.35}:{envMapIntensity:.45})})")
rep("build 22 Dec, 7:45 PM","build 22 Dec, 8:40 PM")
if 'claude:search' not in s:
    i=s.index('</title>')+8
    s=s[:i]+"\n<meta name=\"claude:search\" content=\"A watch repair simulator game. The player takes in worn vintage mechanical watches, opens the case, strips the movement, cleans, oils, rebuilds and regulates it, then hands it back. Realistic 3D watches, tools and movement parts on a green leather bench, with a watch builder, shop and parts store.\">"+s[i:]
# ---------- the last flat views: closed pocket stopwatch, diver with its bezel off, dial on the cleaning mat ----------
rep("function bench3D(v){sv.classList.remove('b3on');const c=JOB();if(!(v==='front'||v==='caseback')||!ok3()||c.stop||c.case==='pocket'||bezOff()||flipping)return;","""// everything the 3D watch on the bench is dressed in right now
function benchArt(c){const ag=caseAge(),strap=c.stop?'':S.strap||'',rot=x=>c.stop?`<g transform="rotate(90 300 300)">${x}</g>`:x;
 return {front:strapSvg(strap)+caseSvg(c,{age:ag,noBez:bezOff()}),back:strapSvg(strap)+rot(caseSvg(c,{back:true,age:ag}))+(has('caseback')?backFace(c,{age:AGE,engr:JJ().engr}):''),strap,nobez:bezOff()?1:0,mk:has('dial')&&!c.stop,hd:has('hands')?[...S.time]:null,relume:S.relume,age:ag,
  dial:(has('dial')?dialSvg(c,{patina:!S.dialClean,age:dialAge(),grime:S.dialClean?0:PK(JJ().age)}):'')+crystalSvg(!S.polished,JJ().age,c.dive,S.polished&&!S.xNew,1)}}
function bench3D(v){sv.classList.remove('b3on');const c=JOB();if(!(v==='front'||v==='caseback')||!ok3()||flipping)return;""")
i=s.index(" const front=strapSvg(strap)+caseSvg(c,{age:ag}),back=strapSvg(strap)");j=s.index(" const want=v+S.jv,put=u=>")
s=s[:i]+" const art=benchArt(c);if(S.tick&&art.hd)art.hd[2]=0;\n"+s[j:]
rep("const k=snap3D({c,front,dial,back,strap,mk:has('dial'),hd:has('hands')?[S.time[0],S.time[1],0]:null,nosec:1,relume:S.relume,age:ag,size","const k=snap3D({c,...art,nosec:S.tick?1:0,size")
rep(",size=Math.round(Math.min(900,Math.max(300,r.width||600))),ag=caseAge(),strap=S.strap||'';",",size=Math.round(Math.min(900,Math.max(300,r.width||600)));")
rep("const k=h3([o.hd?o.hd.join():'',","const k=h3([o.hd?o.hd.join():'',o.nosec||0,o.nobez||0,o.only||'',o.hands||'',")
rep("!ok3()||c.case==='pocket'||c.stop)return `<svg","!ok3())return `<svg")
rep("hd:o.time||[10,9,30],mk:1,","hd:o.time||[10,9,c.stop?4:30],mk:c.stop?0:1,")
# only the hands that really move stay drawn; at rest every hand is solid
rep("(c.stop?handsSvg(c,...S.time,{run:S.tick,tarn:!S.clean&&JJ().age>=1}):`<g class=\"fl3\">","(c.stop?`<g class=\"${S.tick?'':'fl3'}\">${handsSvg(c,...S.time,{run:S.tick,tarn:!S.clean&&JJ().age>=1})}</g>`:`<g class=\"fl3\">")
rep("+handsSvg({...c,hands:'none3'},...S.time,{run:S.tick,tarn:!S.clean&&JJ().age>=1}))","+`<g class=\"${S.tick?'':'fl3'}\">${handsSvg({...c,hands:'none3'},...S.time,{run:S.tick,tarn:!S.clean&&JJ().age>=1})}</g>`)")
# the turn
rep("if(cased&&!c.stop&&c.case!=='pocket'&&typeof WG","if(cased&&typeof WG")
rep("WG.build({c,front:rev?nw:old,dial:rev?nw:old,hands:'',back:rev?old:nw,strap:S.strap,isBr","WG.build({c,...benchArt(c),hands:'',isBr")
rep("cz:1120,R:1024,shared:true,age:ag}).then","cz:1120,R:1024,shared:true}).then")
# pocket case: neck, crown and pusher at twelve instead of a crown at three
rep("  const cx=c.dive?286:278;add(","""  if(pk){add(lathe([[0,0],[30,0],[30,4],[25,8],[22,14],[22,30],[26,33],[26,36],[0,36]],72).rotateX(-Math.PI/2).translate(0,252,0),mSide);const pc=crownGeo(36,20,40);pc.rotateZ(Math.PI/2);pc.translate(0,292,0);add(pc,mSide);add(lathe([[34,0],[33,3],[26,6],[0,7.5]],72).rotateX(-Math.PI/2).translate(0,302,0),mSide)}
  const cx=c.dive?286:278;if(!pk){add(""")
rep("translate(cx+(c.dive?30.2:26.2),0,0),metal(k,{r:.12}));","translate(cx+(c.dive?30.2:26.2),0,0),metal(k,{r:.12}))}")
# bezel off: the bare seat with its retaining groove, and the click spring lying in it
rep("  add(planar(lathe(bz)),mTop);","""  if(o.nobez){add(planar(lathe([[rIn,46],[rIn,58],[rIn+2,60],[rIn+7,60],[rIn+9,58],[rIn+9.5,49],[rIn+13,46],[rIn+17,46],[rIn+18,50],[rIn+20,51.5],[250,51.5],[252,50],[253,45],[262,44.5],[263,43]])),mTop);
   const sm2=metal('steel',{r:ag?.55:.2});if(ag)sm2.color.lerp(new T3.Color('#5a3418'),.55);const P2=[];for(let i=0;i<=40;i++){const a=(200+i*3.1)*Math.PI/180,q=236+(i>34?(i-34)*1.6:0);P2.push(new T3.Vector3(q*Math.cos(a),q*Math.sin(a),54))}add(new T3.TubeGeometry(new T3.CatmullRomCurve3(P2),120,2.1,12),sm2);
   if(ag){const cr2=new T3.MeshPhysicalMaterial({color:'#cfc8b4',roughness:.95}),g3=new T3.IcosahedronGeometry(1,1),im=new T3.InstancedMesh(g3,cr2,520),M=new T3.Matrix4(),q=new T3.Quaternion();let sd=7;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;for(let i=0;i<520;i++){const a=r()*6.283+.4*Math.sin(i),d=rIn+11+r()*r()*28,z=.5+r()*r()*2.4;q.setFromEuler(new T3.Euler(r()*6,r()*6,0));M.compose(new T3.Vector3(d*Math.cos(a),d*Math.sin(a),50.5),q,new T3.Vector3(z*1.3,z,z*.8));im.setMatrixAt(i,M);im.setColorAt(i,new T3.Color(r()<.3?'#7a4a24':r()<.4?'#8d8674':'#d6d0be'))}im.castShadow=im.receiveShadow=true;G.add(im)}}
  else add(planar(lathe(bz)),mTop);""")
# stopwatch hands
rep("   if(o.hd){const[H,M,Sx]=o.hd;","""   if(o.hd&&c.stop&&!o.nosec){const[,M,Sx]=o.hd,cl=(h,r=.3)=>new T3.MeshPhysicalMaterial({color:h,roughness:tarn?.55:r,metalness:c.dial==='blk'?.1:.85,clearcoat:.5}),mn=cl(c.dial==='blk'?'#f1f3f5':'#2a48c0'),sw=c.dial==='blk'?cl('#e8405a'):mn;const L=(p,d,z,m,rot,y=0)=>put(X3(sh(p),d,.3),m,z,rot,0,y);
    const a=-(M%30)*12*Math.PI/180,b=-Sx*6*Math.PI/180;L([[-1.6,8],[1.6,8],[1,-38],[-1,-38]],1.2,28,mn,a,88);put(lathe([[5,0],[5,3],[4,3.8],[0,3.8]],32),mn,27.6,0,0,88);L([[-.8,-224],[.8,-224],[2.6,0],[2.2,30],[-2.2,30],[-2.6,0]],1.3,36,sw,b);put(lathe([[2.4,0],[7.5,0],[7.5,2],[6.8,2.6],[2.4,2.6]],36),sw,36,0,34*Math.sin(b),-34*Math.cos(b));put(lathe([[10,0],[10,9],[8.8,10.4],[4.4,10.6],[4,9.6],[0,9.6]],44),sw,30)}
   if(o.hd&&!c.stop){const[H,M,Sx]=o.hd;""")
# a dial on its own, lying on the mat
rep("  const add=(g,m,cast=true)=>{const me=new T3.Mesh(g,m);","  const solo=o.only==='dial';let hush=false;const add=(g,m,cast=true)=>{const me=new T3.Mesh(g,m);if(solo&&!hush)return me;")
rep("  // dial, its rehaut wall, hands floating just above it\n","""  if(solo){hush=true;const Rd=c.dive?198:232;add(planar(new T3.CircleGeometry(Rd-1,140)).translate(0,0,24),new T3.MeshPhysicalMaterial({map:tDial||tTop,roughness:.55,clearcoat:.12,clearcoatRoughness:.4,...(['blk','blu','grn','gry'].includes(c.dial)?{envMapIntensity:.22,specularIntensity:.35}:{envMapIntensity:.45})}),false);add(lathe([[Rd-1,24],[Rd,23],[Rd,17],[Rd-1,16]],140),metal('yg',{r:.35}));add(new T3.CircleGeometry(Rd,100).translate(0,0,16),mSide);add(new T3.PlaneGeometry(900,900).translate(0,0,2),new T3.ShadowMaterial({opacity:.45}),false);hush=false}
  // dial, its rehaut wall, hands floating just above it
""")
rep("aria-label=\"Dial on the cleaning mat\">${dialSvg(c,{patina:true,age:a,grime:PK(a)*g})}","aria-label=\"Dial on the cleaning mat\">${dialMat(c,a,PK(a)*g)}")
rep("function benchArt(c){","""function dialMat(c,a,g){const flat=dialSvg(c,{patina:true,age:a,grime:g});if(!ok3())return flat;const img=u=>`<image href="${u}" x="0" y="0" width="600" height="600"/>`,id='dm'+S.jv,put=u=>{W3.last[id]=u;const e=document.querySelector('#dialMat');if(e&&e.dataset.k===k)e.innerHTML=img(u)};
 const k=snap3D({c,only:'dial',front:'',dial:flat,back:'',strap:'',mk:!c.stop,relume:0,age:0,size:900,aspect:1,cz:4000,fov:8.58},u=>put(u)),u=W3.cache.get(k)||W3.last[id];return `<g id="dialMat" data-k="${k}">${u?img(u):flat}</g>`}
function benchArt(c){""")
rep("build 22 Dec, 8:40 PM","build 22 Dec, 8:45 PM")
