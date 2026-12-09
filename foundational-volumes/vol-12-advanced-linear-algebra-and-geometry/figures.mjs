// Original explanatory SVG diagrams for Advanced Linear Algebra and Geometry.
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
  for(let v=Math.ceil(xmin);v<=xmax;v++){if(v!==0&&Math.abs(v)<=20&&Math.abs(v-Math.round(v))<1e-9)s+=t(x(v),y(0)+16,v,11);}
  for(let v=Math.ceil(ymin);v<=ymax;v++){if(v!==0&&Math.abs(v)<=20&&Math.abs(v-Math.round(v))<1e-9)s+=t(x(0)-8,y(v)+4,v,11,'end');}
 }
 const g=(inner,clipped=true)=>clipped?`<g clip-path="url(#clip-${id})">${inner}</g>`:inner;
 const curve=(fn,{color=accent,width=2.2,dash='',from=xmin,to=xmax,samples=420}={})=>{
  let path='';let open=false;
  for(let i=0;i<=samples;i++){
   const a=from+(to-from)*i/samples,b=fn(a);
   if(!Number.isFinite(b)||b<ymin-3*(ymax-ymin)||b>ymax+3*(ymax-ymin)){open=false;continue;}
   const px=x(a),py=y(b);
   if(!open){path+=`M${px.toFixed(1)},${py.toFixed(1)}`;open=true;}else path+=`L${px.toFixed(1)},${py.toFixed(1)}`;
  }
  return g(`<path d="${path}" fill="none" stroke="${color}" stroke-width="${width}" ${dash?`stroke-dasharray="${dash}"`:''}/>`);
 };
 const seg=(a,b,c,d,extra='',color=ink,width=1.6)=>g(line(x(a),y(b),x(c),y(d),`stroke="${color}" stroke-width="${width}" ${extra}`));
 const area=(fn,a,b,fill=blue,opacity=.55,baseline=0)=>{
  const pts=[[a,baseline]];
  for(let i=0;i<=160;i++){const z=a+(b-a)*i/160;pts.push([z,fn(z)]);}
  pts.push([b,baseline]);
  return g(`<polygon points="${pts.map(([u,v])=>`${x(u).toFixed(1)},${y(v).toFixed(1)}`).join(' ')}" fill="${fill}" fill-opacity="${opacity}" stroke="none"/>`);
 };
 return {x,y,s,curve,seg,area,dot:(a,b,color=accent)=>dot(x(a),y(b),color),label:(a,b,z,size=15,anchor='middle',color=ink)=>t(x(a),y(b),z,size,anchor,color),vline:(a,extra='')=>g(line(x(a),top,x(a),top+h,extra)),hline:(b,extra='')=>g(line(left,y(b),left+w,y(b),extra)),g,left,top,w,h};
}
function panelLabel(x,y,z,size=14,fill=ink){return t(x,y,z,size,'middle',fill);}

