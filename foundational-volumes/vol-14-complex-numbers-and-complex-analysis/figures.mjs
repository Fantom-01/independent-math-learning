// Original explanatory SVG diagrams for the complex analysis volume.
// Coordinates computed from named functions/domains; diagrams illustrate, they do not prove.
const ink='#234654',accent='#487e94',pale='#edf3f5',blue='#cbdfe8',warm='#d9a441',green='#5d8a6b',red='#a85d50';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const t=(x,y,s,size=15,anchor='middle',fill=ink,weight='400')=>`<text x="${x}" y="${y}" fill="${fill}" font-size="${size}" font-weight="${weight}" text-anchor="${anchor}" font-family="Arial,sans-serif">${esc(s)}</text>`;
const line=(x,y,a,b,extra='')=>`<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const rect=(x,y,w,h,fill=pale,extra='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${fill}" stroke="${ink}" ${extra}/>`;
function arrow(x,y,a,b,color=accent,width=2){const th=Math.atan2(b-y,a-x),r=8;return `<path d="M${x},${y} L${a},${b} M${a-r*Math.cos(th-.45)},${b-r*Math.sin(th-.45)} L${a},${b} L${a-r*Math.cos(th+.45)},${b-r*Math.sin(th+.45)}" fill="none" stroke="${color}" stroke-width="${width}"/>`;}
const dot=(x,y,color=accent,r=4)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${color}"/>`;
const wrap=(id,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-',' '))}</title>${s}</svg>`;
let plotSeq=0;
function cplot({left=70,top=22,w=500,h=200,xmin=-3,xmax=3,ymin=-2.5,ymax=2.5}={}){
 // Equal aspect: one unit in Re equals one unit in Im, so circles are circles.
 const sc=Math.min(w/(xmax-xmin),h/(ymax-ymin)); w=sc*(xmax-xmin); h=sc*(ymax-ymin);
 const X=v=>left+(v-xmin)*w/(xmax-xmin),Y=v=>top+h-(v-ymin)*h/(ymax-ymin);let s='';
 for(let v=Math.ceil(xmin);v<=xmax;v++)s+=line(X(v),top,X(v),top+h,'opacity=".09"');
 for(let v=Math.ceil(ymin);v<=ymax;v++)s+=line(left,Y(v),left+w,Y(v),'opacity=".09"');
 s+=arrow(left,Y(0),left+w+9,Y(0),ink)+arrow(X(0),top+h,X(0),top-6,ink);
 s+=t(left+w+18,Y(0)+5,'Re',13)+t(X(0)-14,top-4,'Im',13);
 for(let v=Math.ceil(xmin);v<=xmax;v++){if(v)s+=t(X(v),Y(0)+16,v,11);}
 for(let v=Math.ceil(ymin);v<=ymax;v++){if(v)s+=t(X(0)-8,Y(v)+4,v,11,'end');}
 const pt=(z)=>[X(z[0]),Y(z[1])];
 const dotz=(z,color=accent,r=4)=>{const [a,b]=pt(z);return dot(a,b,color,r);};
 const seg=(a,b,extra='',color=ink,width=1.8)=>{const [x1,y1]=pt(a),[x2,y2]=pt(b);return line(x1,y1,x2,y2,`stroke="${color}" stroke-width="${width}" ${extra}`);};
 const arrowz=(a,b,color=accent,width=2)=>{const [x1,y1]=pt(a),[x2,y2]=pt(b);return arrow(x1,y1,x2,y2,color,width);};
 const circle=(c,r,extra='',color=accent,width=2)=>{const [cx,cy]=pt(c);const rx=(X(c[0]+r)-X(c[0])),ry=(Y(c[1])-Y(c[1]+r));return `<ellipse cx="${cx}" cy="${cy}" rx="${Math.abs(rx)}" ry="${Math.abs(ry)}" fill="none" stroke="${color}" stroke-width="${width}" ${extra}/>`;};
 const label=(z,str,size=13,anchor='middle',color=ink)=>{const [a,b]=pt(z);return t(a,b,str,size,anchor,color);};
 const arc=(c,r,a0,a1,extra='',color=accent,width=2.2)=>{let d='';const N=60;for(let i=0;i<=N;i++){const th=a0+(a1-a0)*i/N;const [px,py]=pt([c[0]+r*Math.cos(th),c[1]+r*Math.sin(th)]);d+=(i?'L':'M')+px.toFixed(1)+','+py.toFixed(1);}return `<path d="${d}" fill="none" stroke="${color}" stroke-width="${width}" ${extra}/>`;};
 return {X,Y,s,pt,dotz,seg,arrowz,circle,label,arc};
}
function plot({left=62,top=22,w=500,h=195,xmin=-1,xmax=5,ymin=-1,ymax=5,grid=true}={}){
 const x=v=>left+(v-xmin)*w/(xmax-xmin),y=v=>top+h-(v-ymin)*h/(ymax-ymin);let s='';
 if(grid){for(let v=Math.ceil(xmin);v<=xmax;v++)s+=line(x(v),top,x(v),top+h,'opacity=".09"');for(let v=Math.ceil(ymin);v<=ymax;v++)s+=line(left,y(v),left+w,y(v),'opacity=".09"');}
 s+=arrow(left,y(0),left+w+9,y(0),ink)+arrow(x(0),top+h,x(0),top-6,ink);
 const curve=(fn,{color=accent,width=2.2,from=xmin,to=xmax,samples=300}={})=>{let d='',open=false;for(let i=0;i<=samples;i++){const a=from+(to-from)*i/samples,b=fn(a);if(!Number.isFinite(b)){open=false;continue;}const px=x(a),py=y(b);if(!open){d+=`M${px.toFixed(1)},${py.toFixed(1)}`;open=true;}else d+=`L${px.toFixed(1)},${py.toFixed(1)}`;}return `<path d="${d}" fill="none" stroke="${color}" stroke-width="${width}"/>`;};
 return {x,y,s,curve,label:(a,b,z,size=13,anchor='middle',color=ink)=>t(x(a),y(b),z,size,anchor,color),dot:(a,b,color=accent)=>dot(x(a),y(b),color)};
}
export function figure(id){
 let s='',h=250;
 switch(id){
 case 'complex-plane-points':{
  const p=cplot({xmin:-3,xmax:3.5,ymin:-2.5,ymax:2.5});s=p.s;
  const pts=[[2,1,'2+i',accent],[1,-2,'1−2i',red],[-2,1.5,'−2+1.5i',warm],[0,0,'0',ink]];
  pts.forEach(([a,b,lab,c])=>{s+=p.seg([0,0],[a,b],'',c,1.6)+p.dotz([a,b],c,5)+p.label([a+0.3,b+0.25],lab,13,'middle',c);});
  s+=p.label([2.2,2.1],'z = x + iy (Re, Im)',13);break;}
 case 'polar-form':{
  const p=cplot({xmin:-1,xmax:3.5,ymin:-0.8,ymax:2.8});s=p.s;
  const z=[2,1.2];s+=p.seg([0,0],z,'',accent,2)+p.dotz(z,red,5)+p.arc([0,0],0.9,0,Math.atan2(1.2,2));
  s+=p.seg([0,0],[2,0],'',ink,1.2)+p.seg([2,0],[2,1.2],'stroke-dasharray="4 3"',ink,1.2);
  s+=p.label([2.2,1.5],'z',13,'middle',red)+p.label([1,-0.35],'x = r cosθ',12)+p.label([2.5,0.6],'y = r sinθ',12)+p.label([0.7,0.35],'θ',13,'middle',warm)+p.label([1.2,2.4],'r = |z|, z = re^{iθ}',13);break;}
 case 'roots-of-unity':{
  const p=cplot({xmin:-1.6,xmax:1.6,ymin:-1.6,ymax:1.6,w:420,h:210,left:90});s=p.s+p.circle([0,0],1);
  for(let k=0;k<6;k++){const th=k*Math.PI/3;const z=[Math.cos(th),Math.sin(th)];s+=p.dotz(z,k===0?red:accent,5);}
  s+=p.label([1.25,0.2],'1',13,'middle',red)+p.label([0,1.45],'6th roots of unity on |z|=1',13)+p.label([0.9,-1.2],'angles kπ/3',12);break;}
 case 'plane-transformations':{
  h=255;s='';
  const p=cplot({left:20,top:20,w:300,h:170,xmin:-2,xmax:2,ymin:-1.5,ymax:1.5});s+=p.s+p.circle([0,0],0.8)+p.dotz([0.8,0],red,4);
  s+=t(170,215,'circle centred 0 radius 0.8',12);
  s+=arrow(330,105,375,105,warm,2.5);
  const q=cplot({left:380,top:20,w:240,h:170,xmin:-2,xmax:2,ymin:-1.5,ymax:1.5});s+=q.s+q.seg([-1.5,0.5],[1.5,-0.5],'',accent,2)+q.dotz([0.8,0],red,4);
  s+=t(500,215,'after stretch/rotate (schematic placement — linear map formula in text)',11,'middle',warm);break;}
 case 'exp-grid-taylor':
 case 'exp-grid':{
  h=260;s='';
  const p=cplot({left:25,top:20,w:290,h:170,xmin:-3,xmax:3,ymin:-2,ymax:2,});s+=p.s;
  // vertical/horizontal lines in domain approximated clipped
  for(let a=-2;a<=2;a+=1)s+=p.seg([a,-2],[a,2],'opacity=".35"',accent,1);
  for(let b=-1.5;b<=1.5;b+=1)s+=p.seg([-3,b],[3,b],'opacity=".35"',accent,1);
  s+=t(170,215,'domain grid (Re, Im)',12);
  const q=cplot({left:340,top:20,w:280,h:170,xmin:-4,xmax:4,ymin:-2,ymax:2});s+=q.s;
  // image: rays from origin at angles b, radii e^a clipped approx circles/rays schematic exact angles
  [-1.5,-0.5,0.5,1.5].forEach(th=>{s+=q.seg([0,0],[3.5*Math.cos(th),3.5*Math.sin(th)],'opacity=".5"',red,1.4);});
  [0.37,1,2.72].forEach(r=>{s+=q.circle([0,0],Math.min(r,1.9),'opacity=".45"',warm,1.4);});
  s+=t(480,215,'image: rays (angles) and circles (moduli eˣ)',12)+t(320,245,'exp maps vertical strip period 2πi onto punctured plane — grid computed at sampled lines',12,'middle',red);break;}
 case 'branch-cut':{
  const p=cplot({xmin:-3,xmax:3,ymin:-2.2,ymax:2.2});s=p.s;
  s+=p.seg([-3,0],[-0.2,0],'stroke-dasharray="6 4"',red,2.5);
  s+=p.dotz([0,0],ink,5)+p.label([-2,-0.45],'branch cut (chosen): negative real axis',12,'middle',red)+p.label([1.5,1.8],'principal branch: −π < Arg z < π',12);
  s+=p.arc([0,0],1.2,-2.8,2.8,'',accent,1.6);break;}
 case 'log-strip':{
  const p=cplot({xmin:-3.5,xmax:3.5,ymin:-3.5,ymax:3.5,w:420,h:190,left:60});s=p.s;
  s+=p.seg([-3,Math.PI],[3,Math.PI],'stroke-dasharray="5 4"',red,2)+p.seg([-3,-Math.PI],[3,-Math.PI],'stroke-dasharray="5 4"',red,2);
  s+=p.label([0,3.3],'Im = π (excluded boundary)',12,'middle',red)+p.label([0,-3.3],'strip −π < Im w < π',12);
  s+=p.label([1.9,-0.8],'Log image of slit plane',12,'start');break;}
 case 'contour-circle':{
  const p=cplot({xmin:-2,xmax:2,ymin:-2,ymax:2});s=p.s;
  s+=p.circle([0,0],1.3,'',accent,2.5)+p.dotz([1.3,0],red,5)+p.arrowz([1.3,0],[1.05,0.75],warm,2.5);
  s+=p.label([0,1.65],'counterclockwise circle |z|=1.3',12)+p.label([1.55,-0.35],'start 1.3, CCW ↑',12,'start',warm)+p.label([0,-1.7],'orientation matters for sign',12,'middle',red);break;}
 case 'closing-contour':
 case 'contour-rectangle':{
  const p=cplot({xmin:-2,xmax:2.5,ymin:-1.8,ymax:1.8});s=p.s;
  const pts=[[-1,-1],[1.8,-1],[1.8,1],[-1,1]];
  for(let i=0;i<4;i++)s+=p.seg(pts[i],pts[(i+1)%4],'',accent,2.2);
  s+=p.arrowz([-1,-1],[0.4,-1],warm,2)+p.arrowz([1.8,-1],[1.8,0.4],warm,2)+p.arrowz([1.8,1],[0.4,1],warm,2)+p.arrowz([-1,1],[-1,0.2],warm,2);
  s+=p.label([0.4,1.45],'rectangle contour, CCW (bottom → right → top → left)',12);break;}
 case 'cauchy-circle':{
  const p=cplot({xmin:-2,xmax:2,ymin:-2,ymax:2});s=p.s+p.circle([0,0],1.5)+p.circle([0,0],0.8,'',warm,1.8);
  s+=p.dotz([0,0],red,5)+p.label([0,1.85],'outer contour; inner circle for Cauchy formula',12)+p.label([0.6,-0.5],'f analytic inside/on (hypothesis!)',12,'middle',green);break;}
 case 'laurent-annulus':{
  const p=cplot({xmin:-2.2,xmax:2.2,ymin:-2.2,ymax:2.2});s=p.s+p.circle([0,0],0.7,'',red,2)+p.circle([0,0],1.7,'',accent,2);
  s+=p.label([0,1.95],'converges in annulus 0.7 < |z| < 1.7 (radii from example)',12)+p.label([0,-1.15],'principal part ‖ series in 1/z',12,'middle',red);break;}
 case 'residue-winding':{
  const p=cplot({xmin:-2,xmax:2,ymin:-2,ymax:2});s=p.s+p.circle([0,0],1.4,'',accent,2.2);
  s+=p.dotz([0,0],red,6)+p.arrowz([1.4,0],[1.15,0.8],warm,2.5);
  s+=p.label([0,1.7],'contour winds once around pole at 0',12)+p.label([0.9,-0.9],'∮ f = 2πi × Res (× winding)',12,'middle',green);break;}
 case 'conformal-z2':{
  h=260;s='';
  const p=cplot({left:25,top:20,w:290,h:170,xmin:-2,xmax:2,ymin:-1.5,ymax:1.5});s+=p.s;
  for(let a=-1.5;a<=1.5;a+=0.75)s+=p.seg([a,-1.5],[a,1.5],'opacity=".4"',accent,1);
  for(let b=-1.5;b<=1.5;b+=0.75)s+=p.seg([-2,b],[2,b],'opacity=".4"',accent,1);
  s+=t(170,215,'square grid in z-plane',12);
  const q=cplot({left:340,top:20,w:280,h:170,xmin:-3,xmax:3,ymin:-2.2,ymax:2.2});s+=q.s;
  // images of grid lines under z^2 sampled as polylines (parabolas) via arc-like paths: use seg chains
  const chain=(fn)=>{let d='';for(let i=0;i<=40;i++){const v=-1.5+3*i/40;const w=fn(v);const [px,py]=q.pt(w);if(Math.abs(w[0])>3||Math.abs(w[1])>2.2){d+='';continue;}d+=(d&&d.endsWith('L')?'':'')+(i===0?'M':'L')+px.toFixed(1)+','+py.toFixed(1);}return `<path d="${d}" fill="none" stroke="${warm}" stroke-width="1.6"/>`;};
  // vertical lines Re=a -> (a^2-b^2, 2ab); horizontal Im=b -> (a^2-b^2,2ab)
  [-1,-0.5,0.5,1].forEach(a=>{s+=chain(b=>[a*a-b*b,2*a*b]);});
  [-1,-0.5,0.5,1].forEach(b=>{s+=chain(a=>[a*a-b*b,2*a*b]);});
  s+=t(480,215,'z² image: parabolas, angles preserved (conformal away from 0)',12)+t(320,245,'grid angles preserved where f′≠0 — theorem in text',12,'middle',green);break;}
 case 'mobius-circles':{
  h=255;s='';
  const p=cplot({left:25,top:20,w:290,h:170,xmin:-3,xmax:3,ymin:-2,ymax:2});s+=p.s+p.circle([0,0],1.2)+p.seg([-3,0],[3,0],'stroke-dasharray="4 3"',warm,1.5);
  s+=t(170,215,'circle + real line in z',12);
  s+=arrow(325,105,365,105,warm,2.5);
  const q=cplot({left:370,top:20,w:250,h:170,xmin:-3,xmax:3,ymin:-2,ymax:2});s+=q.s+q.circle([0,0],1,'',accent,2);
  {const [mx,my]=q.pt([1,0]);s+=`<circle cx="${mx}" cy="${my}" r="6" fill="white" stroke="${red}" stroke-width="2"/>`;s+=q.label([1.7,0.35],'1 excluded (∞)',12,'start',red);}
  s+=t(495,215,'Cayley: real axis ↦ unit circle minus 1',12)+t(320,240,'Möbius maps circles/lines to circles/lines — example computed in text',12,'middle',green);break;}
 case 'sphere-chart':
 case 'riemann-sphere':{
  h=260;s='';
  s+=`<circle cx="320" cy="130" r="90" fill="${blue}" fill-opacity=".35" stroke="${accent}" stroke-width="2.5"/>`;
  s+=line(150,130,490,130,'opacity=".6"');s+=line(320,40,320,220,'opacity=".6"');
  s+=dot(320,40,red,6)+t(345,45,'∞ north pole',13,'start',red);
  s+=`<path d="M320,220 L320,130" stroke="${warm}" stroke-width="2.5" stroke-dasharray="5 4"/>`;
  s+=t(320,245,'stereographic projection: plane ∪ {∞} ≅ sphere (schematic — projection rays omitted, identification exact)',12,'middle',warm);break;}
 case 'zeros-inside-preview':
 case 'argument-principle':{
  const p=cplot({xmin:-2,xmax:2,ymin:-2,ymax:2});s=p.s+p.circle([0,0],1.4,'',accent,2.2);
  s+=p.dotz([0.7,0],red,5)+p.dotz([-0.7,0],green,5)+p.arrowz([1.4,0],[1.15,0.75],warm,2.5);
  s+=p.label([0,1.75],'contour; zeros/poles marked inside',12)+p.label([0.7,-0.45],'zero',12,'middle',red)+p.label([-0.7,-0.45],'pole example',12,'middle',green)+p.label([0,-1.75],'winding = zeros − poles (argument principle, stated precisely in text)',12);break;}
 case 'essential-singularity':{
  const p=plot({xmin:-1,xmax:1,ymin:-2,ymax:2,w:300,h:175,left:45});s=p.s;
  s+=p.curve(x=>Math.abs(x)<0.04?NaN:Math.sin(1/x),{from:-1,to:-0.04,color:red,width:1.4});
  s+=p.curve(x=>Math.abs(x)<0.04?NaN:Math.sin(1/x),{from:0.04,to:1,color:red,width:1.4});
  s+=p.label(0,2.3,'sin(1/x) real shadow: essential at 0',12,'middle',red)+p.label(0,-1.7,'complex e^{1/z} wild near 0 (Casorati stated)',12);break;}
 default:{s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/><text x="320" y="130" text-anchor="middle" font-size="16">Missing figure ${esc(id)}</text>`;h=240;}
 }
 return wrap(id,h,s);
}
export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Complex plane with circle contour and grid">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <line x1="60" y1="150" x2="580" y2="150" stroke="#234654" stroke-width="1.5"/>
 <line x1="320" y1="30" x2="320" y2="270" stroke="#234654" stroke-width="1.5"/>
 <circle cx="320" cy="150" r="95" fill="none" stroke="#487e94" stroke-width="2.5"/>
 <path d="M415 150 A95 95 0 0 0 380 85" fill="none" stroke="#d9a441" stroke-width="3"/>
 <circle cx="320" cy="150" r="5" fill="#a85d50"/>
 <path d="M320 150 L385 105" stroke="#5d8a6b" stroke-width="2.5"/>
 <text x="320" y="40" font-family="Arial,sans-serif" font-size="14" fill="#487e94" text-anchor="middle">the complex plane</text>
 <text x="320" y="285" font-family="Arial,sans-serif" font-size="14" fill="#566570" text-anchor="middle">analytic · contours · residues · conformal maps</text>
 </svg>`;
}
