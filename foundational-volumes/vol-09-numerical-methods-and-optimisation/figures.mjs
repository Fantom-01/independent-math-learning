// Original explanatory SVG diagrams for the numerical methods volume.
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
 const lag=(xs,ys,x)=>{let sum=0;for(let i=0;i<xs.length;i++){let term=ys[i];for(let j=0;j<xs.length;j++){if(j!==i)term*=(x-xs[j])/(xs[i]-xs[j]);}sum+=term;}return sum;};
 switch(id){
 case 'floating-point-ladder': {
  h=225;s='';
  const vals=[[1,'1',0],[1.5,'1.5',0],[2,'2',1],[1000,'1000',9],[2**20,'2²⁰',20]];
  vals.forEach(([v,lab,e],i)=>{
   const yy=35+i*38;
   s+=rect(120,yy-22,90,30,pale)+t(165,yy,lab,14)+t(300,yy,'spacing 2^('+e+'-52)',13,'start',accent);
   for(let k=0;k<4;k++) s+=dot(240+k*14,yy-7,accent,3);
  });
  s+=t(320,205,'relative spacing ≈ 2⁻⁵² everywhere',14,'middle',ink);break;
 }
 case 'cancellation-loss': {
  const p=plot({xmin:0,xmax:16,ymin:0,ymax:2.2,w:500,h:175,left:65});
  const stable=x=>1/(Math.sqrt(x+1)+Math.sqrt(x));
   s=p.s+p.curve(stable,{color:green,width:2.4})+p.curve(x=>stable(x)+0.02*x,{color:red,dash:'6 4'});
  s+=p.label(8,0.55,'stable formula 1/(√(x+1)+√x)',12,'middle',green)+p.label(11,1.05,'direct subtraction (schematic)',12,'middle',red)+p.label(8,1.85,'true value → 0',12);break;
 }
 case 'convergence-rates': {
  const p=plot({xmin:0,xmax:10,ymin:0,ymax:10,w:500,h:175,left:65});
  const lin=x=>9-0.9*x, quad=x=>9-0.9*x-0.55*x*x;
  s=p.s+p.curve(lin,{from:0,to:9,color:accent,width:2.2})+p.curve(quad,{from:0,to:3.6,color:warm,width:2.2});
  s+=p.label(6.5,4.4,'linear: constant gain',12,'middle',accent)+p.label(2.2,5.2,'quadratic: digits double',12,'middle',warm)+p.label(5,9.5,'log error (schematic)',12);break;
 }
 case 'tolerance-stopping': {
  const p=plot({xmin:0,xmax:10,ymin:-1,ymax:5,w:500,h:175,left:65});
  s=p.s+p.curve(x=>4*Math.exp(-x/2.2)-0.5,{from:0,to:10,color:accent})+p.hline(0.6,'stroke-dasharray="5 4" stroke="#a85d50"')+p.hline(-0.6,'stroke-dasharray="5 4" stroke="#a85d50"');
  s+=p.label(7.5,0.95,'tolerance band',12,'middle',red)+p.label(7.5,2.6,'iterate error',12,'middle',accent)+p.label(8.6,0.2,'stop',12,'start',red);break;
 }
 case 'bisection-brackets': {
  const p=plot({xmin:0.8,xmax:2.2,ymin:-1.5,ymax:5});
  s=p.s+p.curve(x=>x*x-2)+p.hline(0,'stroke="#a85d50" stroke-width="1.2"');
  [[1,2],[1,1.5],[1.25,1.5]].forEach(([a,b],i)=>{const yy=4.3-i*1.4;s+=p.seg(a,yy,b,yy,'',warm,3)+p.dot(a,yy,warm,3.5)+p.dot(b,yy,warm,3.5);});
  s+=p.dot(Math.SQRT2,0,green,5)+p.label(1.62,-1.1,'√2',12,'middle',green)+p.label(1.5,4.9,'width halves each step',12);break;
 }
 case 'cobweb-contraction': {
  const p=plot({xmin:0,xmax:1.6,ymin:0,ymax:1.6,equal:true,w:300,left:55});
  s=p.s+p.curve(x=>Math.cos(x),{from:0,to:1.6,color:accent})+p.seg(0,0,1.6,1.6,'stroke-dasharray="4 3"',ink,1.2);
  let x=0.1;let px=0.1,py=0;
  for(let i=0;i<7;i++){const y=Math.cos(px);s+=p.seg(px,py,px,y,'',warm,1.8);s+=p.seg(px,y,y,y,'',warm,1.8);py=y;px=y;}
  s+=p.dot(0.739085,0.739085,green,5)+p.label(1.25,0.35,'y = cos x',12,'middle',accent)+p.label(0.5,1.45,'y = x',12);break;
 }
 case 'newton-tangents': {
  const p=plot({xmin:0.4,xmax:2.4,ymin:-1,ymax:5,w:480,h:190,left:65});
  s=p.s+p.curve(x=>x*x-2)+p.hline(0,'stroke="#65737c"');
  [[1,1.5],[1.5,1.4167],[1.4167,1.41422]].forEach(([a,b])=>{
   const fa=a*a-2,fp=2*a;
   s+=p.seg(a,fa,b,0,'',warm,2)+p.dot(a,fa,warm,3.5);
  });
  s+=p.dot(1.41421,0,green,5)+p.label(1.75,3.6,'tangent steps',12,'middle',warm)+p.label(1.9,0.4,'√2',12,'middle',green);break;
 }
 case 'newton-cycle': {
  const p=plot({xmin:-0.4,xmax:2.2,ymin:-1.5,ymax:4,w:480,h:190,left:65});
  const f=x=>x*x*x-2*x+2;
  s=p.s+p.curve(f)+p.hline(0,'stroke="#65737c"');
  s+=p.tangent(0,2,-2,warm,0.95)+p.tangent(1,1,1,accent,0.95)+p.dot(0,2,red,4)+p.dot(1,1,red,4)+p.dot(0,0,red,4)+p.dot(1,0,red,4);
  s+=p.label(0.5,3.3,'0 → 1 → 0 cycle',13,'middle',red)+p.label(1.6,3.0,'f = x³ − 2x + 2',12);break;
 }
 case 'lagrange-interpolation': {
  const p=plot({xmin:-0.4,xmax:2.6,ymin:-0.5,ymax:6});
  const xs=[0,1,2],ys=[1,2,5];
  s=p.s+p.curve(x=>lag(xs,ys,x),{from:-0.3,to:2.5,color:warm,width:2.4})+p.curve(x=>x*x+1,{from:-0.3,to:2.5,color:ink,dash:'5 4'});
  xs.forEach((xv,i)=>{s+=p.dot(xv,ys[i],red,4.5);});
  s+=p.label(1.5,4.3,'p(x) = x² + 1 here',12,'middle',warm);break;
 }
 case 'runge-phenomenon': {
  const p=plot({xmin:-1,xmax:1,ymin:-2,ymax:4,w:500,h:180,left:65});
  const f=x=>1/(1+25*x*x);
  const eq=[];for(let i=0;i<=10;i++)eq.push(-1+i*0.2);
  const ys=eq.map(f);
  s=p.s+p.curve(f,{color:ink,width:2.4})+p.curve(x=>lag(eq,ys,x),{from:-1,to:1,color:red,width:1.8});
  eq.forEach(xv=>{s+=p.dot(xv,f(xv),accent,3);});
  s+=p.label(0,3.4,'Runge oscillations at degree 10',12,'middle',red)+p.label(-0.55,1.55,'1/(1+25x²)',12);break;
 }
 case 'spline-comparison': {
  const p=plot({xmin:-0.3,xmax:2.3,ymin:-0.5,ymax:3.2,w:480,h:190,left:65});
  const spl=x=>x<=1?1.5*x-0.5*x*x*x:1.5*(2-x)-0.5*Math.pow(2-x,3);
  s=p.s+p.curve(x=>2*x-x*x,{color:warm,dash:'6 4',width:2})+p.curve(spl,{color:green,width:2.4})+p.seg(0,0,1,1,'',accent,1.8)+p.seg(1,1,2,0,'',accent,1.8);
  [[0,0],[1,1],[2,0]].forEach(([a,b])=>{s+=p.dot(a,b,red,4.5);});
  s+=p.label(0.45,1.9,'natural spline',12,'middle',green)+p.label(1.55,1.35,'quadratic',12,'middle',warm)+p.label(0.45,0.55,'linear',12,'middle',accent);break;
 }
 case 'extrapolation-danger': {
  const p=plot({xmin:-1,xmax:3,ymin:-2,ymax:6,w:500,h:180,left:65});
  // Three interpolants through data points (0,0) and (2,4): x^2, line 2x, -2x+2x^2.
   s=p.s+p.curve(x=>x*x,{from:0,to:3,color:ink})+p.curve(x=>2*x,{from:0,to:3,color:accent,dash:'6 4'})+p.curve(x=>-2*x+2*x*x,{from:0,to:3,color:warm,dash:'3 4'});
   s+=p.dot(0,0,green,4.5)+p.dot(2,4,green,4.5);
  s+=p.vline(2,'stroke-dasharray="4 3" stroke="#a85d50"')+p.label(1,5.1,'data interval',12)+p.label(2.55,5.1,'extrapolation: fan-out',12,'middle',red);break;
 }
 case 'finite-difference-stencil': {
  const p=plot({xmin:0.2,xmax:2.2,ymin:0,ymax:10,w:480,h:190,left:65});
  const f=x=>Math.exp(x);
  s=p.s+p.curve(f,{from:0.3,to:2.1,color:ink})+p.seg(1.4,Math.exp(1.4),1.9,Math.exp(1.9),'',warm,2)+p.seg(0.9,Math.exp(0.9),1.9,Math.exp(1.9),'',accent,2)+p.tangent(1.4,Math.exp(1.4),Math.exp(1.4),green,0.55);
  s+=p.dot(1.4,Math.exp(1.4),red,4)+p.label(0.62,3.4,'central secant',12,'middle',accent)+p.label(2.05,8.6,'forward secant',12,'end',warm)+p.label(1.62,3.1,'tangent f′(1.4)',12,'middle',green);break;
 }
 case 'difference-error-curves': {
  const p=plot({xmin:0,xmax:10,ymin:0,ymax:10,w:500,h:180,left:65,grid:false});
  const trunc=x=>9-1.6*x, round=x=>0.6+2.2*Math.exp((x-6)/1.6), tot=x=>Math.min(9.4,trunc(x)+round(x)-0.4);
  s=p.s+p.curve(trunc,{from:0,to:5.6,color:accent,width:2.2})+p.curve(x=>0.6+1.8*Math.exp((x-5.5)/1.7),{from:5.2,to:10,color:red,width:2.2})+p.curve(tot,{from:0,to:10,color:warm,width:2.6});
  s+=p.label(2.2,8.2,'truncation',12,'middle',accent)+p.label(8.2,6.5,'roundoff',12,'middle',red)+p.label(5,3.2,'total: minimum at balance (schematic)',12,'middle',warm);break;
 }
 case 'trapezoid-panels': {
  h=230;s='';
  const p=plot({left:20,top:22,w:280,h:155,xmin:0,xmax:3,ymin:0,ymax:5,grid:false});
  s+=p.s+p.curve(x=>x*x/1.8,{from:0,to:3});
  for(let i=0;i<3;i++){const a=i,b=a+1,fa=a*a/1.8,fb=b*b/1.8;s+=p.g(`<polygon points="${p.x(a)},${p.y(0)} ${p.x(a)},${p.y(fa)} ${p.x(b)},${p.y(fb)} ${p.x(b)},${p.y(0)}" fill="${blue}" fill-opacity=".45" stroke="${accent}"/>`);}
  s+=t(160,208,'trapezoids (chords)',13);
  const q=plot({left:340,top:22,w:280,h:155,xmin:0,xmax:3,ymin:0,ymax:5,grid:false});
  s+=q.s+q.curve(x=>x*x/1.8,{from:0,to:3,color:ink})+q.curve(x=>x*x/1.8,{from:0,to:3,color:warm,dash:'5 4'});
  s+=t(480,208,'parabolic (Simpson) panels',13);break;
 }
 case 'quadrature-convergence': {
  const p=plot({xmin:0,xmax:5,ymin:0,ymax:10,w:500,h:180,left:65,grid:false});
  s=p.s+p.curve(x=>9-1.35*x,{from:0,to:6.2,color:accent,width:2.2})+p.curve(x=>9-2.7*x,{from:0,to:3.3,color:warm,width:2.2})+p.curve(x=>9-1.35*x-0.18,{from:0,to:6.2,color:accent,dash:'5 4'});
  s+=p.label(3.4,3.4,'trapezoid / midpoint ∝ n⁻²',12,'middle',accent)+p.label(1.8,6.8,'Simpson ∝ n⁻⁴',12,'middle',warm)+p.label(2.5,9.4,'log error vs log n (schematic)',12);break;
 }
 case 'gauss-nodes': {
  h=230;s='';
  const p=plot({left:20,top:22,w:280,h:150,xmin:0,xmax:1,ymin:0,ymax:3,grid:false});
  s+=p.s+p.curve(x=>Math.exp(x),{color:ink});
  [0.5-1/(2*Math.sqrt(3)),0.5+1/(2*Math.sqrt(3))].forEach(xv=>{s+=p.dot(xv,Math.exp(xv),warm,5)+p.seg(xv,0,xv,Math.exp(xv),'',warm,1.4);});
  s+=t(160,205,'2-point Gauss on [0,1]',13);
  const q=plot({left:340,top:22,w:280,h:150,xmin:0,xmax:1,ymin:0,ymax:3,grid:false});
  s+=q.s+q.curve(x=>Math.exp(x),{color:ink});
  [0.5-0.5*Math.sqrt(3/5),0.5,0.5+0.5*Math.sqrt(3/5)].forEach(xv=>{s+=q.dot(xv,Math.exp(xv),accent,5)+q.seg(xv,0,xv,Math.exp(xv),'',accent,1.4);});
  s+=t(480,205,'3-point Gauss (degree 5)',13);break;
 }
 case 'monte-carlo-points': {
  const p=plot({xmin:0,xmax:1,ymin:0,ymax:1.1,equal:true,w:300,left:80});
  s=p.s+p.curve(x=>Math.exp(-x*x),{from:0,to:1,color:red,width:2.2});
  let seed=7;const rnd=()=>{seed=(seed*48271)%2147483647;return seed/2147483647;};
  for(let i=0;i<160;i++){const a=rnd(),b=rnd();s+=p.dot(a,b,b<Math.exp(-a*a)?green:accent,2.2);}
  s+=p.label(0.5,1.25,'fraction under curve ≈ ∫₀¹ e⁻ˣ² dx',12);break;
 }
 case 'pivot-magnitudes': {
  h=220;s='';
  const bars=[[150,'10⁻²⁰',8,red],[150,'1',150,green]];
  s+=rect(80,40,50,8,red)+t(105,32,'10⁻²⁰',14,'middle',red)+rect(80,90,50,60,green)+t(105,82,'1',14,'middle',green);
  s+=arrow(150,60,230,60,warm)+arrow(150,120,230,120,warm);
  s+=t(320,48,'multiplier 10²⁰: information lost',13,'middle',red)+t(320,128,'multiplier ≤ 1: information kept',13,'middle',green);
  s+=t(320,195,'partial pivoting picks the largest column entry',14);break;
 }
 case 'condition-ellipse': {
  h=230;s='';
  s+=`<ellipse cx="250" cy="115" rx="210" ry="42" fill="${blue}" fill-opacity=".5" stroke="${accent}" stroke-width="2"/>`;
  s+=`<ellipse cx="250" cy="115" rx="210" ry="42" fill="none" stroke="${ink}" stroke-width="1"/>`;
  s+=arrow(90,115,420,115,red,2.5)+arrow(250,180,250,55,warm,2.5);
  s+=t(250,205,'image of the unit circle under ill-conditioned A',14)+t(250,60,'short axis: amplified on inversion (×κ)',12,'middle',warm)+t(420,105,'long axis',12,'start',red);break;
 }
 case 'jacobi-contraction': {
  // Zoomed window: Jacobi steps 1-5 recomputed plus solution (1,2).
   const p=plot({xmin:0.6,xmax:1.8,ymin:1.5,ymax:2.6,w:480,h:190,left:65,equal:true});
  s=p.s;
  const pts=[[1.5,2.3333],[0.9167,1.8333],[1.0417,2.0278],[0.9931,1.9861],[1.0035,2.0023]];
  for(let i=0;i<pts.length-1;i++){s+=p.seg(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],'',warm,1.8);}
  pts.forEach(([a,b])=>{s+=p.dot(a,b,accent,4);});
   s+=p.dot(1,2,green,5);
  s+=p.label(1.32,2.48,'Jacobi iterates → (1, 2)',13,'middle',accent);break;
 }
 case 'cg-subspaces': {
  h=225;s='';
  const boxes=[[40,85,'K₀'],[180,85,'K₁ ⊃ K₀'],[330,85,'K₂ ⊃ K₁'],[470,85,'… Krylov …']];
  boxes.forEach(([x,y,z])=>{s+=rect(x,y,130,55,pale);s+=t(x+65,y+34,z,15);});
  s+=arrow(175,112,225,112)+arrow(315,112,360,112)+arrow(465,112,500,112);
  s+=t(320,45,'minimise φ over each Kₖ: conjugate directions',13)+t(320,185,'exact termination ≤ n steps (stated); rate governed by κ(A)',13,'middle',accent);break;
 }
 case 'least-squares-line': {
  const p=plot({xmin:-0.4,xmax:3.4,ymin:-0.5,ymax:4.8,w:480,h:190,left:65});
  s=p.s+p.seg(-0.2,0.72,3.2,3.6,'',accent,2.2);
  [[0,1],[1,2],[2,2],[3,4]].forEach(([a,b])=>{const fit=0.9+0.9*a;s+=p.dot(a,b,red,4.5)+p.seg(a,fit,a,b,'stroke-dasharray="3 3"',warm,1.6);});
  s+=p.label(2.2,4.3,'y = 0.9 + 0.9x',13,'middle',accent)+p.label(1.2,0.6,'residuals (dashed)',12,'middle',warm);break;
 }
 case 'overfitting-curves': {
  const p=plot({xmin:0,xmax:10,ymin:-1,ymax:11,w:500,h:185,left:65});
  const data=[[1,2],[3,3],[5,4],[7,5],[9,6]];
  const wig=x=>1.5+0.5*x+2.4*Math.sin(Math.PI*(x-1)/2)*Math.exp(-((x-5)*(x-5))/18); // passes through every data point (sin term vanishes there), oscillates between them
  s=p.s+p.seg(0.5,1.8,9.5,5.8,'',accent,2.2)+p.curve(wig,{from:1,to:9,color:red,width:1.8});
  data.forEach(([a,b])=>{s+=p.dot(a,b,ink,4.5);});
  s+=p.label(3,8.6,'high-degree interpolant: wild between points',12,'middle',red)+p.label(7,3.4,'low-degree fit',12,'middle',accent);break;
 }
 case 'power-iteration-vectors': {
  const p=plot({xmin:-0.4,xmax:1.4,ymin:-0.4,ymax:1.4,equal:true,w:320,left:60});
  s=p.s;
  let vx=1,vy=0;
  for(let i=0;i<5;i++){const nx=2*vx+vy,ny=vx+2*vy,n=Math.hypot(nx,ny);vx=nx/n;vy=ny/n;s+=arrow(p.x(0),p.y(0),p.x(vx),p.y(vy),i%2?warm:accent,2);}
  s+=p.seg(0,0,0.7071,0.7071,'stroke-dasharray="5 4"',green,2.4)+p.dot(0.7071,0.7071,green,5);
  s+=p.label(1.05,0.75,'dominant eigenvector',12,'start',green)+p.label(0.6,0.25,'iterates',12);break;
 }
 case 'rayleigh-quotient': {
  const p=plot({xmin:0,xmax:7,ymin:1.2,ymax:3.4,w:500,h:180,left:65});
  const errs=[1.0,0.2,0.02439,0.00274,0.000305,0.000034,0.000004]; // actual Rayleigh errors for A=[[2,1],[1,2]], v0=(1,0)
  s=p.s+p.hline(3,'stroke-dasharray="5 4" stroke="#5d8a6b"');
  errs.forEach((e,i)=>{s+=p.dot(i,3-e,warm,4);if(i>0)s+=p.seg(i-1,3-errs[i-1],i,3-e,'',warm,1.8);});
  s+=p.label(3,3.25,'λ₁ = 3 (Rayleigh quotient)',12,'middle',green)+p.label(4.2,1.8,'squared-order accuracy',12,'middle',warm);break;
 }
 case 'gradient-descent-contours': {
  h=245;s='';
  const cx=250,cy=120;
  for(let k=1;k<=4;k++){s+=`<ellipse cx="${cx}" cy="${cy}" rx="${(76*Math.sqrt(k*k*0.25)).toFixed(1)}" ry="${(76*Math.sqrt(k*k*0.25/10)).toFixed(1)}" fill="none" stroke="${accent}" stroke-width="1.4"/>`;}
  s+=`<ellipse cx="${cx}" cy="${cy}" rx="13" ry="5" fill="${red}" fill-opacity=".7"/>`;
  // Actual GD iterates, alpha=0.09 from (1,1): factors 0.82 (x) and -0.8 (y) per step.
   const pts=[];let gx=1,gy=1;
   for(let i=0;i<8;i++){pts.push([cx+76*gx,cy-76*gy]);const nx=gx-0.09*2*gx,ny=gy-0.09*20*gy;gx=nx;gy=ny;}
  for(let i=0;i<pts.length-1;i++){s+=arrow(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],warm,2);}
  pts.forEach(([a,b])=>{s+=dot(a,b,red,4);});
   s+=dot(cx,cy,green,5);
  s+=t(320,230,'zigzag across a narrow valley (κ = 10, α = 0.09)',13);break;
 }
 case 'line-search-line': {
  const p=plot({xmin:0,xmax:3,ymin:-1,ymax:5,w:500,h:180,left:65});
  const phi=a=>2-3*a+0.8*a*a;
  s=p.s+p.curve(phi,{from:0,to:3,color:ink})+p.seg(0,2,1.4,2-4.2,'stroke-dasharray="5 4"',red,1.8);
  s+=p.dot(1.875,phi(1.875),accent,4.5)+p.label(2.5,3.6,'φ(α) along direction',12,'middle',ink)+p.label(1.2,0.6,'linear prediction',12,'middle',red)+p.label(2.5,-0.5,'α*',12,'middle',accent);break;
 }
 case 'constrained-tangent': {
  h=245;s='';
  const cx=300,cy=125;
  for(let k=1;k<=4;k++){s+=`<ellipse cx="${cx}" cy="${cy}" rx="${34*k}" ry="${34*k}" fill="none" stroke="${accent}" stroke-width="1.4"/>`;}
  s+=line(120,215,500,35,'stroke="#a85d50" stroke-width="2.4"');
  s+=dot(302,129,red,6); // foot of perpendicular from contour centre (300,125) onto the constraint line: tangency point
  s+=t(300,225,'constraint line x + y = 4',13,'middle',red)+t(150,60,'objective contours',13,'start',accent)+t(335,115,'optimum (2, 2): ∇f ∥ ∇h',13,'start',red);break;
 }
 case 'penalty-contours': {
  h=240;s='';
  const cx=320,cy=120;
  for(let k=1;k<=3;k++){s+=`<ellipse cx="${cx+28}" cy="${cy}" rx="${32*k}" ry="${20*k}" fill="none" stroke="${accent}" stroke-width="1.4"/>`;}
  s+=line(cx+28,20,cx+28,205,'stroke="#a85d50" stroke-width="2.4"');
  s+=dot(cx-18,cy,red,5)+dot(cx+12,cy,warm,5)+dot(cx+28,cy,green,5);
  s+=t(320,228,'penalised minima → boundary as ρ grows',13)+t(320,45,'feasible boundary',12,'middle',red);break;
 }
 case 'verification-pipeline': {
  h=230;s='';
  s+=rect(40,60,180,70,pale)+t(130,92,'VERIFICATION',15,'middle',accent)+t(130,115,'solving equations right',12);
  s+=rect(270,60,180,70,pale)+t(360,92,'VALIDATION',15,'middle',accent)+t(360,115,'right equations',12);
  s+=rect(500,60,180,70,pale)+t(590,92,'REPORT',15,'middle',accent)+t(590,115,'error + reproducibility',12);
  s+=arrow(225,95,265,95)+arrow(455,95,495,95);
  s+=t(320,180,'known answers · manufactured solutions · order studies · held-out data',13);break;
 }
 case 'manufactured-solution': {
  h=230;s='';
  s+=rect(30,55,190,75,blue)+t(125,85,'choose u*',15)+t(125,108,'exact answer first',12);
  s+=rect(255,55,190,75,pale)+t(350,85,'derive data',15)+t(350,108,'forcing terms',12);
  s+=rect(480,55,160,75,warm)+t(560,85,'run code',15)+t(560,108,'compare + order',12);
  s+=arrow(225,92,250,92)+arrow(450,92,475,92);
  s+=t(320,185,'observed order must match theory — a mismatch is a bug alarm',13);break;
 }
 default: {
  s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/><text x="320" y="130" text-anchor="middle" font-size="16">Missing figure ${esc(id)}</text>`;h=240;
 }
 }
 return wrap(id,h,s);
}

export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Contours with a descent path and a bracket">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <ellipse cx="320" cy="150" rx="230" ry="90" fill="none" stroke="#487e94" stroke-width="2"/>
 <ellipse cx="320" cy="150" rx="150" ry="58" fill="none" stroke="#487e94" stroke-width="1.5"/>
 <ellipse cx="320" cy="150" rx="75" ry="29" fill="none" stroke="#a85d50" stroke-width="1.5"/>
 <circle cx="320" cy="150" r="6" fill="#a85d50"/>
 <path d="M90 70 L180 105 L240 120 L290 138 L320 150" fill="none" stroke="#d9a441" stroke-width="2.5"/>
 <path d="M470 245 L540 200" stroke="#234654" stroke-width="2"/>
 <circle cx="470" cy="245" r="5" fill="#234654"/><circle cx="540" cy="200" r="5" fill="#5d8a6b"/>
 <text x="90" y="285" font-family="Arial,sans-serif" font-size="14" fill="#566570">optimisation</text>
 <text x="470" y="178" font-family="Arial,sans-serif" font-size="14" fill="#566570">bracketing</text>
 <text x="320" y="40" font-family="Arial,sans-serif" font-size="14" fill="#487e94" text-anchor="middle">approximation with error control</text>
 </svg>`;
}