export function figure(id){
 let s='',h=250;
 switch(id){
 case 'subspace-plane': {
  h=235;
  s+=`<polygon points="120,150 320,105 520,150 320,195" fill="${blue}" fill-opacity=".35" stroke="${accent}" stroke-width="2"/>`;
  s+=`<polygon points="140,120 330,78 510,120 320,162" fill="none" stroke="${warm}" stroke-width="1.6" stroke-dasharray="5 4"/>`;
  s+=arrow(320,150,430,120,accent,2)+arrow(320,150,250,185,warm,2)+arrow(320,150,470,145,green,2);
  s+=dot(320,150,red,5)+t(320,225,'x+2y−z=0 (solid) vs =1 (dashed)',13)+t(320,28,'subspace: origin required',14);
  break;
 }
 case 'span-plane': {
  h=235;
  s+=`<polygon points="120,155 320,110 520,155 320,200" fill="${blue}" fill-opacity=".35" stroke="${accent}" stroke-width="2"/>`;
  s+=arrow(320,155,450,125,accent,2)+arrow(320,155,280,185,warm,2)+arrow(320,155,400,70,red,2.4);
  s+=dot(320,155,ink,4)+t(320,225,'span(e1,e2)=plane; +(1,1,1) reaches (0,0,1)',13)+t(320,28,'span grows by escaping vectors',14);
  break;
 }
 case 'basis-coordinates': {
  const p=plot({xmin:-0.5,xmax:3.8,ymin:-0.5,ymax:2.6,equal:true,w:420,left:70});
  s=p.s;
  // parallelogram 2*b1 + b2 : b1=(1,1), b2=(1,-1)
  s+=p.seg(0,0,2,2,'',accent,2)+p.seg(2,2,3,1,'',warm,2)+p.seg(0,0,1,-1,'',warm,1.6);
  s+=arrow(p.x(0),p.y(0),p.x(3),p.y(1),red,2.4)+p.dot(3,1,red,4.5);
  s+=p.label(3.25,1.25,'(3,1)',12,'start',red)+p.label(1.2,2.15,'2b1',12,'middle',accent)+p.label(2.7,1.35,'+b2',12,'start',warm);
  break;
 }
 case 'shift-polynomials': {
  h=220;s='';
  for(let i=0;i<6;i++){const x=90+i*85;s+=dot(x,120,i===4?red:accent,7)+t(x,165,'x^'+i,14,'middle',i===4?red:ink);if(i<5)s+=arrow(x+16,120,x+69,120,warm,2);}
  s+=t(320,55,'S: p ↦ xp (shift right)',15)+t(320,200,'1 has no preimage: S injective, not surjective',13);
  break;
 }
 case 'kernel-image': {
  h=245;s='';
  s+=`<ellipse cx="320" cy="128" rx="190" ry="78" fill="${pale}" stroke="${accent}" stroke-width="2"/>`;
  s+=line(255,185,385,70,'stroke="#a85d50" stroke-width="3"');
  s+=dot(320,128,red,5)+t(320,225,'ker T (line, dim 1) collapses to 0',13)+t(320,28,'T: R³ → R², rank 2 nullity 1',14)+t(470,90,'image R²',13,'middle',accent);
  break;
 }
 case 'fibres-projection': {
  h=245;s='';
  // vertical fibres over a plane grid schematic
  s+=`<polygon points="140,170 320,130 500,170 320,205" fill="${blue}" fill-opacity=".3" stroke="${accent}"/>`;
  [[220,150],[320,140],[420,150]].forEach(([x,y])=>{s+=line(x,y,x,y-70,'stroke="#487e94" stroke-width="2"');s+=dot(x,y,red,4);s+=dot(x,y-70,warm,4);});
  s+=t(320,225,'vertical fibres = translates of ker T (z-axis)',13)+t(320,28,'T(x,y,z)=(x,y)',14);
  break;
 }
 case 'change-of-basis': {
  const p=plot({xmin:-0.5,xmax:3.8,ymin:-1.5,ymax:2.4,equal:true,w:420,left:70});
  s=p.s+p.seg(0,0,1,1,'',accent,2)+p.seg(0,0,1,-1,'',warm,2)+arrow(p.x(0),p.y(0),p.x(3),p.y(1),red,2.4)+p.dot(3,1,red,4);
  s+=p.label(3.3,1.2,'(3,1)=(2,1)B′',12,'start',red)+p.label(0.6,1.3,'b1',12,'middle',accent);
  break;
 }
 case 'transition-directions': {
  h=235;s='';
  s+=rect(40,60,240,90,pale)+t(160,95,'P e1 = (1/2, 1/2)',15)+t(160,125,'B′-coords of e1 ✓',13);
  s+=rect(360,60,240,90,pale)+t(480,95,'P⁻¹ e1 = (1, 1)',15)+t(480,125,'standard coords of b1',13);
  s+=arrow(285,105,355,105,warm,2.4)+t(320,45,'tested on e1: answers differ',14)+t(320,195,'wrong direction fails the test (Ex. 4.07)',13);
  break;
 }
 case 'dual-basis': {
  const p=plot({xmin:-0.5,xmax:3.8,ymin:-0.5,ymax:3.2,equal:true,w:380,left:80});
  s=p.s+p.curve(x=>4-x,{from:0.6,to:3.4,color:accent,dash:'5 4'})+p.curve(x=>x+2,{from:0.1,to:1.2,color:warm,dash:'5 4'});
  s+=p.dot(3,1,red,5)+p.label(3.2,1.35,'(3,1): (2,1)',12,'start',red)+p.label(1,3.4,'b¹ levels x+y=c',12,'start',accent);
  break;
 }
 case 'annihilator': {
  const p=plot({xmin:-0.5,xmax:3.5,ymin:-0.5,ymax:3.5,equal:true,w:360,left:85});
  s=p.s+p.seg(0,0,3,3,'',red,2.4);
  [0.5,1.5,2.5].forEach(c=>{s+=p.seg(c-0.8,-0.8+c*0+ (0),0,0,'',ink,0);});
  s+=p.curve(x=>x-1.5,{from:1.5,to:3.2,color:accent,dash:'5 4'})+p.curve(x=>x+1,{from:0,to:2.2,color:accent,dash:'5 4'});
  s+=p.label(2.2,2.55,'(1,1) direction',12,'start',red)+p.label(1.8,0.7,'x−y = const levels',12,'middle',accent);
  break;
 }
 case 'quadratic-levels': {
  h=245;s='';
  const p1=plot({left:20,top:30,w:185,h:150,xmin:-1.6,xmax:1.6,ymin:-1.6,ymax:1.6,equal:true,grid:false});
  s+=p1.s;
  [0.6,1.1,1.5].forEach(R=>{let d='';for(let i=0;i<=80;i++){const th=i/80*2*Math.PI;d+=(i?'L':'M')+p1.x(R*Math.cos(th)).toFixed(1)+','+p1.y(R*Math.sin(th)).toFixed(1)+' ';}s+=p1.g(`<path d="${d}Z" fill="none" stroke="${accent}" stroke-width="1.7"/>`);});
  s+=t(112,215,'x²+y²: circles (2,0)',13);
  const p2=plot({left:230,top:30,w:185,h:150,xmin:-1.6,xmax:1.6,ymin:-1.6,ymax:1.6,equal:true,grid:false});
  s+=p2.s+p2.seg(-1.6,0.6,0.6,-1.6,'',warm,2)+p2.seg(-1.6,1.6,1.6,-1.6,'',warm,2)+p2.seg(-0.6,1.6,1.6,-0.6,'',warm,2);
  s+=t(322,215,'(x+y)²: parallel lines',13);
  const p3=plot({left:440,top:30,w:185,h:150,xmin:-1.6,xmax:1.6,ymin:-1.6,ymax:1.6,equal:true,grid:false});
  s+=p3.s+p3.curve(x=>Math.sqrt(x*x-1),{from:-1.5,to:-1,color:green,width:1.8})+p3.curve(x=>Math.sqrt(x*x-1),{from:1,to:1.5,color:green,width:1.8})+p3.curve(x=>-Math.sqrt(x*x-1),{from:-1.5,to:-1,color:green,width:1.8})+p3.curve(x=>-Math.sqrt(x*x-1),{from:1,to:1.5,color:green,width:1.8});
  s+=t(532,215,'x²−y²: hyperbolas (1,1)',13);
  break;
 }
 case 'completing-square': {
  const p=plot({xmin:-2,xmax:2,ymin:-2,ymax:2,equal:true,w:360,left:95});
  // hyperbola contours 2X^2-17/8 Y^2 = c in sheared coords: draw in (x,y) via X=x+0.75y: solve y from x? draw parametric in (X,Y) then map: x=X-0.75Y
  s=p.s;
  [ -3,-1.5,1.5,3].forEach(c=>{for(const sgn of [1,-1]){let d='';for(let i=0;i<=120;i++){const Y=-1.8+i*0.03;const X2=(c+17/8*Y*Y)/2;if(X2<0)continue;const X=sgn*Math.sqrt(X2);const xx=X-0.75*Y;d+=(d?'L':'M')+p.x(xx).toFixed(1)+','+p.y(Y).toFixed(1)+' ';}s+=p.g(`<path d="${d}" fill="none" stroke="${c>0?accent:warm}" stroke-width="1.7"/>`);}});
  s+=p.label(0,1.75,'Q contours (hyperbolas)',12)+p.label(1.2,-1.6,'signature (1,1)',12,'middle',warm);
  break;
 }
 case 'gram-schmidt': {
  const p=plot({xmin:-0.4,xmax:1.6,ymin:-1.2,ymax:1.2,equal:true,w:380,left:85});
  s=p.s;
  s+=arrow(p.x(0),p.y(0),p.x(1),p.y(0),accent,2.4); // v2=(1,0)
  s+=arrow(p.x(0),p.y(0),p.x(0.707),p.y(0.707),warm,2.4); // ŵ1 direction (unit)
  s+=p.seg(0.5,0.5,1,0,'stroke-dasharray="4 3"',red,2.2); // residual w2=(1/2,-1/2): foot (1/2,1/2) to tip of v2
  s+=p.dot(0.5,0.5,red,4)+p.label(1.15,0.25,'v2=(1,0)',12,'start',accent)+p.label(0.85,0.85,'ŵ1',12,'start',warm)+p.label(0.82,0.18,'w2',12,'middle',red);
  break;
 }
 case 'orthogonal-complement': {
  h=240;s='';
  s+=line(90,180,550,180,'stroke="#487e94" stroke-width="3"');
  s+=arrow(180,180,430,180,accent,2.4)+arrow(430,180,430,60,red,2.4)+arrow(180,180,430,60,warm,2.2);
  s+=`<path d="M415 180 L415 165 L430 165" fill="none" stroke="${ink}" stroke-width="1.5"/>`;
  s+=t(300,205,'W',14,'middle',accent)+t(460,120,'w⊥',13,'start',red)+t(300,90,'v = w + w⊥',14,'middle',warm)+t(320,28,'right angle: w⊥ ⊥ W',14);
  break;
 }
 case 'adjoint-geometry': {
  h=240;s='';
  s+=`<ellipse cx="320" cy="130" rx="200" ry="85" fill="${pale}" stroke="${accent}" stroke-width="2"/>`;
  s+=arrow(320,130,320,45,red,2.4)+arrow(180,130,320,130,warm,2.2);
  s+=t(320,225,'T=(x,y,z)↦(x,y);  T*(cu)=(cu,0)',14)+t(340,60,'z-axis = ker T',13,'start',red)+t(170,95,'image plane',13);
  break;
 }
 case 'least-squares-projection': {
  h=245;s='';
  s+=line(120,180,520,180,'stroke="#487e94" stroke-width="2.4"');
  s+=arrow(180,180,400,180,accent,2.4)+arrow(400,180,400,70,warm,2.4)+arrow(180,180,400,70,ink,2.2)+t(248,102,'b',14,'middle',ink);
  s+=`<path d="M385 180 L385 165 L400 165" fill="none" stroke="${ink}"/>`;
  s+=t(290,205,'im A (fitted values)',13)+t(430,120,'residual ⊥ im A',13,'start',red)+t(320,28,'b = A x̂ + residual',14);
  break;
 }
 case 'eigenvector-basis': {
  h=245;s='';
  const p=plot({xmin:-3.4,xmax:3.4,ymin:-3.4,ymax:3.4,equal:true,w:360,h:175,left:140,top:38,grid:false});
  s+=p.s;
  {let d='';for(let i=0;i<=140;i++){const th=i/140*2*Math.PI;d+=(i?'L':'M')+p.x(2*Math.cos(th)+Math.sin(th)).toFixed(1)+','+p.y(Math.cos(th)+2*Math.sin(th)).toFixed(1)+' ';}s+=p.g(`<path d="${d}Z" fill="${blue}" fill-opacity=".3" stroke="${accent}" stroke-width="2"/>`);}
  s+=arrow(p.x(0),p.y(0),p.x(3/Math.sqrt(2)),p.y(3/Math.sqrt(2)),red,2.4)+arrow(p.x(0),p.y(0),p.x(1/Math.sqrt(2)),p.y(-1/Math.sqrt(2)),green,2.4);
  s+=t(320,225,'semi-axes 3 (red, ×3) and 1 (green)',13)+t(320,28,'eigenvectors = principal axes',14);
  break;
 }
 case 'shear-failure': {
  const p=plot({xmin:-1.8,xmax:2.2,ymin:-1.8,ymax:1.8,equal:true,w:380,left:85});
  s=p.s+p.curve(t=>Math.cos(t)+Math.sin(t),{from:0,to:0,color:ink,width:0});
  // parametric curve (cos+sin, sin) as path
  let d='';for(let i=0;i<=120;i++){const tt=i/120*2*Math.PI;d+=(i?'L':'M')+p.x(Math.cos(tt)+Math.sin(tt)).toFixed(1)+','+p.y(Math.sin(tt)).toFixed(1)+' ';}
  s+=p.g(`<path d="${d}Z" fill="none" stroke="${accent}" stroke-width="2.2"/>`);
  s+=arrow(p.x(0),p.y(0),p.x(1.4),p.y(0),red,2.2)+p.label(1.55,0.2,'e1 fixed dir',12,'start',red)+p.label(0,1.65,'sheared circle',12);
  break;
 }
 case 'cayley-hamilton': {
  const p=plot({xmin:-1.8,xmax:1.8,ymin:-2.2,ymax:2.2,w:480,h:190,left:65});
  s=p.s+p.curve(x=>x*x-1,{color:accent,width:2.4})+p.hline(0,'stroke="#65737c"');
  s+=p.dot(-1,0,red,4.5)+p.dot(1,0,red,4.5)+p.label(-1,-0.45,'−1',12,'middle',red)+p.label(1,-0.45,'1',12,'middle',red)+p.label(0.85,1.9,'p(λ)=λ²−1:  p(A)=A²−I=0',13);
  break;
 }
 case 'annihilation-ladder': {
  h=225;s='';
  s+=rect(60,55,230,80,pale)+t(175,92,'(A−I) ≠ 0',16)+t(175,120,'first rung fails',13);
  s+=rect(350,55,230,80,blue)+t(465,92,'(A−I)² = 0',16)+t(465,120,'second rung: minimal (λ−1)²',13);
  s+=arrow(295,95,345,95,warm,2.6)+t(320,175,'shear: climb one rung',13);
  break;
 }
 case 'spectral-ellipse': {
  h=245;s='';
  const p=plot({xmin:-3.4,xmax:3.4,ymin:-3.4,ymax:3.4,equal:true,w:360,h:175,left:140,top:38,grid:false});
  s+=p.s;
  {let d='';for(let i=0;i<=140;i++){const th=i/140*2*Math.PI;d+=(i?'L':'M')+p.x(2*Math.cos(th)+Math.sin(th)).toFixed(1)+','+p.y(Math.cos(th)+2*Math.sin(th)).toFixed(1)+' ';}s+=p.g(`<path d="${d}Z" fill="${blue}" fill-opacity=".35" stroke="${accent}" stroke-width="2"/>`);}
  s+=arrow(p.x(0),p.y(0),p.x(3/Math.sqrt(2)),p.y(3/Math.sqrt(2)),red,2.4)+arrow(p.x(0),p.y(0),p.x(1/Math.sqrt(2)),p.y(-1/Math.sqrt(2)),green,2.2);
  s+=t(320,225,'Q rotates to axes, D scales (3,1), back',13)+t(320,28,'A = QDQᵀ principal axes',14);
  break;
 }
 case 'inertia-signs': {
  h=230;s='';
  const bars=[[120,'diag(3,1)',[3,1],'++  (2,0)'],[320,'diag(2,−1)',[2,-1],'±  (1,1)'],[520,'diag(1,0)',[1,0],'0  (1,0,1)']];
  bars.forEach(([cx,lab,vals,sig])=>{
   vals.forEach((v,i)=>{const col=v>0?green:(v<0?red:'#999');const hh=Math.abs(v)*26;s+=`<rect x="${cx-32+i*38}" y="${v>0?150-hh:150}" width="26" height="${hh||4}" fill="${col}" stroke="${ink}"/>`;});
   s+=line(cx-50,150,cx+50,150,'');s+=t(cx,195,lab,13)+t(cx,85,sig,13,'middle',accent);
  });
  s+=t(320,35,'eigenvalue signs = signature (symmetric case)',14);
  break;
 }
 case 'triangularisation': {
  h=240;s='';
  s+=rect(180,40,280,150,'white')+t(320,68,'upper triangular',14)+t(320,105,'λ1   *   *',15)+t(320,140,'0   λ2   *',15)+t(320,175,'0   0   λ3',15);
  s+=t(320,215,'adapted flag basis; R₉₀ over R: no real flag',13);
  break;
 }
 case 'flag-subspaces': {
  h=240;s='';
  [230,150,70].forEach((w,i)=>{s+=`<polygon points="${320-w},${185-i*45} ${320+w},${185-i*45} ${320+w-40},${150-i*45} ${320-w+40},${150-i*45}" fill="${blue}" fill-opacity="${0.25+i*0.2}" stroke="${accent}"/>`;});
  s+=t(320,225,'0 ⊂ W1 ⊂ W2 ⊂ V (each invariant)',13)+t(320,30,'nested invariant flags',14);
  break;
 }
 case 'jordan-chains': {
  h=240;s='';
  const chain=(x0,y0,n,lab)=>{let o='';for(let i=0;i<n;i++){o+=dot(x0+i*62,y0,accent,6);o+=t(x0+i*62,y0+28,'v'+(i+1),12);if(i<n-1)o+=arrow(x0+(i+1)*62-8,y0,x0+i*62+8,y0,warm,2);}o+=t(x0+(n-1)*31,y0-32,lab,13);return o;};
  s+=chain(70,90,3,'J3(λ): one chain of 3')+chain(330,90,2,'J2(λ)')+chain(70,175,1,'[λ]')+chain(330,175,1,'[λ]');
  s+=t(320,225,'N: vi+1 ↦ vi (arrows), Nv1=0',13);
  break;
 }
 case 'weyr-counting': {
  h=235;s='';
  // staircase increments 2,1,1 cumulative dims 2,3,4 for blocks 3,1 (k=1,2,3) plus 0 at k=0
  const pts=[[60,190],[110,190],[110,120],[160,120],[160,85],[210,85],[210,50],[270,50]];
  s+=line(50,190,560,190,'')+line(50,190,50,45,'');
  let d='';pts.forEach(([x,y],i)=>{d+=(i?'L':'M')+x+','+y+' ';});
  s+=`<path d="${d}" fill="none" stroke="${accent}" stroke-width="2.4"/>`;
  s+=t(320,28,'dim ker(T−λI)^k: increments = #blocks of size ≥k',14)+t(320,215,'blocks 3,1: dims 2,3,4',13);
  break;
 }
 case 'tensor-basis': {
  h=240;s='';
  for(let i=0;i<2;i++)for(let j=0;j<2;j++){const x=210+j*130,y=80+i*80;s+=rect(x-42,y-26,84,52,pale)+t(x,y+6,'e'+(i+1)+'⊗e'+(j+1),14);}
  s+=t(320,215,'grid = basis eᵢ⊗eⱼ (dim 4)',13)+t(320,30,'tensor basis grid',14);
  break;
 }
 case 'symmetric-exterior': {
  h=240;s='';
  s+=t(160,45,'S²: 3 basis tensors',15,'middle',accent)+t(480,45,'∧²: 1 basis tensor',15,'middle',red);
  const sym=['e1⊙e1','e1⊙e2','e2⊙e2'];
  sym.forEach((lab,i)=>{s+=rect(45+i*105,80,95,55,pale)+t(92+i*105,113,lab,14);});
  s+=rect(430,80,100,55,'#f3e2e0')+t(480,113,'e1∧e2',14);
  s+=t(320,190,'dims m(m+1)/2=3 vs m(m−1)/2=1 (m=2)',13);
  break;
 }
 case 'affine-projective': {
  h=250;s='';
  s+=`<rect x="90" y="55" width="420" height="150" fill="${pale}" stroke="${accent}" stroke-width="2"/>`;
  s+=line(90,110,510,110,'stroke="#a85d50" stroke-width="2.4"')+line(90,160,510,160,'stroke="#487e94" stroke-width="2"');
  s+=t(320,32,'affine plane with parallel lines y=1, y=2',14)+t(320,135,'y=1 ∥ y=2 meet at [1:0:0] (declared)',13)+t(320,225,'projective closure: parallels meet at infinity',13);
  break;
 }
 case 'homogeneous-chart': {
  h=245;s='';
  s+=dot(320,190,red,5)+t(320,215,'origin',12);
  s+=line(320,190,455,25,'stroke="#487e94" stroke-width="2.2"')+line(320,190,185,25,'stroke="#d9a441" stroke-width="2.2"');
  s+=line(150,80,490,80,'stroke="${accent}" stroke-width="2.4"'.replace('${accent}',accent));
  s+=dot(410,80,green,5)+dot(230,80,ink,4)+t(425,68,'[1:1:1]→(1,1)',12,'start',green)+t(320,28,'one ray = one projective point',14)+t(320,235,'Z=1 plane cuts every non-horizontal ray once',13);
  break;
 }
 case 'conic-types': {
  h=250;s='';
  const p1=plot({left:20,top:30,w:185,h:150,xmin:-2,xmax:2,ymin:-1.4,ymax:1.4,equal:true,grid:false});
  s+=p1.s;
  {let d='';for(let i=0;i<=90;i++){const th=i/90*2*Math.PI;d+=(i?'L':'M')+p1.x(1.5*Math.cos(th)).toFixed(1)+','+p1.y(Math.sin(th)).toFixed(1)+' ';}s+=p1.g(`<path d="${d}Z" fill="none" stroke="${accent}" stroke-width="2"/>`);}
  s+=t(112,212,'ellipse (definite)',13);
  const p2=plot({left:230,top:30,w:185,h:150,xmin:-2,xmax:2,ymin:-1.4,ymax:1.4,equal:true,grid:false});
  s+=p2.s+p2.curve(x=>Math.sqrt(1.44*(x*x/2.25-1)),{from:-2,to:-1.5,color:green,width:1.9})+p2.curve(x=>Math.sqrt(1.44*(x*x/2.25-1)),{from:1.5,to:2,color:green,width:1.9})+p2.curve(x=>-Math.sqrt(1.44*(x*x/2.25-1)),{from:-2,to:-1.5,color:green,width:1.9})+p2.curve(x=>-Math.sqrt(1.44*(x*x/2.25-1)),{from:1.5,to:2,color:green,width:1.9});
  s+=t(322,212,'hyperbola (indefinite)',13);
  const p3=plot({left:440,top:30,w:185,h:150,xmin:-1.4,xmax:1.4,ymin:-0.4,ymax:2,equal:false,grid:false});
  s+=p3.s+p3.curve(x=>x*x,{color:warm,width:2.2});
  s+=t(532,212,'parabola (degenerate)',13);
  break;
 }
 case 'isometry-types': {
  h=250;s='';
  const mini=(cx,cy,draw,lab)=>draw(cx,cy)+t(cx,cy+78,lab,13);
  s+=mini(100,105,(cx,cy)=>arrow(cx-35,cy,cx+35,cy,accent,2),'translation');
  s+=mini(250,105,(cx,cy)=>{let o='';for(let i=0;i<=60;i++){const th=i/60*2*Math.PI;o+=(i?'L':'M')+(cx+32*Math.cos(th)).toFixed(1)+','+(cy+32*Math.sin(th)).toFixed(1)+' ';}return `<path d="${o}Z" fill="none" stroke="${green}" stroke-width="2"/>`+arrow(cx,cy-32,cx+23,cy-23,green,2)+dot(cx,cy,red,4);},'rotation');
  s+=mini(400,105,(cx,cy)=>line(cx-38,cy+28,cx+38,cy-28,'stroke="#a85d50" stroke-width="2.4"')+dot(cx,cy,red,4),'reflection');
  s+=mini(545,105,(cx,cy)=>line(cx-38,cy,cx+38,cy,'stroke="#a85d50" stroke-width="2" stroke-dasharray="4 3"')+arrow(cx-30,cy-18,cx+30,cy+18,warm,2),'glide');
  s+=t(320,30,'four plane isometry types',14);
  break;
 }
 default: {
  s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/><text x="320" y="130" text-anchor="middle" font-size="16">Missing figure ${esc(id)}</text>`;h=240;
 }
 }
 return wrap(id,h,s);
}

export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Quadratic form contours and eigenvector axes">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <ellipse cx="320" cy="150" rx="220" ry="95" transform="rotate(-25 320 150)" fill="none" stroke="#487e94" stroke-width="2"/>
 <ellipse cx="320" cy="150" rx="140" ry="60" transform="rotate(-25 320 150)" fill="none" stroke="#487e94" stroke-width="1.5"/>
 <ellipse cx="320" cy="150" rx="64" ry="28" transform="rotate(-25 320 150)" fill="none" stroke="#a85d50" stroke-width="1.5"/>
 <circle cx="320" cy="150" r="6" fill="#a85d50"/>
 <path d="M320 150 L470 80 M320 150 L470 220" stroke="#234654" stroke-width="2"/>
 <text x="470" y="70" font-family="Arial,sans-serif" font-size="14" fill="#566570">eigendirections</text>
 <text x="90" y="280" font-family="Arial,sans-serif" font-size="14" fill="#566570">forms and geometry</text>
 </svg>`;
}
