 var REDUCE = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
 function t(k){ var v = D[lang][k]; return v == null ? D.fr[k] : v; }
 var $=function(id){return document.getElementById(id);};
 function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
 var N=APPS.length;
 var OS_ORDER=["win","mac-arm","mac-intel","appimage","deb","rpi","web"];
 var OS_KEY={"win":"o_win","mac-arm":"o_mac_arm","mac-intel":"o_mac_intel","appimage":"o_lin","deb":"o_deb","rpi":"o_rpi","web":"o_web"};
 var SVG={
  win:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5.5 10 4.5v7H3zM11 4.3 21 3v8.5H11zM3 12.5h7v7l-7-1zM11 12.5h10V21l-10-1.4z"/></svg>',
  mac:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.5 12.6c0-2.4 2-3.5 2-3.6-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9s-1.8-.9-3-.8C7 7.3 5.6 8.2 4.8 9.6c-1.6 2.8-.4 6.9 1.2 9.1.8 1.1 1.7 2.3 2.8 2.3 1.1 0 1.6-.7 2.9-.7s1.7.7 2.9.7c1.2 0 2-1.1 2.7-2.2.9-1.2 1.2-2.4 1.2-2.5 0 0-2.4-.9-2.4-3.7zM14.3 5.6c.6-.8 1.1-1.8 1-2.9-.9 0-2 .6-2.7 1.4-.6.7-1.1 1.8-1 2.8 1 .1 2-.5 2.7-1.3z"/></svg>',
  lin:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3c-2 0-3 2-3 4.5 0 2-1.5 3-2.5 5S4 17 5.5 18.5 9 20 12 20s5 0 6.5-1.5S19 14.5 17.5 12.5 15 9.5 15 7.5C15 5 14 3 12 3z"/><circle cx="10.5" cy="7.5" r=".8" fill="currentColor"/><circle cx="13.5" cy="7.5" r=".8" fill="currentColor"/></svg>',
  rpi:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="6" width="16" height="12" rx="2"/><path d="M8 6V4M12 6V4M16 6V4M8 20v-2M12 20v-2M16 20v-2"/><circle cx="12" cy="12" r="2.5"/></svg>',
  web:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/></svg>'};
 var OS_SVG={"win":SVG.win,"mac-arm":SVG.mac,"mac-intel":SVG.mac,"appimage":SVG.lin,"deb":SVG.lin,"rpi":SVG.rpi,"web":SVG.web};

 /* ---------- titre lettre par lettre */
 document.querySelectorAll("h1 .w").forEach(function(w,wi){var s=w.textContent;w.textContent="";s.split("").forEach(function(c,i){var e=document.createElement("span");e.className="ch";e.textContent=c;e.style.animationDelay=(0.15+wi*0.35+i*0.09)+"s"+(w.classList.contains("duo")?", "+(1.5+i*0.1)+"s":"");w.appendChild(e);});});

 /* ---------- icônes des logiciels sous le titre */
 APPS.forEach(function(a,i){var e=document.createElement("a");e.href="#anneau";e.title=a.name;e.style.animationDelay=(1.2+i*.08)+"s";e.innerHTML='<img src="img/'+a.id+'-icon.png" alt="'+esc(a.name)+'">';e.onclick=function(){go(i);};$("heroIcons").appendChild(e);});

 /* ---------- diaporama de l'en-tête */
 var slides=[].slice.call(document.querySelectorAll(".slide")), si=0, dots=$("dots"), sTimer;
 slides.forEach(function(s,i){var b=document.createElement("button");b.setAttribute("aria-label",String(i+1));b.onclick=function(){show(i);};dots.appendChild(b);});
 function show(i){si=(i+slides.length)%slides.length;slides.forEach(function(s,k){s.classList.toggle("on",k===si);});[].forEach.call(dots.children,function(b,k){b.classList.toggle("on",k===si);});
  var c=$("credit");c.style.opacity=0;setTimeout(function(){c.textContent=slides[si].dataset.c;c.style.opacity=1;},400);
  clearTimeout(sTimer);if(!REDUCE)sTimer=setTimeout(function(){show(si+1);},7000);}
 show(0);

 /* ---------- poussière de lumière */
 (function(){var c=$("dust"),x=c.getContext("2d"),P=[],W,H,dpr=Math.min(2,window.devicePixelRatio||1);
  function rs(){W=c.clientWidth;H=c.clientHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);}
  rs();addEventListener("resize",rs);
  for(var i=0;i<70;i++)P.push({x:Math.random(),y:Math.random(),r:.6+Math.random()*2.2,v:.00015+Math.random()*.0005,a:Math.random()*6.28,h:Math.random()<.5?48:Math.random()<.5?330:195});
  var mx=.5,my=.3;addEventListener("mousemove",function(e){mx=e.clientX/innerWidth;my=e.clientY/innerHeight;});
  function fr(){if(document.hidden||c.getBoundingClientRect().bottom<0){requestAnimationFrame(fr);return;}
   x.clearRect(0,0,W,H);x.globalCompositeOperation="lighter";
   P.forEach(function(p){p.y-=p.v;p.a+=.01;if(p.y<-.05){p.y=1.05;p.x=Math.random();}
    var px=(p.x+Math.sin(p.a)*.01+(mx-.5)*.02*p.r)*W,py=(p.y+(my-.5)*.015*p.r)*H,g=x.createRadialGradient(px,py,0,px,py,p.r*6);
    g.addColorStop(0,"hsla("+p.h+",100%,80%,.9)");g.addColorStop(1,"hsla("+p.h+",100%,70%,0)");x.fillStyle=g;x.beginPath();x.arc(px,py,p.r*6,0,6.3);x.fill();});
   requestAnimationFrame(fr);}
  if(!REDUCE)requestAnimationFrame(fr);})();

 /* ---------- texte tournant : les noms des logiciels */
 var rotI=0,rotTimer;
 function typeRot(){clearTimeout(rotTimer);var words=APPS.map(function(a){return a.name;}),w=words[rotI%words.length],el=$("rotT"),i=0,del=false;
  if(REDUCE){el.textContent=w;rotTimer=setTimeout(function(){rotI++;typeRot();},3000);return;}
  (function step(){if(!del){i++;el.textContent=w.slice(0,i);if(i>=w.length){del=true;rotTimer=setTimeout(step,1600);return;}rotTimer=setTimeout(step,55);}
   else{i--;el.textContent=w.slice(0,i);if(i<=0){rotI++;typeRot();return;}rotTimer=setTimeout(step,25);}})();}

 /* ---------- défilement : barre, menu, parallaxe, apparitions */
 var nav=$("nav"),prog=$("prog"),par=[[".dl .dbg",.15],[".support .sbg",.2]].map(function(a){return [document.querySelector(a[0]),a[1]];});
 function onScroll(){var y=scrollY,h=document.documentElement.scrollHeight-innerHeight;prog.style.width=(h>0?y/h*100:0)+"%";
  nav.classList.toggle("solid",y>innerHeight*.6);
  if(!REDUCE)par.forEach(function(p){if(!p[0])return;var r=p[0].parentElement.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;p[0].style.transform="translate3d(0,"+((r.top+r.height/2-innerHeight/2)*-p[1]).toFixed(1)+"px,0)";});}
 addEventListener("scroll",onScroll,{passive:true});onScroll();
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var el=e.target,sib=[].slice.call(el.parentElement.children).filter(function(n){return n.classList.contains("rv");}),k=Math.max(0,sib.indexOf(el));el.style.transitionDelay=(k%8*0.07)+"s";el.classList.add("in");io.unobserve(el);
   el.querySelectorAll&&count(el);}});},{threshold:.15});
 function observe(){document.querySelectorAll(".rv:not(.in)").forEach(function(e){io.observe(e);});}
 function fmt(n){ try { return n.toLocaleString(t("loc")); } catch(e) { return String(n); } }
 function anim(el,to,ms){if(REDUCE||!to){el.textContent=fmt(to);return;}var t0=null;function f(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/ms),e=1-Math.pow(1-p,3);el.textContent=fmt(Math.round(to*e));if(p<1)requestAnimationFrame(f);}requestAnimationFrame(f);}
 function count(el){el.querySelectorAll("[data-n]").forEach(function(b){anim(b,+b.dataset.n,1400);});}

 /* ---------- système de l'ordinateur */
 function isAppleSilicon(){
  try { var c = document.createElement("canvas").getContext("webgl"), x = c && c.getExtension("WEBGL_debug_renderer_info");
   var r = x ? c.getParameter(x.UNMASKED_RENDERER_WEBGL) : ""; if (/apple m\d|apple gpu/i.test(r)) return true; if (/intel|amd|radeon|nvidia/i.test(r)) return false; } catch(e) {}
  return true;
 }
 function detect(){
  var ua = navigator.userAgent || "", p = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
  if (/android|iphone|ipad|ipod/i.test(ua) || (/mac/i.test(p) && navigator.maxTouchPoints > 1)) return "mobile";
  if (/win/i.test(p) || /windows/i.test(ua)) return "win";
  if (/mac/i.test(p) || /mac os x/i.test(ua)) return isAppleSilicon() ? "mac-arm" : "mac-intel";
  if (/aarch64|arm/i.test(p + ua) && /linux/i.test(p + ua)) return "rpi";
  if (/linux|x11|cros/i.test(p + ua)) return /ubuntu|debian|mint/i.test(ua) ? "deb" : "appimage";
  return null;
 }
 var mine=detect();
 var NAMES={"win":"Windows","mac-arm":"Mac Apple Silicon","mac-intel":"Mac Intel","appimage":"Linux","deb":"Linux","rpi":"Raspberry Pi"};

 /* ---------- dernières versions (API GitHub, mises en cache 15 min) */
 var CACHE="duo.portail.releases.v2", REL={}, cachedOnly=false;
 function pick(assets){
  var best={},score={};
  function put(os,a,s){if(score[os]==null||s>score[os]){best[os]=a;score[os]=s;}}
  assets.forEach(function(a){var n=a.name.toLowerCase();
   if(/sha256|\.blockmap$|\.yml$|\.txt$|\.sig$/.test(n))return;
   var mac=/mac|osx|darwin|\.dmg$/.test(n), arm=/arm64|aarch64|applesilicon|apple-silicon/.test(n), x64=/x64|x86_64|amd64|intel/.test(n);
   if(/\.exe$/.test(n)&&!mac){put("win",a,/setup|install/.test(n)?3:2);return;}
   if(mac&&/\.(dmg|zip)$/.test(n)){var s=/\.dmg$/.test(n)?2:1;if(arm||!x64)put("mac-arm",a,s);if(x64||!arm)put("mac-intel",a,s);return;}
   if(/\.appimage$/.test(n)){if(arm)put("rpi",a,2);else put("appimage",a,2);return;}
   if(/\.deb$/.test(n)){if(arm)put("rpi",a,1);else put("deb",a,2);return;}
   if(/windows.*\.zip$/.test(n)){put("win",a,1);return;}
   if(/\.html$/.test(n)){put("web",a,2);return;}
  });
  return best;
 }
 function digest(list){
  var rels=(list||[]).filter(function(r){return !r.draft;}).sort(function(x,y){return String(y.published_at||"").localeCompare(String(x.published_at||""));});
  // la plus récente dont les fichiers sont prêts (une release en cours de compilation n'a pas encore ses fichiers)
  var st=rels.filter(function(r){return !r.prerelease;}), latest=st.filter(function(r){return pick(r.assets||[]).win;})[0]||st[0]||rels[0];
  var total=0; rels.forEach(function(r){(r.assets||[]).forEach(function(a){if(!/^SHA256SUMS/i.test(a.name)&&Number.isFinite(a.download_count))total+=a.download_count;});});
  if(!latest)return {ver:"",os:{},total:total};
  var os=pick(latest.assets||[]),out={};
  Object.keys(os).forEach(function(k){out[k]={name:os[k].name,url:os[k].browser_download_url};});
  var ver=String(latest.tag_name||latest.name||"").replace(/^(version[_ -]?|v)/i,"").replace(/_/g,".");
  return {ver:ver,os:out,total:total};
 }
 async function fetchAll(){
  var res={};
  await Promise.all(APPS.map(async function(a){
   var r=await fetch("https://api.github.com/repos/Deltapassion/"+a.repo+"/releases?per_page=100",{headers:{Accept:"application/vnd.github+json"}});
   if(!r.ok)throw Error("GitHub HTTP "+r.status);
   res[a.repo]=digest(await r.json());
  }));
  try{var r=await fetch("https://api.github.com/repos/Deltapassion/deltapassion.github.io/releases?per_page=100",{headers:{Accept:"application/vnd.github+json"}});
   if(r.ok){var list=await r.json(),tot=0,lat=null;list.forEach(function(x){if(x.draft)return;if(!lat&&!x.prerelease&&/^suite-/.test(x.tag_name))lat=x;(x.assets||[]).forEach(function(as){if(/^Suite-DUO-/.test(as.name))tot+=as.download_count||0;});});
    if(lat)res.__suite={ver:lat.tag_name.replace(/^suite-/,""),total:tot,names:(lat.assets||[]).map(function(as){return as.name;})};}}catch(e){}
  return res;
 }

 /* ---------- carrousel façon Compiz (Cover Switch) avec reflet :
    l'image du centre est de face, les autres sont de côté, tournées vers le centre et enfoncées vers le fond */
 var c3=$("c3"),ring=$("c3ring"),cards=[],pos=0,tgt=0,CW=500,drag=null,hover=false,inView=false,front=-1,aTimer=null,raf=0;
 var G={gap:0,step:0,depth:0,ang:62};
 var dotsC=$("c3dots");
 APPS.forEach(function(a,i){var f=document.createElement("figure");f.className="c3-card"+(a.photo?" photo":"");f.dataset.i=i;
  var face='<div class="c3-bar"><i></i><i></i><i></i><img src="img/'+a.id+'-icon.png" alt=""><span>'+esc(a.name)+'</span></div><div class="c3-shot"><img class="shot" src="img/'+a.id+'-1.jpg" alt="" draggable="false"><span class="c3-badge"><img src="img/'+a.id+'-icon.png" alt="">'+esc(a.name)+'</span>'+(a.credit?'<span class="c3-credit">📷 '+esc(a.credit)+'</span>':'')+'</div><div class="c3-dim"></div>';
  f.innerHTML='<div class="c3-face">'+face+'</div><div class="c3-refl" aria-hidden="true">'+face+'</div>';
  ring.appendChild(f);cards.push(f);
  var b=document.createElement("button");b.setAttribute("aria-label",a.name);b.onclick=function(){go(i);};dotsC.appendChild(b);});
 function layout(){var w=c3.clientWidth,small=w<700;CW=Math.round(Math.max(220,Math.min(560,w*(small?.6:.4))));var CH=Math.round(CW*.62);
  c3.style.setProperty("--cw",CW+"px");c3.style.setProperty("--ch",CH+"px");
  G.gap=CW*(small?.62:.72);G.step=CW*(small?.16:.2);G.depth=CW*.55;G.ang=small?58:62;
  c3.style.perspective=Math.round(CW*(small?2.6:2.4))+"px";paint();}
 function rel(i){var o=i-pos;o=((o%N)+N)%N;if(o>N/2)o-=N;return o;}
 function paint(){
  cards.forEach(function(f,i){var o=rel(i),ao=Math.abs(o),s=Math.max(-1,Math.min(1,o)),as=Math.abs(s);
   var x=s*G.gap+(o-s)*G.step, z=-as*G.depth-(ao-as)*CW*.06, r=-s*G.ang;
   f.style.transform="translateX("+x.toFixed(1)+"px) translateZ("+z.toFixed(1)+"px) rotateY("+r.toFixed(2)+"deg)";
   f.style.zIndex=String(100-Math.round(ao*10));
   f.style.opacity=ao>3.4?"0":ao>2.6?String(((3.4-ao)/0.8).toFixed(2)):"1";
   f.style.pointerEvents=ao>3?"none":"";
   var dim=Math.min(.55,as*.3+(ao-as)*.08);f.querySelectorAll(".c3-dim").forEach(function(e){e.style.opacity=dim.toFixed(3);});});
  var fi=((Math.round(pos)%N)+N)%N;if(fi!==front){front=fi;panel();}}
 function loop(){raf=0;if(!drag){var d=tgt-pos;pos+=d*(REDUCE?1:.12);if(Math.abs(d)<.001)pos=tgt;}paint();if(drag||pos!==tgt)raf=requestAnimationFrame(loop);}
 function kick(){if(!raf)raf=requestAnimationFrame(loop);}
 function go(i){var cur=Math.round(tgt),d=((i-cur)%N+N)%N;if(d>N/2)d-=N;tgt=cur+d;kick();auto();}
 function step(n){tgt=Math.round(tgt)+n;kick();auto();}
 function auto(){clearTimeout(aTimer);if(REDUCE||hover||drag||!inView||document.hidden)return;aTimer=setTimeout(function(){step(1);},5200);}
 $("c3prev").onclick=function(e){e.stopPropagation();step(-1);};$("c3next").onclick=function(e){e.stopPropagation();step(1);};
 c3.addEventListener("keydown",function(e){if(e.key==="ArrowRight"){step(1);e.preventDefault();}else if(e.key==="ArrowLeft"){step(-1);e.preventDefault();}else if(e.key==="Enter"){zoom(front);}});
 c3.addEventListener("pointerdown",function(e){if(e.button!==0||e.target.closest("button"))return;drag={x:e.clientX,p:pos,v:0,lx:e.clientX,lt:performance.now(),moved:false,id:e.pointerId};clearTimeout(aTimer);});
 c3.addEventListener("pointermove",function(e){if(!drag||e.pointerId!==drag.id)return;var dx=e.clientX-drag.x;if(!drag.moved&&Math.abs(dx)>6){drag.moved=true;c3.classList.add("drag");try{c3.setPointerCapture(e.pointerId);}catch(_){}}
  if(!drag.moved)return;var now=performance.now(),k=1/(G.gap*.9);pos=drag.p-dx*k;var dt=Math.max(1,now-drag.lt);drag.v=-(e.clientX-drag.lx)*k/dt;drag.lx=e.clientX;drag.lt=now;kick();});
 function end(e){if(!drag)return;var d=drag;drag=null;c3.classList.remove("drag");
  if(!d.moved){var f=e.target.closest&&e.target.closest(".c3-card");if(f){var i=+f.dataset.i;if(i===front)zoom(i);else go(i);}auto();return;}
  var proj=pos+Math.max(-2,Math.min(2,d.v*260));tgt=Math.round(proj);kick();auto();}
 c3.addEventListener("pointerup",end);c3.addEventListener("pointercancel",end);
 c3.addEventListener("mouseenter",function(){hover=true;clearTimeout(aTimer);});c3.addEventListener("mouseleave",function(){hover=false;auto();});
 document.addEventListener("visibilitychange",auto);
 new IntersectionObserver(function(es){inView=es[0].isIntersecting;auto();},{threshold:.35}).observe(c3);
 addEventListener("resize",layout);
 function zoom(i){var lb=$("lb");lb.firstChild.src="img/"+APPS[i].id+"-1.jpg";lb.firstChild.alt=APPS[i].name;lb.classList.add("on");}
 $("lb").onclick=function(){this.classList.remove("on");};addEventListener("keydown",function(e){if(e.key==="Escape")$("lb").classList.remove("on");});

 /* ---------- panneau du logiciel de face */
 // identifiant YouTube, ou adresse complète (page du logiciel)
 function vurl(v){return /^https?:/.test(v)?v:"https://youtu.be/"+v;}
 function video(a){var v=a.video||{};return v[lang]||v.en||v.fr||null;}
 function cnt(n){return fmt(n)+" "+(n===1?t("d1"):t("dn"));}
 function panel(){
  var a=APPS[front],r=REL[a.repo],p=$("apanel");
  [].forEach.call(dotsC.children,function(b,k){b.classList.toggle("on",k===front);});cards.forEach(function(f,k){f.classList.toggle("front",k===front);});
  p.classList.add("fade");
  setTimeout(function(){
   p.style.setProperty("--ac",a.color);
   $("apIcon").src="img/"+a.id+"-icon.png";$("apName").textContent=a.name;$("apFam").textContent=t(a.fam==="dj"?"fam_dj":a.fam==="ia"?"fam_ia":"fam_elec");
   $("apVer").textContent=r&&r.ver?t("v_l")+" "+r.ver:"";$("apDesc").textContent=t("d_"+a.id);
   var dl=$("apDl"),as=r&&mine&&r.os[mine];
   if(as){dl.href=as.url;dl.dataset.asset=a.repo+"/"+as.name;dl.querySelector(".dltxt").textContent=t("dlFor")+NAMES[mine];}
   else{dl.href="#dl-"+a.id;delete dl.dataset.asset;dl.querySelector(".dltxt").textContent=t("dl");}
   $("apOther").href="#dl-"+a.id;$("apSite").href=a.site;$("apCode").href="https://github.com/Deltapassion/"+a.repo;
   var v=video(a);$("apVideo").hidden=!v;if(v)$("apVideo").href=vurl(v);
   $("apCount").textContent=r?cnt(r.total):"";
   p.classList.remove("fade");
  },REDUCE?0:180);
 }

 /* ---------- grille de téléchargements */
 function grid(){
  var g=$("appgrid"),h="";
  APPS.forEach(function(a){var r=REL[a.repo],rel="https://github.com/Deltapassion/"+a.repo+"/releases/latest";
   h+='<div class="atile rv" id="dl-'+a.id+'" style="--ac:'+a.color+'"><span class="cnt">'+(r?esc(cnt(r.total)):"")+'</span><div class="th"><img src="img/'+a.id+'-icon.png" alt=""><div><h3>'+esc(a.name)+'</h3><span class="meta">'+esc(t(a.fam==="dj"?"fam_dj":a.fam==="ia"?"fam_ia":"fam_elec"))+(r&&r.ver?" · "+esc(t("v_l"))+" "+esc(r.ver):"")+'</span></div></div><p>'+esc(t("d_"+a.id))+'</p><div class="osb">';
   var any=false;
   if(r)OS_ORDER.forEach(function(o){var x=r.os[o];if(!x)return;any=true;h+='<a href="'+esc(x.url)+'" data-asset="'+esc(a.repo+"/"+x.name)+'" class="'+(o===mine?"mine":"")+'" title="'+esc(x.name)+'">'+OS_SVG[o]+esc(t(OS_KEY[o]))+'</a>';});
   if(!any)h+='<a href="'+rel+'">'+SVG.web+esc(t("allv"))+'</a>';
   h+='</div><div class="links"><a href="'+esc(a.site)+'" target="_blank" rel="noopener">🌐 '+esc(t("b_site"))+'</a>';
   var v=video(a);if(v)h+='<a href="'+vurl(v)+'" target="_blank" rel="noopener">▶ '+esc(t("b_video"))+'</a>';
   h+='<a href="'+rel+'" target="_blank" rel="noopener">'+esc(t("allv"))+'</a></div></div>';});
  g.innerHTML=h;observe();
  g.querySelectorAll("a[data-asset]").forEach(track);
  suite();
  var tot=0,ok=false;APPS.forEach(function(a){var r=REL[a.repo];if(r){tot+=r.total;ok=true;}});if(REL.__suite)tot+=REL.__suite.total;
  document.querySelectorAll(".counter").forEach(function(c){c.hidden=!ok;if(!ok)return;anim(c.querySelector(".total"),tot,1600);c.querySelector(".cntl").textContent=(tot===1?t("d1"):t("dn"))+(cachedOnly?" · "+t("cached"):"");c.title=t("counter_title");});
  $("dlNote").textContent=mine==="mobile"?t("mob"):(Object.keys(REL).length?(mine?t("ok"):t("pick")):t(loaded?"nodata":"loading"));
 }
 var SUITE_FILES=[["win","Suite-DUO-Windows-Setup.exe"],["mac-arm","Suite-DUO-macOS-AppleSilicon.pkg"],["mac-intel","Suite-DUO-macOS-Intel.pkg"],["appimage","Suite-DUO-Linux-x64.run"],["rpi","Suite-DUO-Linux-arm64.run"]];
 function suite(){
  var su=REL.__suite,box=$("suite");box.hidden=!su;if(!su)return;
  $("suVer").textContent=su.ver;
  var m=mine==="deb"?"appimage":mine,h="";
  SUITE_FILES.forEach(function(f){if(su.names.indexOf(f[1])<0)return;h+='<a href="https://github.com/Deltapassion/deltapassion.github.io/releases/latest/download/'+f[1]+'" data-asset="suite/'+f[1]+'" class="'+(f[0]===m?"mine":"")+'" title="'+f[1]+'">'+OS_SVG[f[0]]+esc(t(OS_KEY[f[0]]))+'</a>';});
  $("suBtns").innerHTML=h;$("suBtns").querySelectorAll("a").forEach(track);observe();
 }
 function track(el){el.addEventListener("click",function(){if(window.goatcounter&&goatcounter.count&&el.dataset.asset)goatcounter.count({path:"duo-portail-telechargement-"+el.dataset.asset,title:el.dataset.asset,event:true});});}
 track($("apDl"));

 /* ---------- langue */
 function set(l){
  if (L.indexOf(l) < 0) l = "fr"; lang = l; var d = D[l];
  document.querySelectorAll('[data-i]').forEach(function(e){
   var k = e.dataset.i.split('.'), v = d[k[0]]; if (v == null) v = D.fr[k[0]]; if (k.length > 1) v = v[+k[1]]; if (v != null) e.textContent = v;
  });
  document.documentElement.lang = l; document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';
  $('lang').value = l;
  try { localStorage.setItem('duo.site.lang', l); } catch(e) {}
  front=-1; paint(); grid(); rotI=0; typeRot();
 }
 function first(){
  var q = new URLSearchParams(location.search).get('lang'); if (L.indexOf(q) >= 0) return q;
  try { var s = localStorage.getItem('duo.site.lang'); if (L.indexOf(s) >= 0) return s; } catch(e) {}
  var n = navigator.languages || [navigator.language || 'fr'];
  for (var i = 0; i < n.length; i++) { var c = String(n[i]).slice(0, 2).toLowerCase(); if (L.indexOf(c) >= 0) return c; }
  return 'fr';
 }
 $('footLinks').innerHTML=APPS.map(function(a){return '<a href="'+esc(a.site)+'">'+esc(a.name)+'</a>';}).join('·');
 $('lang').addEventListener('change', function(){ set(this.value); });
 var loaded=false;
 layout(); set(first()); observe();
 // Les compteurs viennent uniquement des fichiers des Releases GitHub, jamais des clics ni des visites.
 var old=null; try { old=JSON.parse(localStorage.getItem(CACHE)||"null"); } catch(e) {}
 if(old&&old.data){REL=old.data;cachedOnly=true;front=-1;paint();grid();}
 if(old&&old.data&&Date.now()-old.ts<15*60*1000){loaded=true;cachedOnly=false;grid();}
 else fetchAll().then(function(res){REL=res;loaded=true;cachedOnly=false;try{localStorage.setItem(CACHE,JSON.stringify({ts:Date.now(),data:res}));}catch(e){}front=-1;paint();grid();})
  .catch(function(){loaded=true;grid();});
