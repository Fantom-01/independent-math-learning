// Original explanatory SVG diagrams for the calculus volume.
// All coordinates derive from the printed examples; diagrams are illustrations, not proofs.
const ink='#234654',accent='#487e94',pale='#edf3f5',blue='#cbdfe8',warm='#d9a441',green='#5d8a6b',red='#a85d50';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const t=(x,y,s,size=15,anchor='middle',fill=ink,weight='400')=>`<text x="${x}" y="${y}" fill="${fill}" font-size="${size}" font-weight="${weight}" text-anchor="${anchor}" font-family="Arial,sans-serif">${esc(s)}</text>`;
const line=(x,y,a,b,extra='')=>`<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const rect=(x,y,w,h,fill=pale,extra='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${fill}" stroke="${ink}" ${extra}/>`;
function arrow(x,y,a,b,color=accent,width=2){
 const theta=Math.atan2(b-y,a-x),r=8;
 return `<path d="M${x},${y} L${a},${b} M${a-r*Math.cos(theta-.45)},${b-r*Math.sin(theta-.45)} L${a},${b} L${a-r*Math.cos(theta+.45)},${b-r*Math.sin(theta+.45)}" fill="none" stroke="${color}" stroke-width="${width}"/>`;
}
const dot=(x,y,color=accent,r=4)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${color}"/>`;
const wrap=(id,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-',' '))}</title>${s}</svg>`;
let plotSeq=0;
function plot({left=62,top=22,w=500,h=195,xmin=-1,xmax=5,ymin=-1,ymax=5,equal=false,grid=true,axes=true,xLabel='x',yLabel='y',clip=true}={}){
 if(equal){
  const scale=Math.min(w/(xmax-xmin),h/(ymax-ymin)),nw=scale*(xmax-xmin),nh=scale*(ymax-ymin);
  left+=(w-nw)/2;top+=(h-nh)/2;w=nw;h=nh;
 }
 const x=v=>left+(v-xmin)*w/(xmax-xmin),y=v=>top+h-(v-ymin)*h/(ymax-ymin);
 const id=`p${++plotSeq}`;
 let s='';
 if(grid){
  const xs=Math.max(1,Math.round((xmax-xmin)/1)),ys=Math.max(1,Math.round((ymax-ymin)/1));
  for(let i=0;i<=xs;i++){const v=xmin+(xmax-xmin)*i/xs;s+=line(x(v),top,x(v),top+h,'opacity=".09"');}
  for(let j=0;j<=ys;j++){const v=ymin+(ymax-ymin)*j/ys;s+=line(left,y(v),left+w,y(v),'opacity=".09"');}
 }
 s+=`<defs><clipPath id="clip-${id}"><rect x="${left}" y="${top}" width="${w}" height="${h}"/></clipPath></defs>`;
 if(axes){
  s+=arrow(left,y(0),left+w+9,y(0),ink)+arrow(x(0),top+h,x(0),top-6,ink);
  s+=t(left+w+18,y(0)+5,xLabel,13)+t(x(0)-12,top-4,yLabel,13);
  for(let v=Math.ceil(xmin);v<=xmax;v++){if(v!==0&&Math.abs(v)<=20)s+=t(x(v),y(0)+16,v,11);}
  for(let v=Math.ceil(ymin);v<=ymax;v++){if(v!==0&&Math.abs(v)<=20)s+=t(x(0)-8,y(v)+4,v,11,'end');}
 }
 const g=(inner,clipped=true)=>clipped?`<g clip-path="url(#clip-${id})">${inner}</g>`:inner;
 const curve=(fn,{color=accent,width=2.2,dash='',from=xmin,to=xmax,samples=420}={})=>{
  const pts=[];let path='';let open=false;
  for(let i=0;i<=samples;i++){
   const a=from+(to-from)*i/samples,b=fn(a);
   if(!Number.isFinite(b)||b<ymin-3*(ymax-ymin)||b>ymax+3*(ymax-ymin)){open=false;continue;}
   const px=x(a),py=y(b);
   if(!open){path+=`M${px.toFixed(1)},${py.toFixed(1)}`;open=true;}else path+=`L${px.toFixed(1)},${py.toFixed(1)}`;
  }
  return g(`<path d="${path}" fill="none" stroke="${color}" stroke-width="${width}" ${dash?`stroke-dasharray="${dash}"`:''}/>`);
 };
 const seg=(a,b,c,d,extra='',color=ink,width=1.6)=>g(line(x(a),y(b),x(c),y(d),`stroke="${color}" stroke-width="${width}" ${extra}`));
 const tangent=(a,b,m,color=warm,len=1.6)=>seg(a-len,b-m*len,a+len,b+m*len,'',color,2.2);
 const area=(fn,a,b,fill=blue,opacity=.55,baseline=0)=>{
  const pts=[[a,baseline]];
  for(let i=0;i<=160;i++){const z=a+(b-a)*i/160;pts.push([z,fn(z)]);}
  pts.push([b,baseline]);
  return g(`<polygon points="${pts.map(([u,v])=>`${x(u).toFixed(1)},${y(v).toFixed(1)}`).join(' ')}" fill="${fill}" fill-opacity="${opacity}" stroke="none"/>`);
 };
 const bar=(a,b,h,{fill=blue,opacity=.65,width=.7}={})=>g(`<rect x="${x(a-width/2).toFixed(1)}" y="${y(Math.max(b,h)).toFixed(1)}" width="${(x(a+width/2)-x(a-width/2)).toFixed(1)}" height="${Math.abs(y(h)-y(Math.max(b,h))).toFixed(1)}" fill="${fill}" fill-opacity="${opacity}" stroke="${accent}" stroke-width="1"/>`);
 return {x,y,s,curve,seg,tangent,area,bar,dot:(a,b,color=accent)=>dot(x(a),y(b),color),label:(a,b,z,size=15,anchor='middle',color=ink)=>t(x(a),y(b),z,size,anchor,color),
  vline:(a,extra='')=>g(line(x(a),top,x(a),top+h,extra)),hline:(b,extra='')=>g(line(left,y(b),left+w,y(b),extra)),g};
}
function panelLabel(x,y,z,size=14,fill=ink){return t(x,y,z,size,'middle',fill);}

export function figure(id){
 let s='',h=250;
 switch(id){
 case 'secant-average-rate': {
  const p=plot({xmin:0,xmax:4.2,ymin:-.5,ymax:16});
  s=p.s+p.curve(x=>x*x)+p.seg(1,1,3,9,'',warm,2.2)+p.dot(1,1)+p.dot(3,9)+
    p.label(2,3.2,'slope = (9−1)/(3−1) = 4',13)+p.label(1,16.5,'f(x) = x²',14)+
    p.seg(1,0,1,1,'stroke-dasharray="4 3"',accent,1.2)+p.seg(3,0,3,9,'stroke-dasharray="4 3"',accent,1.2);break;
 }
 case 'limit-hole': {
  const p=plot({xmin:-.6,xmax:3.6,ymin:-.4,ymax:5});
  s=p.s+p.curve(x=>(x*x-1)/(x-1),{from:-.6,to:2.98})+p.curve(x=>(x*x-1)/(x-1),{from:3.02,to:3.6})+
    `<circle cx="${p.x(1)}" cy="${p.y(2)}" r="5" fill="white" stroke="${accent}" stroke-width="2.4"/>`+
    p.hline(2,'stroke-dasharray="5 4" stroke="#487e94"')+p.label(2.4,2.35,'limit 2',13)+
    p.label(2.3,4.4,'(x² − 1)/(x − 1)',14)+p.label(1,-.2,'hole at x = 1',12);break;
 }
 case 'one-sided-limit': {
  const p=plot({xmin:-1,xmax:4,ymin:-.5,ymax:4});
  s=p.s+p.curve(x=>1,{from:-1,to:2,color:accent})+p.curve(x=>3,{from:2,to:4,color:warm})+
    `<circle cx="${p.x(2)}" cy="${p.y(1)}" r="4.5" fill="${accent}"/><circle cx="${p.x(2)}" cy="${p.y(3)}" r="4.5" fill="white" stroke="${warm}" stroke-width="2"/>`+
    p.vline(2,'stroke-dasharray="4 3" stroke="#a85d50"')+p.label(2.5,2.2,'left limit 1',12)+p.label(2.7,3.45,'right limit 3',12)+
    p.label(.5,1.4,'f(x) = 1',13)+p.label(3.1,2.55,'f(x) = 3',13);break;
 }
 case 'continuity-types': {
  h=235;s='';
  const panels=['removable gap','jump','infinite'];
  for(let i=0;i<3;i++){
   const p=plot({left:20+i*210,top:22,w:175,h:150,xmin:-.6,xmax:3.4,ymin:-1,ymax:4,grid:false,axes:false,clip:false});
   const ox=i*210;
   if(i===0)s+=p.s.replaceAll(`id="clip-p`, `id="clip-q`).replaceAll('url(#clip-p','url(#clip-q')+p.curve(x=>x+1,{from:-.6,to:1.96})+p.curve(x=>x+1,{from:2.04,to:3.4})+`<circle cx="${p.x(2)}" cy="${p.y(3)}" r="5" fill="white" stroke="${accent}" stroke-width="2.2"/>`;
   if(i===1)s+=p.s+p.curve(x=>1,{from:-.6,to:2,color:accent})+p.curve(x=>2.4,{from:2,to:3.4,color:warm})+`<circle cx="${p.x(2)}" cy="${p.y(1)}" r="4" fill="${accent}"/><circle cx="${p.x(2)}" cy="${p.y(2.4)}" r="4" fill="white" stroke="${warm}" stroke-width="2"/>`;
   if(i===2)s+=p.s+p.curve(x=>1/(x-2),{from:-.6,to:1.86,color:accent})+p.curve(x=>1/(x-2),{from:2.14,to:3.4,color:accent})+p.vline(2,'stroke-dasharray="4 3" stroke="#a85d50"');
   s+=panelLabel(105+ox,205,panels[i],14);
  }
  h=225;break;
 }
 case 'ivt-bisection': {
  const p=plot({xmin:-.3,xmax:2.7,ymin:-2.5,ymax:5});
  s=p.s+p.curve(x=>x*x*x-3*x+1)+p.hline(0,'stroke="#a85d50" stroke-width="1.2"')+
    p.dot(0.347,0)+p.dot(1.532,0)+p.label(.55,-1.2,'root',11)+p.label(1.72,-1.2,'root',11)+
    p.label(1.55,4.1,'sign change ⇒ a zero',13)+p.label(0,-2.05,'0.35',11,'middle')+p.label(1.53,-2.05,'1.53',11);break;
 }
 case 'secant-to-tangent': {
  const p=plot({xmin:-.2,xmax:3.3,ymin:-1,ymax:10});
  s=p.s+p.curve(x=>x*x,{color:ink});
  [[2,4,warm,'h = 2'],[1.5,2.25,'#7e9c6f','h = 1'],[1.2,1.44,'#8b7aa8','h = 1/5']].forEach(([a,b,c,label])=>{
    s+=p.seg(1,1,a,b,'',c,1.8)+p.dot(a,b,c,3.5);
  });
  s+=p.tangent(1,1,2,warm,1.9)+p.dot(1,1)+p.label(2.75,8.7,'secants',13)+p.label(1.55,5.6,'tangent slope 2',12,warm);break;
 }
 case 'derivative-zoom': {
  const p=plot({xmin:-.5,xmax:4.5,ymin:-.5,ymax:9});
  s=p.s+p.curve(x=>x*x/2)+p.tangent(2,2,2,ink,2.1)+p.dot(2,2)+
    p.area(x=>x*x/2,2,3.4,pale,.9)+p.label(2.2,4.7,'local linear behaviour',13)+
    p.label(3,2.1,'slope f′(2) = 2',13)+p.seg(2,0,2,2,'stroke-dasharray="4 3"',accent,1.2);break;
 }
 case 'nondifferentiable': {
  h=230;s='';
  const p=plot({left:20,top:22,w:275,h:155,xmin:-2,xmax:2,ymin:-.4,ymax:2.2,grid:false});
  s+=p.s+p.curve(x=>Math.abs(x),{color:ink})+p.dot(0,0)+p.label(0,1.2,'corner: |x|',13);
  const q=plot({left:340,top:22,w:275,h:155,xmin:-2,xmax:2,ymin:-1.6,ymax:1.6,grid:false});
  s+=q.s+q.curve(x=>Math.cbrt(x),{color:ink})+q.dot(0,0)+q.label(0,1.15,'vertical tangent: ∛x',12);
  s+=panelLabel(155,208,'left slope −1, right slope 1',12)+panelLabel(475,208,'slopes grow without bound',12);break;
 }
 case 'square-increment': {
  h=220;
  s=rect(120,55,170,170,blue)+rect(290,55,55,170,warm)+rect(120,225,170,45,warm)+rect(290,225,55,45,pale)+
    t(205,45,'x',16)+t(325,45,'Δx',14)+t(80,150,'x',16)+t(80,250,'Δx',14)+
    t(390,150,'ΔA ≈ 2x Δx + (Δx)²',17)+t(390,185,'leading term 2x Δx',13,'middle',accent);break;
 }
 case 'chain-composition': {
  h=220;
  s=rect(35,70,150,80,pale)+rect(250,70,150,80,pale)+rect(465,70,140,80,pale)+
    t(110,105,'inner g',17)+t(325,105,'outer f',17)+t(535,105,'f(g(x))',17)+
    t(110,132,'x ↦ u = g(x)',12)+t(325,132,'u ↦ f(u)',12)+t(535,132,'output',12)+
    arrow(190,110,244,110)+arrow(405,110,459,110)+
    t(217,95,'u',13)+t(432,95,'f(u)',13)+t(320,190,'multiply the local rates: (f∘g)′ = f′(g(x))·g′(x)',14);break;
 }
 case 'exp-log-inverse': {
  const p=plot({xmin:-1.5,xmax:5.5,ymin:-1.5,ymax:5.5,equal:true,w:330,left:60});
  s=p.s+p.curve(Math.exp,{color:accent})+p.curve(Math.log,{color:warm})+p.seg(-1.5,-1.5,5.5,5.5,'stroke-dasharray="5 4"',ink,1.2)+
    p.dot(0,1)+p.dot(1,0)+p.label(4.2,4.7,'y = x',12)+p.label(2.1,5.2,'eˣ',14,accent)+p.label(4.4,1.35,'ln x',14,warm);break;
 }
 case 'exponential-models': {
  const p=plot({xmin:-.5,xmax:4,ymin:-.4,ymax:12});
  s=p.s+p.curve(x=>Math.exp(x),{color:accent})+p.curve(x=>Math.pow(2,x),{color:warm,dash:'6 4'})+
    p.label(2.4,9.3,'eˣ',14,accent)+p.label(3.15,7.3,'2ˣ',14,warm)+
    p.label(2.4,5.1,'same shape; base sets the rate',12);break;
 }
 case 'unit-circle': {
  h=250;
  const cx=190,cy=120,r=88;
  s=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${ink}" stroke-width="1.6"/>`+
    arrow(cx-r-25,cy,cx+r+25,cy,ink)+arrow(cx,cy+r+25,cx,cy-r-25,ink)+
    `<line x1="${cx}" y1="${cy}" x2="${cx+r*Math.cos(-Math.PI/3)}" y2="${cy-r*Math.sin(-Math.PI/3)}" stroke="${accent}" stroke-width="2.2"/>`+
    `<line x1="${cx+r*Math.cos(-Math.PI/3)}" y1="${cy}" x2="${cx+r*Math.cos(-Math.PI/3)}" y2="${cy-r*Math.sin(-Math.PI/3)}" stroke="${warm}" stroke-width="2" stroke-dasharray="4 3"/>`+
    `<path d="M${cx+30},${cy} A30,30 0 0 0 ${cx+30*Math.cos(-Math.PI/3)},${cy-30*Math.sin(-Math.PI/3)}" fill="none" stroke="${ink}" stroke-width="1.3"/>`+
    t(cx+42,cy-9,'θ',13)+t(cx-20,cy-14,'1',12)+t(cx+r*Math.cos(-Math.PI/3)+13,cy-r*Math.sin(-Math.PI/3)/2,'sin θ',12,warm)+
    t(cx+r*Math.cos(-Math.PI/3)/2,cy+18,'cos θ',12,accent)+
    t(455,70,'radian measure:',14)+t(455,96,'arc length on unit circle',13)+t(455,122,'θ radians',13)+
    t(455,168,'d(sin θ)/dθ = cos θ',15)+t(455,196,'only in radians',12,'middle',warm);break;
 }
 case 'sine-cosine-slopes': {
  const p=plot({xmin:-.4,xmax:7,ymin:-1.6,ymax:1.8,w:520,h:150,left:55});
  s=p.s+p.curve(Math.sin,{color:accent})+p.curve(Math.cos,{color:warm,dash:'5 4'})+
    p.label(1.6,1.55,'sin x',13,accent)+p.label(4.9,1.55,'cos x = (sin x)′',13,warm)+
    p.label(3.5,-1.35,'π',11)+p.label(6.28,-1.35,'2π',11);break;
 }
 case 'implicit-circle': {
  const p=plot({xmin:-2.5,xmax:2.5,ymin:-2.5,ymax:2.5,equal:true,w:310,left:50});
  s=p.s+p.curve(x=>Math.sqrt(4-x*x),{from:-2,to:2,color:accent})+p.curve(x=>-Math.sqrt(4-x*x),{from:-2,to:2,color:accent})+
    p.dot(1,Math.sqrt(3))+p.tangent(1,Math.sqrt(3),-1/Math.sqrt(3),warm,1.5)+
    p.label(1.8,2.2,'x² + y² = 4',13)+p.label(2.4,.15,'slope −x/y',12,warm);break;
 }
 case 'inverse-slope': {
  const p=plot({xmin:-.5,xmax:4,ymin:-.5,ymax:4,equal:true,w:310,left:60});
  s=p.s+p.curve(x=>x*x/2,{from:0,to:2.8,color:accent})+p.curve(x=>Math.sqrt(2*x),{from:0,to:3.8,color:warm})+
    p.seg(-.5,-.5,4,4,'stroke-dasharray="5 4"',ink,1.1)+p.dot(2,2)+
    p.label(2.4,1.1,'f',14,accent)+p.label(1.1,2.7,'f⁻¹',14,warm)+
    p.label(3.1,3.55,'slopes m and 1/m',12);break;
 }
 case 'extrema-signs': {
  const p=plot({xmin:-2.2,xmax:3.2,ymin:-2,ymax:4});
  s=p.s+p.curve(x=>x*x*x/3-x*x/2-2*x+1)+
    p.dot(-1,1.833)+p.dot(2,-1.667)+
    p.vline(-1,'stroke-dasharray="4 3" stroke="#5d8a6b"')+p.vline(2,'stroke-dasharray="4 3" stroke="#a85d50"')+
    p.label(-1.45,1.2,'f′ = 0',11,'middle',green)+p.label(2.4,-2.3,'f′ = 0',11,'middle',red)+
    p.label(-1.6,3.4,'increasing',12)+p.label(.4,3.4,'decreasing',12)+p.label(2.4,3.4,'increasing',12);break;
 }
 case 'mvt-secant': {
  const p=plot({xmin:-.3,xmax:3.4,ymin:-.5,ymax:6});
  s=p.s+p.curve(x=>3*Math.sin(x*1.1)+.6*x)+
    p.seg(.2,3*Math.sin(.22)+.12,3,3*Math.sin(3.3)+1.8,'',warm,2)+
    p.tangent(1.55,3*Math.sin(1.705)+.93,3*1.1*Math.cos(1.705)+.6,green,1.35)+
    p.dot(.2,3*Math.sin(.22)+.12)+p.dot(3,3*Math.sin(3.3)+1.8)+
    p.label(1.6,5.2,'same average slope somewhere',12)+
    p.label(.3,-.2,'a',11)+p.label(3,-.2,'b',11);break;
 }
 case 'concavity': {
  h=220;s='';
  const p=plot({left:20,top:22,w:280,h:150,xmin:-2.2,xmax:2.2,ymin:-.5,ymax:4.3,grid:false});
  s+=p.s+p.curve(x=>x*x,{from:-2,to:2})+p.label(0,3.9,'concave up: f″ > 0',12);
  const q=plot({left:340,top:22,w:280,h:150,xmin:-2.2,xmax:2.2,ymin:-.5,ymax:4.3,grid:false});
  s+=q.s+q.curve(x=>4-x*x,{from:-1.95,to:1.95,color:warm})+q.label(0,3.9,'concave down: f″ < 0',12);break;
 }
 case 'optimization-box': {
  const p=plot({xmin:0,xmax:6,ymin:-.5,ymax:20});
  s=p.s+p.curve(x=>x*Math.pow(6-2*x,2)/2,{from:0,to:2.98})+p.dot(1,8)+
    p.vline(1,'stroke-dasharray="4 3" stroke="#5d8a6b"')+p.label(2.2,15.5,'V(x) = x(6−2x)²',13)+
    p.label(1,6.4,'maximum at x = 1',12,'middle',green)+p.label(.4,-.2,'0',11)+p.label(3,-.2,'3',11);break;
 }
 case 'related-rates-ladder': {
  h=245;
  s=line(90,210,290,210,'stroke="#234654" stroke-width="2"')+line(290,210,290,60,'stroke="#234654" stroke-width="2.5"')+
    line(90,210,290,60,'stroke="#487e94" stroke-width="2.5"')+
    t(190,228,'wall',13)+t(180,128,'10 m ladder',13,accent)+t(310,150,'y',14)+t(190,202,'x',14)+
    t(430,80,'x² + y² = 100',16)+t(430,112,'2x dx/dt + 2y dy/dt = 0',15)+
    t(430,144,'dy/dt = −(x/y) dx/dt',15)+
    t(430,190,'fixed length, changing coordinates',12,'middle',accent)+
    t(430,215,'the rates are linked, not independent',12);break;
 }
 case 'riemann-rectangles': {
  const p=plot({xmin:-.2,xmax:4.2,ymin:-.5,ymax:8});
  s=p.s+p.curve(x=>x*x/2,{color:ink});
  for(let i=0;i<8;i++){const a=i*.5,b=a+.5;s+=p.bar(a+.25,0,((a+.25)**2)/2,{fill:blue,opacity:.48,width:.5});}
  s+=p.label(2.4,7.2,'left/right/midpoint sums',13)+p.label(2.2,6.4,'refine the partition',12);break;
 }
 case 'accumulation-area': {
  const p=plot({xmin:-.2,xmax:4.2,ymin:-.5,ymax:6});
  s=p.s+p.curve(x=>1.2+.7*x-.08*x*x,{color:ink})+p.area(x=>1.2+.7*x-.08*x*x,.4,3.2,blue,.55)+
    p.vline(.4,'stroke-dasharray="4 3"')+p.vline(3.2,'stroke-dasharray="4 3"')+
    p.label(1.8,1.4,'A(x) = ∫ f',13)+p.label(.4,-.2,'a',11)+p.label(3.2,-.2,'x',11)+
    p.label(3.0,4.7,'A′(x) = f(x)',14,warm);break;
 }
 case 'ftc-net-change': {
  const p=plot({xmin:-.2,xmax:4.3,ymin:-2,ymax:3.4});
  s=p.s+p.curve(x=>Math.sin(2*x)+.2,{color:ink});
  s+=p.area(x=>Math.sin(2*x)+.2,.2,1.55,green,.45);s+=p.area(x=>Math.sin(2*x)+.2,1.6,3.1,red,.4);
  s+=p.hline(0,'stroke="#65737c" stroke-width="1"');
  s+=p.label(.8,.9,'+',16,green)+p.label(2.35,-.8,'−',16,red)+
    p.label(2.2,2.9,'signed area = F(b) − F(a)',13);break;
 }
 case 'substitution-chain': {
  const p=plot({xmin:-.2,xmax:3.2,ymin:-.5,ymax:9});
  s=p.s+p.curve(x=>2*x*Math.exp(x*x),{color:accent})+
    p.area(x=>2*x*Math.exp(x*x),.3,1.4,blue,.45)+
    p.label(1.7,6.4,'∫ 2x e^(x²) dx',14)+p.label(1.7,5.4,'let u = x², du = 2x dx',12);break;
 }
 case 'parts-area': {
  h=240;
  s=rect(55,45,290,150,pale)+rect(360,45,120,150,blue)+rect(495,45,90,150,warm)+
    t(200,125,'u dv',17)+t(420,105,'v du',15)+t(540,105,'uv',16)+
    t(200,175,'the product rule integrated',12)+
    t(320,225,'∫ u dv = uv − ∫ v du',17);break;
 }
 case 'trapezoid-simpson': {
  h=230;s='';
  const p=plot({left:20,top:22,w:280,h:155,xmin:0,xmax:3,ymin:0,ymax:5,grid:false});
  s+=p.s+p.curve(x=>x*x/1.8,{from:0,to:3});
  for(let i=0;i<3;i++){const a=i,b=a+1,fa=a*a/1.8,fb=b*b/1.8;s+=p.g(`<polygon points="${p.x(a)},${p.y(0)} ${p.x(a)},${p.y(fa)} ${p.x(b)},${p.y(fb)} ${p.x(b)},${p.y(0)}" fill="${blue}" fill-opacity=".45" stroke="${accent}"/>`);}
  s+=t(160,208,'trapezoids',13);
  const q=plot({left:340,top:22,w:280,h:155,xmin:0,xmax:3,ymin:0,ymax:5,grid:false});
  s+=q.s+q.curve(x=>x*x/1.8,{from:0,to:3,color:ink})+q.curve(x=>.62*x*x-.09*x+.12,{from:0,to:3,color:warm,dash:'5 4'});
  s+=t(480,208,'parabolic panels',13);break;
 }
 case 'improper-tail': {
  const p=plot({xmin:0,xmax:5,ymin:-.3,ymax:2.4});
  s=p.s+p.curve(x=>1/(x*x),{from:.55,to:5,color:accent})+p.area(x=>1/(x*x),1,5,blue,.35)+
    p.hline(0,'stroke="#65737c"')+p.label(3.2,1.1,'∫₁^∞ x⁻² dx = 1',14)+
    p.label(3.4,.62,'finite area, infinite interval',12)+p.label(.9,-.2,'1',11);break;
 }
 case 'series-partial-sums': {
  const p=plot({xmin:-.2,xmax:8.2,ymin:-.2,ymax:2.3});
  s=p.s+p.curve(x=>1-Math.pow(.5,x),{from:0,to:8,color:accent});
  for(let i=0;i<=7;i++){s+=p.dot(i,1-Math.pow(.5,i),warm,3.2);}
  s+=p.hline(1,'stroke="#5d8a6b" stroke-dasharray="5 4"')+p.label(6.1,1.25,'limit 1',12,green)+
    p.label(5.2,.7,'partial sums of 1/2 + 1/4 + …',12);break;
 }
 case 'taylor-approximations': {
  const p=plot({xmin:-6.4,xmax:6.4,ymin:-2.2,ymax:2.2,w:520,left:55});
  const mac=(x,n)=>{let term=x,sum=x;for(let k=1;k<=n;k++){term*=-x*x/((2*k)*(2*k+1));sum+=term;}return sum;};
  s=p.s+p.curve(Math.sin,{color:ink,width:2.5});
  s+=p.curve(x=>mac(x,1),{color:warm,dash:'5 4'});
  s+=p.curve(x=>mac(x,2),{color:green,dash:'4 4'});
  s+=p.curve(x=>mac(x,3),{color:red,dash:'2 5'});
  s+=p.label(4.4,1.8,'sin x',13,ink)+p.label(3.1,2.6,'T₁',12,warm)+p.label(1.4,2.6,'T₃',12,green)+p.label(-4.7,2.6,'T₅',12,red);
  p.s='';break;
 }
 case 'taylor-remainder': {
  const p=plot({xmin:-.3,xmax:2.2,ymin:-.3,ymax:2.6});
  s=p.s+p.curve(x=>Math.exp(x),{color:ink});
  s+=p.curve(x=>1+x+x*x/2,{color:warm,dash:'5 4'});
  s+=p.curve(x=>1+x+x*x/2+x*x*x/6,{color:green,dash:'4 4'});
  s+=p.label(1.75,2.2,'eˣ',13)+p.label(1.45,1.1,'T₂',12,warm)+p.label(.7,2.25,'T₃',12,green)+
    p.label(1.05,.35,'|remainder| controlled on an interval',11);break;
 }
 default: {
  s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/><text x="320" y="130" text-anchor="middle" font-size="16">Missing figure ${esc(id)}</text>`;h=240;
 }
 }
 return wrap(id,h,s);
}

export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="A curve with a tangent line and accumulated area">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <path d="M60 245 C150 235 175 105 280 95 S420 225 575 55" fill="none" stroke="#234654" stroke-width="3"/>
 <path d="M60 245 C150 235 175 105 280 95 S420 225 575 55 L575 245 Z" fill="#cbdfe8" fill-opacity=".35"/>
 <line x1="180" y1="255" x2="360" y2="85" stroke="#d9a441" stroke-width="2.5"/>
 <circle cx="280" cy="155" r="6" fill="#a85d50"/>
 <line x1="60" y1="245" x2="590" y2="245" stroke="#234654" stroke-width="2"/>
 <text x="88" y="285" font-family="Arial,sans-serif" font-size="14" fill="#566570">accumulation</text>
 <text x="505" y="285" font-family="Arial,sans-serif" font-size="14" fill="#566570">change</text>
 <text x="300" y="270" font-family="Arial,sans-serif" font-size="14" fill="#487e94" text-anchor="middle">the derivative and the integral</text>
 </svg>`;
}
