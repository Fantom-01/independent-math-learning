// Original explanatory SVG diagrams for Multivariable Calculus and Differential Equations.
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
 case 'dot-product-projection': {
  const p=plot({xmin:-0.5,xmax:3.8,ymin:-0.5,ymax:2.6,equal:true,w:420,left:70});
  s=p.s;
  s+=arrow(p.x(0),p.y(0),p.x(2),p.y(1),accent,2.4); // u=(2,1)
  s+=arrow(p.x(0),p.y(0),p.x(1),p.y(2),warm,2.4); // v=(1,2)
  s+=p.seg(2,1,0.8,1.6,'stroke-dasharray="4 3"',red,1.8)+p.dot(0.8,1.6,red,4.5);
  s+=p.label(2.45,1.25,'u',13,'start',accent)+p.label(1.25,2.15,'v',13,'start',warm)+p.label(1.15,1.35,'foot',12,'start',red);
  h=235; break;
 }
 case 'cross-product-area': {
  const p=plot({xmin:-0.4,xmax:2.6,ymin:-0.4,ymax:1.8,equal:true,w:400,left:90});
  s=p.s+p.g(`<polygon points="${p.x(0)},${p.y(0)} ${p.x(2)},${p.y(0)} ${p.x(3)},${p.y(1)} ${p.x(1)},${p.y(1)}" fill="${blue}" fill-opacity=".5" stroke="${accent}" stroke-width="1.8"/>`);
  s+=arrow(p.x(0),p.y(0),p.x(2),p.y(0),accent,2.4)+arrow(p.x(0),p.y(0),p.x(1),p.y(1),warm,2.4);
  s+=p.dot(0,0,red,4)+p.label(2.3,0.35,'u=(2,0,0) drawn in plane',12,'start',accent)+p.label(0.7,1.35,'v=(1,1,0)',12,'middle',warm)+p.label(1.5,-0.3,'area = |u×v| = 2',12);
  break;
 }
 case 'helix-curve': {
  h=240;
  // schematic pseudo-3D helix (not a coordinate projection): screen x from cos t, screen y = compressed z plus sin-depth offset
  let path='';
  for(let i=0;i<=200;i++){const tt=i/200*2*Math.PI;const px=320+170*Math.cos(tt);const py=200-tt/(2*Math.PI)*150-28*Math.sin(tt);path+=(i?'L':'M')+px.toFixed(1)+','+py.toFixed(1)+' ';}
  s=`<path d="${path}" fill="none" stroke="${accent}" stroke-width="2.4"/>`;
  s+=line(150,45,150,205,'stroke-dasharray="4 3"')+line(490,45,490,205,'stroke-dasharray="4 3"');
  s+=t(150,225,'x=−1',13)+t(490,225,'x=+1',13)+t(505,208,'z=0',12,'start')+t(505,58,'z=2π',12,'start')+t(320,30,'one turn, radius 1 (z compressed)',14)+t(320,225,'x²+y²=1 cylinder',13,'middle',accent);
  break;
 }
 case 'level-curves-bowl': {
  const p=plot({xmin:-2.4,xmax:2.4,ymin:-1.8,ymax:1.8,equal:true,w:440,left:80});
  s=p.s;
  [1,2,4].forEach(c=>{const a=Math.sqrt(c),b=Math.sqrt(c/2);let path='';for(let i=0;i<=160;i++){const th=i/160*2*Math.PI;const px=p.x(a*Math.cos(th)),py=p.y(b*Math.sin(th));path+=(i?'L':'M')+px.toFixed(1)+','+py.toFixed(1)+' ';}path+='Z';const col=c===2?warm:accent;s+=p.g(`<path d="${path}" fill="none" stroke="${col}" stroke-width="2"/>`);});
  s+=p.dot(1,0,red,4)+p.dot(0,1,red,4)+p.label(1.7,0.8,'f=2',13,'middle',warm)+p.label(0,1.65,'closer in y: steeper',12);
  break;
 }
 case 'paths-disagree': {
  const p=plot({xmin:-1.4,xmax:1.4,ymin:-1.4,ymax:1.4,equal:true,w:340,left:90});
  s=p.s;
  s+=p.g(`<circle cx="${p.x(0)}" cy="${p.y(0)}" r="${p.x(1)-p.x(0)}" fill="${blue}" fill-opacity=".35" stroke="${accent}" stroke-dasharray="5 4"/>`);
  s+=p.seg(-1.3,0,1.3,0,'',accent,2)+p.seg(-1.3,-1.3,1.3,1.3,'',warm,2);
  s+=p.dot(0,0,red,5)+p.label(0.95,0.25,'y=0 → 0',12,'start',accent)+p.label(0.9,1.05,'y=x → 1/2',12,'start',warm)+p.label(-1.25,1.55,'δ-disk',12,'start',accent);
  break;
 }
 case 'squeeze-disk': {
  const p=plot({xmin:-0.5,xmax:0.5,ymin:-0.5,ymax:0.5,equal:true,w:300,left:110});
  s=p.s+p.g(`<circle cx="${p.x(0)}" cy="${p.y(0)}" r="${p.x(0.1)-p.x(0)}" fill="${blue}" fill-opacity=".5" stroke="${accent}" stroke-width="2"/>`);
  s+=p.dot(0,0,red,4)+p.label(0.32,0.32,'r<0.1',13,'start',accent)+p.label(0,-0.42,'x²+y²<0.01=ε',13);
  break;
 }
 case 'partials-vs-continuity': {
  const p=plot({xmin:-1.4,xmax:1.4,ymin:-1.4,ymax:1.4,equal:true,w:340,left:90});
  s=p.s+p.seg(-1.3,0,1.3,0,'',accent,2)+p.seg(-1.3,-1.3,1.3,1.3,'',warm,2);
  s+=`<circle cx="${p.x(0)}" cy="${p.y(0)}" r="8" fill="white" stroke="${red}" stroke-width="2"/>`+p.dot(0,0,red,3);
  s+=p.label(0.95,-0.25,'axis traces ≡0',12,'start',accent)+p.label(0.75,1.1,'diagonal ≡1/2',12,'start',warm)+p.label(0.35,0.35,'f(0,0)=0',12,'start',red);
  break;
 }
 case 'tangent-plane': {
  const p=plot({xmin:0.4,xmax:1.8,ymin:0,ymax:5,w:480,h:190,left:65});
  s=p.s+p.curve(x=>2*x*x,{from:0.45,to:1.75,color:accent,width:2.2})+p.curve(x=>4*x-2,{from:0.45,to:1.75,color:warm,width:2.2});
  s+=p.dot(1,2,red,5)+p.label(1.35,3.6,'surface z=2x² (y=2)',12,'middle',accent)+p.label(1.45,1.2,'tangent z=4x−2',12,'middle',warm)+p.label(1.12,1.65,'(1,2)',12,'start',red);
  break;
 }
 case 'gradient-field': {
  h=250;s='';
  const p=plot({xmin:-2.2,xmax:2.2,ymin:-2.2,ymax:2.2,equal:true,w:320,left:60});
  s+=p.s;
  for(let gx=-2;gx<=2;gx++)for(let gy=-2;gy<=2;gy++){const vx=-2*gx,vy=-4*gy;const n=Math.hypot(vx,vy);if(n<0.1)continue;const sc=Math.min(1,1.6/n);s+=arrow(p.x(gx),p.y(gy),p.x(gx+vx*sc*0.28),p.y(gy+vy*sc*0.28),accent,1.6);}
  // level ellipses behind? redraw simple ellipses as flattened circles via path
  [1,1.6].forEach(R=>{let path='';for(let i=0;i<=100;i++){const th=i/100*2*Math.PI;const px=p.x(R*Math.cos(th)),py=p.y(R*Math.sin(th)/Math.sqrt(2));path+=(i?'L':'M')+px.toFixed(1)+','+py.toFixed(1)+' ';}s+=p.g(`<path d="${path}Z" fill="none" stroke="${warm}" stroke-width="1.4" stroke-dasharray="4 3"/>`);});
  s+=p.dot(0,0,green,5)+p.label(1.3,1.9,'arrows uphill, ⊥ levels',12)+p.label(0,2.45,'',12);
  s+=t(320,240,'∇h=(−2x,−4y): longer in y',13);
  break;
 }
 case 'level-normal': {
  const p=plot({xmin:0,xmax:4,ymin:0,ymax:5,equal:true,w:380,left:80});
  s=p.s+p.curve(x=>6/x,{from:1.4,to:3.9,color:accent,width:2.2});
  s+=p.dot(2,3,red,5);
  s=p.s+p.curve(x=>6/x,{from:1.4,to:3.9,color:accent,width:2.2})+p.dot(2,3,red,5)+arrow(p.x(2),p.y(3),p.x(2.9),p.y(3.6),warm,2.4)+arrow(p.x(2),p.y(3),p.x(2.6),p.y(2.1),green,2.2);
  s+=p.label(3.35,3.75,'∇=(3,2)',13,'start',warm)+p.label(2.75,1.8,'tangent (2,−3)',12,'start',green)+p.label(3.2,1.2,'xy=6',13,'middle',accent);
  break;
 }
 case 'hessian-classification': {
  h=240;s='';
  // Direct honest drawings:
  // bowl contours circles
  for(let k=1;k<=3;k++)s+=`<circle cx="150" cy="110" r="${26*k}" fill="none" stroke="${accent}" stroke-width="1.6"/>`;
  s+=dot(150,110,green,5)+t(150,215,'D>0, fxx>0: bowl',13,'middle',green);
  // saddle contour x^2-y^2 = c hyperbolas + axes
  s+=line(255,35,255,185,'stroke-dasharray="4 3"')+line(175,110,335,110,'stroke-dasharray="4 3"');
  // hyperbola branches x^2-y^2=const (scaled), computed point by point
  [0.5,-0.5].forEach(cst=>{for(const sgn of [1,-1]){let path='';for(let k=0;k<=60;k++){const yy=-70+k*(140/60);const xx2=900*(cst+yy*yy/900);if(xx2<0)continue;const xx=sgn*Math.sqrt(xx2);path+=(path?'L':'M')+(255+xx/2.2).toFixed(1)+','+(110-yy/1.4).toFixed(1)+' ';}s+=`<path d="${path}" fill="none" stroke="${warm}" stroke-width="1.6"/>`;}});
  s+=dot(255,110,red,5)+t(255,215,'D<0: saddle x²−y²',13,'middle',warm);
  for(let k=1;k<=3;k++)s+=`<circle cx="470" cy="110" r="${26*k}" fill="none" stroke="${red}" stroke-width="1.6"/>`;
  s+=dot(470,110,green,5)+t(470,215,'D>0, fxx<0: dome',13,'middle',red);
  s+=t(320,30,'quadratic models near a critical point',14);
  break;
 }
 case 'lagrange-tangent': {
  const p=plot({xmin:-0.6,xmax:1.8,ymin:-0.4,ymax:1.8,equal:true,w:380,left:90});
  s=p.s;
  [0.4,0.71,1.2,1.6].forEach(R=>{let path='';for(let i=0;i<=120;i++){const th=i/120*2*Math.PI;const px=p.x(R*Math.cos(th)),py=p.y(R*Math.sin(th));path+=(i?'L':'M')+px.toFixed(1)+','+py.toFixed(1)+' ';}s+=p.g(`<path d="${path}Z" fill="none" stroke="${R===0.71?warm:accent}" stroke-width="${R===0.71?2.4:1.3}"/>`);});
  s+=p.seg(-0.3,1.3,1.6,-0.6,'',red,2.2);
  s+=p.dot(0.5,0.5,green,5)+p.label(0.68,0.62,'(1/2,1/2)',12,'start',green)+p.label(1.45,0.25,'x+y=1',12,'start',red);
  break;
 }
 case 'double-integral-region': {
  const p=plot({xmin:0,xmax:1.3,ymin:0,ymax:1.3,equal:true,w:320,left:80});
  s=p.s+p.seg(0,0,1,0,'',ink,1.6)+p.seg(1,0,1,1,'',ink,1.6)+p.seg(0,0,1,1,'',accent,2.2);
  s+=p.area(x=>x,0,1,blue,0.4)+p.label(0.62,0.32,'T',14,'middle',accent)+p.label(0.55,1.2,'0≤y≤x≤1',13);
  break;
 }
 case 'iterated-volume': {
  h=240;s='';
  const p1=plot({left:25,top:25,w:260,h:160,xmin:0,xmax:1,ymin:0,ymax:7,grid:false,axes:false});
  s+=p1.s+p1.seg(0,0,1,0,'',ink,1.6);
  // bar heights proportional to inner integral 2x+4 at slice centres
  for(const xa of [0.125,0.375,0.625,0.875]){const hh=2*xa+4;s+=p1.g(`<rect x="${p1.x(xa-0.11).toFixed(1)}" y="${p1.y(hh).toFixed(1)}" width="${(p1.x(xa+0.11)-p1.x(xa-0.11)).toFixed(1)}" height="${(p1.y(0)-p1.y(hh)).toFixed(1)}" fill="${blue}" fill-opacity=".6" stroke="${accent}"/>`);}
  s+=t(155,215,'integrate y first: 2x+4',13);
  const p2=plot({left:345,top:25,w:260,h:160,xmin:0,xmax:2,ymin:0,ymax:5,grid:false,axes:false});
  s+=p2.s+p2.seg(0,0,2,0,'',ink,1.6);
  for(const ya of [0.25,0.75,1.25,1.75]){const hh=0.5+2*ya;s+=p2.g(`<rect x="${p2.x(ya-0.22).toFixed(1)}" y="${p2.y(hh).toFixed(1)}" width="${(p2.x(ya+0.22)-p2.x(ya-0.22)).toFixed(1)}" height="${(p2.y(0)-p2.y(hh)).toFixed(1)}" fill="${blue}" fill-opacity=".6" stroke="${warm}"/>`);}
  s+=t(475,215,'integrate x first: ½+2y',13);
  s+=t(320,30,'two slicings, volume 5',14);
  break;
 }
 case 'polar-jacobian': {
  h=250;s='';
  const cx=320,cy=125;
  s+=`<circle cx="${cx}" cy="${cy}" r="95" fill="none" stroke="${accent}" stroke-width="1.5"/>`;
  // annular polar cells at r=1 (42px) and r=2 (84px), same dr=10px and same angular width 0.55
  [42,84].forEach((R,i)=>{const drp=10,th0=-0.5,th1=th0+0.55,col=i?warm:red;const pt=(rr,th)=>[cx+rr*Math.cos(th),cy-rr*Math.sin(th)];const [ox0,oy0]=pt(R+drp,th0),[ox1,oy1]=pt(R+drp,th1),[ix1,iy1]=pt(R,th1),[ix0,iy0]=pt(R,th0);s+=`<path d="M${ox0.toFixed(1)} ${oy0.toFixed(1)} A${R+drp} ${R+drp} 0 0 1 ${ox1.toFixed(1)} ${oy1.toFixed(1)} L${ix1.toFixed(1)} ${iy1.toFixed(1)} A${R} ${R} 0 0 0 ${ix0.toFixed(1)} ${iy0.toFixed(1)} Z" fill="${col}" fill-opacity=".35" stroke="${col}" stroke-width="2"/>`;s+=line(ix0,iy0,ox0,oy0,`stroke="${col}" stroke-width="1.6"`)+line(ix1,iy1,ox1,oy1,`stroke="${col}" stroke-width="1.6"`);});
  s+=dot(cx,cy,ink,4)+t(cx,cy+22,'origin',12);
  s+=t(180,60,'r=1 cell area ≈ dr dθ',13,'middle',red)+t(500,150,'r=2 cell: twice area',13,'middle',warm)+t(320,235,'dA = r dr dθ',15,'middle',accent);
  break;
 }
 case 'spherical-cell': {
  h=240;s='';
  // schematic sphere with latitude band phi=60deg
  s+=`<circle cx="300" cy="120" r="85" fill="${pale}" stroke="${accent}" stroke-width="2"/>`;
  s+=`<ellipse cx="300" cy="120" rx="85" ry="28" fill="none" stroke="${accent}" stroke-width="1.2"/>`;
  const ylat=120-85*Math.cos(60*Math.PI/180); // phi from +z: z=rho cos phi; screen y up = +z, so latitude y = cy - R cos phi
  const rlat=85*Math.sin(60*Math.PI/180);
  s+=`<ellipse cx="300" cy="${ylat.toFixed(1)}" rx="${rlat.toFixed(1)}" ry="${(rlat*0.33).toFixed(1)}" fill="none" stroke="${warm}" stroke-width="2.4"/>`;
  {const P3=(ph,th)=>{const sx=300+85*Math.sin(ph)*Math.cos(th),sy=120-85*Math.cos(ph)+24*Math.sin(ph)*Math.sin(th);return sx.toFixed(1)+','+sy.toFixed(1);};let d='';const segm=(a,b,n,fn)=>{for(let i=0;i<=n;i++){d+=(d?'L':'M')+fn(a+(b-a)*i/n)+' ';}};segm(15,55,10,th=>P3(50*Math.PI/180,th*Math.PI/180));segm(50,70,10,ph=>P3(ph*Math.PI/180,55*Math.PI/180));segm(55,15,10,th=>P3(70*Math.PI/180,th*Math.PI/180));segm(70,50,10,ph=>P3(ph*Math.PI/180,15*Math.PI/180));s+=`<path d="${d}Z" fill="${warm}" fill-opacity=".45" stroke="${warm}" stroke-width="2"/>`;}
  s+=line(300,205,300,35,'stroke-dasharray="4 3"')+t(195,58,'+z, φ=0',12,'start');
  s+=t(300,225,'φ=60° latitude: radius ρ sinφ',13,'middle',warm)+t(300,25,'spherical cell volume ≈ ρ² sinφ ΔρΔφΔθ',14);
  break;
 }
 case 'work-line-integral': {
  const p=plot({xmin:-0.3,xmax:1.6,ymin:-0.3,ymax:1.5,equal:true,w:380,left:85});
  s=p.s;
  s+=arrow(p.x(0),p.y(0),p.x(0),p.y(0.45),accent,1.8)+arrow(p.x(0.5),p.y(0),p.x(0.5),p.y(0.45),accent,1.8)+arrow(p.x(1),p.y(0),p.x(1),p.y(0.45),accent,1.8);
  s+=p.seg(0,0,1,1,'',warm,2.4)+p.seg(0,0,1,0,'',green,2.2)+p.seg(1,0,1,1,'',green,2.2);
  s+=p.label(0.62,1.15,'direct path',12,'middle',warm)+p.label(0.45,0.32,'two-leg path',11,'middle',green)+p.label(0.2,0.62,'F=(0,1)',12,'start',accent);
  break;
 }
 case 'rotation-field': {
  const p=plot({xmin:-2.2,xmax:2.2,ymin:-2.2,ymax:2.2,equal:true,w:320,left:70});
  s=p.s;
  for(let gx=-2;gx<=2;gx++)for(let gy=-2;gy<=2;gy++){const vx=-gy,vy=gx;const n=Math.hypot(vx,vy);if(n<0.1)continue;s+=arrow(p.x(gx),p.y(gy),p.x(gx+vx/n*0.45),p.y(gy+vy/n*0.45),accent,1.7);}
  let path='';for(let i=0;i<=100;i++){const th=i/100*2*Math.PI;path+=(i?'L':'M')+p.x(Math.cos(th)).toFixed(1)+','+p.y(Math.sin(th)).toFixed(1)+' ';}
  s+=p.g(`<path d="${path}Z" fill="none" stroke="${warm}" stroke-width="2"/>`)+p.label(1.35,1.35,'unit circle: ∮=2π',12,'start',warm);
  break;
 }
 case 'green-theorem': {
  const p=plot({xmin:-1.4,xmax:1.4,ymin:-1.4,ymax:1.4,equal:true,w:320,left:90});
  s=p.s;
  let path='';for(let i=0;i<=120;i++){const th=i/120*2*Math.PI;path+=(i?'L':'M')+p.x(Math.cos(th)).toFixed(1)+','+p.y(Math.sin(th)).toFixed(1)+' ';}
  s+=p.g(`<path d="${path}Z" fill="${blue}" fill-opacity=".3" stroke="${accent}" stroke-width="2.2"/>`);
  // arrowheads CCW
  s+=arrow(p.x(1),p.y(0),p.x(0.94),p.y(0.32),red,2.2)+arrow(p.x(0),p.y(1),p.x(-0.32),p.y(0.94),red,2.2);
  s+=p.label(0,-1.25,'C counterclockwise: D on left',13)+p.label(0,0,'D',16,'middle',accent);
  break;
 }
 case 'circulation-hole': {
  const p=plot({xmin:-1.4,xmax:1.4,ymin:-1.4,ymax:1.4,equal:true,w:320,left:90});
  s=p.s;
  for(let k=0;k<8;k++){const th=k*Math.PI/4;const vx=-Math.sin(th),vy=Math.cos(th);s+=arrow(p.x(Math.cos(th)),p.y(Math.sin(th)),p.x(Math.cos(th)+vx*0.3),p.y(Math.sin(th)+vy*0.3),accent,2);}
  s+=`<circle cx="${p.x(0)}" cy="${p.y(0)}" r="7" fill="white" stroke="${red}" stroke-width="2"/>`;
  s+=p.label(0.2,-0.2,'hole',12,'start',red)+p.label(0,-1.25,'∮ F·dr = 2π ≠ 0',13);
  break;
 }
 case 'flux-surface': {
  const p=plot({xmin:-1.2,xmax:1.2,ymin:0,ymax:3.2,w:460,h:180,left:70});
  s=p.s+p.curve(x=>x*x,{from:-1,to:1,color:accent,width:2.4})+p.seg(-1,0,1,0,'',warm,2.2)+arrow(p.x(0.5),p.y(0.25),p.x(0.12),p.y(0.62),red,2)+p.label(0.02,0.78,'upward n',11,'start',red);
  s+=p.label(0.55,1.9,'z=x² (section)',12,'middle',accent)+p.label(0, -0.35,'projection: flux = π (disk)',12,'middle',warm);
  break;
 }
 case 'divergence-ball': {
  h=240;s='';
  const cx=320,cy=115;
  s+=`<circle cx="${cx}" cy="${cy}" r="80" fill="${pale}" stroke="${accent}" stroke-width="2"/>`;
  for(let k=0;k<8;k++){const th=k*Math.PI/4+0.2;const x0=cx+55*Math.cos(th),y0=cy-55*Math.sin(th),x1=cx+102*Math.cos(th),y1=cy-102*Math.sin(th);s+=arrow(x0,y0,x1,y1,warm,2);}
  s+=t(320,225,'F·n = R on |x|=R: flux 4πR³',14)+t(320,28,'uniform source ∇·F=3',14,'middle',accent);
  break;
 }
 case 'stokes-orientation': {
  h=240;s='';
  s+=`<ellipse cx="320" cy="125" rx="180" ry="80" fill="${blue}" fill-opacity=".35" stroke="${accent}" stroke-width="2"/>`;
  s+=arrow(500,125,470,80,red,2.4)+arrow(320,45,260,55,red,2.4)+arrow(140,125,170,170,red,2.4);
  s+=arrow(320,125,320,55,green,3);
  s+=t(320,225,'fingers curl with C, thumb = n',14)+t(370,70,'n',14,'start',green)+t(320,30,'right-hand rule',14);
  break;
 }
 case 'hemisphere-param': {
  h=240;s='';
  const cx=320,cy=130,R=85;
  s+=`<path d="M${cx-R} ${cy} A${R} ${R} 0 0 1 ${cx+R} ${cy}" fill="${pale}" fill-opacity=".6" stroke="${accent}" stroke-width="2"/>`;
  s+=`<ellipse cx="${cx}" cy="${cy}" rx="${R}" ry="${(R*0.32).toFixed(1)}" fill="none" stroke="${accent}" stroke-width="1.6"/>`;
  for(let k=1;k<=3;k++){const phi=k*Math.PI/8;const y=cy-R*Math.cos(phi),r=R*Math.sin(phi);s+=`<ellipse cx="${cx}" cy="${y.toFixed(1)}" rx="${r.toFixed(1)}" ry="${(r*0.32).toFixed(1)}" fill="none" stroke="${warm}" stroke-width="1.3"/>`;}
  for(let k=0;k<6;k++){const th=k*Math.PI/3;let d='';for(let i=0;i<=30;i++){const ph=(Math.PI/2)*i/30;d+=(i?'L':'M')+(cx+R*Math.sin(ph)*Math.cos(th)).toFixed(1)+','+(cy-R*Math.cos(ph)+0.32*R*Math.sin(ph)*Math.sin(th)).toFixed(1)+' ';}s+=`<path d="${d}" fill="none" stroke="${accent}" stroke-width="1.1" opacity=".7"/>`;}
  s+=dot(cx,cy-R,warm,5)+t(cx-115,cy-R+4,'pole φ=0',12,'start',warm)+t(320,225,'‖rφ×rθ‖=sinφ',13);
  break;
 }
 case 'direction-field-logistic': {
  const p=plot({xmin:0,xmax:5,ymin:-1,ymax:2.6,w:480,h:190,left:65});
  s=p.s;
  for(let gx=0.2;gx<=4.9;gx+=0.5)for(let gy=-0.8;gy<=2.4;gy+=0.4){const sl=gy*(1-gy);const dy=Math.max(-0.18,Math.min(0.18,sl*0.12));s+=p.seg(gx-0.13,gy-dy,gx+0.13,gy+dy,'',accent,1.2);}
  s+=p.hline(0,'stroke="#a85d50" stroke-width="1.6"')+p.hline(1,'stroke="#a85d50" stroke-width="1.6"');
  const sol=(y0,t)=>{const C=(1-y0)/y0;return 1/(1+C*Math.exp(-t));};
  [0.5,2].forEach(y0=>{s+=p.curve(t=>sol(y0,t),{from:0,to:4.9,color:warm,width:2});});
  {let d='';for(let i=0;i<=60;i++){const tt=0.95*i/60;d+=(i?'L':'M')+p.x(tt).toFixed(1)+','+p.y(sol(-0.5,tt)).toFixed(1)+' ';}s+=p.g(`<path d="${d}" fill="none" stroke="${warm}" stroke-width="2"/>`);}
  s+=p.label(4.35,1.68,'y=1 equilibrium',12,'middle',red)+p.label(4.35,-0.55,'y=0 equilibrium',12,'middle',red);
  break;
 }
 case 'decay-equilibrium': {
  const p=plot({xmin:-0.3,xmax:3.2,ymin:-1,ymax:11,w:480,h:190,left:65});
  s=p.s;
  for(let gx=0.2;gx<=3;gx+=0.45)for(let gy=0;gy<=10;gy+=1.4){const sl=-2*gy+4;const dy=Math.max(-0.35,Math.min(0.35,sl*0.06));s+=p.seg(gx-0.14,gy-dy,gx+0.14,gy+dy,'',accent,1.2);}
  s+=p.hline(2,'stroke="#a85d50" stroke-width="1.8"');
  s+=p.curve(t=>2+8*Math.exp(-2*t),{from:0,to:3.1,color:warm,width:2.2})+p.curve(t=>2-2*Math.exp(-2*t),{from:0,to:3.1,color:green,width:2.2});
  s+=p.label(1.8,2.45,'y=2',12,'middle',red)+p.label(0.7,7.5,'y(0)=10',12,'middle',warm);
  break;
 }
 case 'second-order-cases': {
  h=250;s='';
  const p=plot({left:25,top:25,w:180,h:160,xmin:0,xmax:4,ymin:-0.4,ymax:1.4,grid:false});
  s+=p.s+p.curve(t=>2*Math.exp(-t)-Math.exp(-2*t),{color:accent})+t(115,215,'distinct roots',13);
  const q=plot({left:230,top:25,w:180,h:160,xmin:0,xmax:4,ymin:-0.4,ymax:1.4,grid:false});
  s+=q.s+q.curve(t=>(1+t)*Math.exp(-t),{color:warm})+t(320,215,'repeated root',13);
  const r=plot({left:435,top:25,w:180,h:160,xmin:0,xmax:4,ymin:-1,ymax:1.4,grid:false});
  s+=r.s+r.curve(t=>Math.exp(-t)*(Math.cos(2*t)+0.5*Math.sin(2*t)),{color:green})+t(525,215,'complex roots',13);
  break;
 }
 case 'resonance-growth': {
  const p=plot({xmin:0,xmax:12.6,ymin:-7,ymax:7,w:500,h:185,left:65});
  s=p.s+p.curve(t=>Math.sin(t)-t/2*Math.cos(t),{color:accent,width:2.2})+p.curve(t=>t/2,{color:warm,dash:'5 4',width:1.6,from:0,to:12.6})+p.curve(t=>-t/2,{color:warm,dash:'5 4',width:1.6,from:0,to:12.6});
  s+=p.label(6,5.2,'envelope ±t/2',12,'middle',warm)+p.label(6,2.8,'y=sin t − (t/2)cos t',12,'middle',accent);
  break;
 }
 case 'phase-portraits': {
  h=260;s='';
  const mk=(ox,oy,draw)=>{let out='';const X=v=>ox+v*52,Y=v=>oy-v*52;out+=line(X(-1.6),Y(0),X(1.6),Y(0),'opacity=".6"')+line(X(0),Y(-1.6),X(0),Y(1.6),'opacity=".6"');out+=draw(X,Y);return out;};
  // saddle lambda 2,-1: hyperbolas xy=const? trajectories y=C/x^{1/2}: draw branches
  s+=mk(110,125,(X,Y)=>{let o='';[0.4,-0.4,1.1,-1.1].forEach(C=>{for(const sgn of [1,-1]){let d='';for(let i=0;i<=40;i++){const xx=sgn*(0.25+i*0.03);const yy=C/Math.sqrt(Math.abs(xx));if(Math.abs(yy)>1.7)continue;d+=(d?'L':'M')+X(xx).toFixed(1)+','+Y(yy).toFixed(1)+' ';}o+=`<path d="${d}" fill="none" stroke="${accent}" stroke-width="1.7"/>`;}});return o;});
  s+=t(110,225,'saddle (2,−1)',13);
  // stable node -1,-2: trajectories y=Cx^2 (tangent to slow x-axis at origin), plus axes from mk()
  s+=mk(300,125,(X,Y)=>{let o='';for(const C of [0.35,0.8,-0.35,-0.8]){for(const sgn of [1,-1]){let d='';for(let i=0;i<=40;i++){const xx=sgn*(0.04+i*0.037);const yy=C*xx*xx;if(Math.abs(yy)>1.55)break;d+=(i?'L':'M')+X(xx).toFixed(1)+','+Y(yy).toFixed(1)+' ';}o+=`<path d="${d}" fill="none" stroke="${green}" stroke-width="1.6"/>`;}}return o;});
  s+=t(300,225,'stable node',13);
  // unstable spiral
  s+=mk(490,125,(X,Y)=>{let o='';for(let ph=0;ph<2*Math.PI*2.2;ph+=0.15){const rr=0.15+0.28*ph/(2*Math.PI);const xx=rr*Math.cos(ph),yy=rr*Math.sin(ph);o+=(o?'L':'M')+X(xx).toFixed(1)+','+Y(yy).toFixed(1)+' ';}return `<path d="${o}" fill="none" stroke="${warm}" stroke-width="1.8"/>`;});
  s+=t(490,225,'unstable spiral',13);
  // centre as caption-only? add small centre bottom? keep three + text
  s+=t(320,35,'eigenvalue portraits (centre: §15.1 circles)',13);
  break;
 }
 case 'centre-vs-spiral': {
  h=250;s='';
  const p=plot({left:30,top:30,w:250,h:170,xmin:-1.4,xmax:1.4,ymin:-1.4,ymax:1.4,equal:true,grid:false});
  s+=p.s;
  [0.5,0.9,1.25].forEach(R=>{let d='';for(let i=0;i<=90;i++){const th=i/90*2*Math.PI;d+=(i?'L':'M')+p.x(R*Math.cos(th)).toFixed(1)+','+p.y(R*Math.sin(th)).toFixed(1)+' ';}s+=p.g(`<path d="${d}Z" fill="none" stroke="${accent}" stroke-width="1.8"/>`);});
  s+=t(155,225,'centre: r constant',13);
  const q=plot({left:350,top:30,w:250,h:170,xmin:-1.6,xmax:1.6,ymin:-1.6,ymax:1.6,equal:true,grid:false});
  s+=q.s;
  {let r=0.45,th=0,d='';for(let i=0;i<600&&r<1.9;i++){d+=(i?'L':'M')+q.x(r*Math.cos(th)).toFixed(1)+','+q.y(r*Math.sin(th)).toFixed(1)+' ';const dt=0.01;r+=r*r*r*dt;th+=dt;}s+=q.g(`<path d="${d}" fill="none" stroke="${warm}" stroke-width="1.9"/>`);}
  s+=t(475,225,'spirals out: dr/dt=r³',13);
  break;
 }
 case 'euler-stability': {
  const p=plot({xmin:0,xmax:5.2,ymin:-2.2,ymax:2.6,w:500,h:190,left:65});
  s=p.s+p.curve(t=>Math.exp(-t),{from:0,to:5.1,color:green,width:2.4});
  // Euler h=0.5 points (factor 0.5) at t=0,0.5,...,2
  let y=1;const pts=[[0,1]];
  for(let i=0;i<4;i++){y*=0.5;pts.push([(i+1)*0.5,y]);}
  s+=pts.map(([a,b])=>p.dot(a,b,accent,4)).join('')+p.seg(0,1,2,0.0625,'',accent,1.2);
  // Euler h=2.5 iterates at their true times t=0,2.5,5 (factor -1.5: 1,-1.5,2.25)
  s+=p.seg(0,1,2.5,-1.5,'',red,1.8)+p.seg(2.5,-1.5,5,2.25,'',red,1.8);
  s+=p.dot(2.5,-1.5,red,4.5)+p.dot(5,2.25,red,4.5);
  s+=p.label(3.2,0.9,'exact e⁻ᵗ',12,'middle',green)+p.label(1.1,0.45,'h=0.5',12,'middle',accent)+p.label(3.6,-1.7,'h=2.5 (1, −1.5, 2.25)',12,'middle',red);
  break;
 }
 case 'rk4-steps': {
  const p=plot({xmin:0,xmax:2,ymin:0,ymax:1.15,w:480,h:190,left:65});
  s=p.s+p.curve(t=>Math.exp(-t),{from:0,to:2,color:green,width:2.4});
  // Euler h=0.5 points
  s+=p.dot(0,1,accent,4)+p.dot(0.5,0.5,accent,4)+p.dot(1,0.25,accent,4)+p.dot(1.5,0.125,accent,4)+p.dot(2,0.0625,accent,4);
  s+=p.seg(0,1,0.5,0.5,'',accent,1.6)+p.seg(0.5,0.5,1,0.25,'',accent,1.6);
  // RK4 steps computed
  let y=1;const rk=[[0,1]];for(let i=0;i<4;i++){const h=0.5;const k1=-y,k2=-(y+h*k1/2),k3=-(y+h*k2/2),k4=-(y+h*k3);y=y+h*(k1+2*k2+2*k3+k4)/6;rk.push([(i+1)*h,y]);}
  rk.forEach(([a,b])=>{s+=p.dot(a,b,warm,4.5);});
  s+=p.label(1.05,0.62,'Euler squares→dots',12,'middle',accent)+p.label(1.35,0.95,'RK4 circles',12,'middle',warm);
  break;
 }
 default: {
  s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/><text x="320" y="130" text-anchor="middle" font-size="16">Missing figure ${esc(id)}</text>`;h=240;
 }
 }
 return wrap(id,h,s);
}

export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Level curves, a surface and an integral curve">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <ellipse cx="200" cy="150" rx="130" ry="85" fill="none" stroke="#487e94" stroke-width="2"/>
 <ellipse cx="200" cy="150" rx="85" ry="55" fill="none" stroke="#487e94" stroke-width="1.5"/>
 <ellipse cx="200" cy="150" rx="42" ry="27" fill="none" stroke="#a85d50" stroke-width="1.5"/>
 <circle cx="200" cy="150" r="6" fill="#a85d50"/>
 <path d="M430 240 C 380 160, 500 190, 470 110 C 455 70, 520 60, 540 80" fill="none" stroke="#d9a441" stroke-width="2.5"/>
 <circle cx="430" cy="240" r="5" fill="#234654"/><circle cx="540" cy="80" r="5" fill="#5d8a6b"/>
 <text x="90" y="280" font-family="Arial,sans-serif" font-size="14" fill="#566570">several variables</text>
 <text x="430" y="40" font-family="Arial,sans-serif" font-size="14" fill="#566570">differential equations</text>
 <text x="320" y="40" font-family="Arial,sans-serif" font-size="14" fill="#487e94" text-anchor="middle"></text>
 </svg>`;
}
