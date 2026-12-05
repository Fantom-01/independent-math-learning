// Original explanatory SVG diagrams. Coordinates derive from the printed examples.
const ink='#234654',accent='#487e94',pale='#edf3f5',blue='#cbdfe8';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;');
const t=(x,y,s,size=15,anchor='middle')=>`<text x="${x}" y="${y}" fill="${ink}" font-size="${size}" text-anchor="${anchor}">${esc(s)}</text>`;
const line=(x,y,a,b,extra='')=>`<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const rect=(x,y,w,h,fill=pale)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4" fill="${fill}" stroke="${ink}"/>`;
function arrow(x,y,a,b,color=accent){
 const theta=Math.atan2(b-y,a-x),r=8;
 return `<path d="M${x},${y} L${a},${b} M${a-r*Math.cos(theta-.45)},${b-r*Math.sin(theta-.45)} L${a},${b} L${a-r*Math.cos(theta+.45)},${b-r*Math.sin(theta+.45)}" fill="none" stroke="${color}" stroke-width="2.3"/>`;
}
const dot=(x,y)=>`<circle cx="${x}" cy="${y}" r="4" fill="${accent}"/>`;
const wrap=(id,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-',' '))}</title>${s}</svg>`;
function plot({left=60,top=20,w=500,h=190,xmin=-1,xmax=6,ymin=-1,ymax=5,ticks=true,equal=true,xLabel='x',yLabel='y'}={}){
 if(equal){
  const scale=Math.min(w/(xmax-xmin),h/(ymax-ymin)),nw=scale*(xmax-xmin),nh=scale*(ymax-ymin);
  left+=(w-nw)/2;top+=(h-nh)/2;w=nw;h=nh;
 }
 const x=v=>left+(v-xmin)*w/(xmax-xmin),y=v=>top+h-(v-ymin)*h/(ymax-ymin);
 let s='';
 if(ticks){
  for(let i=Math.ceil(xmin);i<=xmax;i++)s+=line(x(i),top,x(i),top+h,'opacity=".10"')+(i!==0?t(x(i),y(0)+17,i,11):'');
  for(let j=Math.ceil(ymin);j<=ymax;j++)s+=line(left,y(j),left+w,y(j),'opacity=".10"')+(j!==0?t(x(0)-9,y(j)+4,j,11,'end'):'');
 }
 s+=arrow(left,y(0),left+w+8,y(0),ink)+arrow(x(0),top+h,x(0),top-5,ink)+t(left+w+18,y(0)+5,xLabel,13)+t(x(0)-12,top-3,yLabel,13);
 return {x,y,s,vec:(a,b,c,d,color)=>arrow(x(a),y(b),x(c),y(d),color),seg:(a,b,c,d,extra)=>line(x(a),y(b),x(c),y(d),extra),label:(a,b,z,size=15)=>t(x(a),y(b),z,size),dot:(a,b)=>dot(x(a),y(b))};
}
function poly(p,pts,fill=blue){return `<polygon points="${pts.map(([a,b])=>`${p.x(a)},${p.y(b)}`).join(' ')}" fill="${fill}" fill-opacity=".55" stroke="${accent}" stroke-width="2"/>`;}
function param(p,fn,color=accent){
 const pts=Array.from({length:181},(_,i)=>fn(2*Math.PI*i/180)).map(([a,b])=>`${p.x(a)},${p.y(b)}`);
 return `<polyline points="${pts.join(' ')}" fill="none" stroke="${color}" stroke-width="2"/>`;
}
export function figure(id){
 let s='',h=250;
 switch(id){
 case 'vector-displacement': {
  const p=plot({xmin:-1,xmax:6,ymin:-1,ymax:5});
  s=p.s+p.vec(0,0,3,2)+p.vec(1,2,4,4)+p.dot(1,2)+p.label(2.1,.4,'(3,2)')+p.label(2.7,4.35,'same (3,2)')+p.label(1,1.45,'start (1,2)',12);break;
 }
 case 'vector-addition': {
  const p=plot({xmin:-1,xmax:6,ymin:-2,ymax:4});
  s=p.s+p.vec(0,0,2,-1)+p.vec(2,-1,5,3)+p.vec(0,0,5,3,ink)+p.label(1,-1.6,'u = (2,−1)',13)+p.label(4.6,.5,'v = (3,4)',13)+p.label(2.5,2.6,'u + v = (5,3)',14);break;
 }
 case 'dot-signs': {
  s=[['positive',1],['zero',0],['negative',-1]].map(([name,k],i)=>{
   const ox=100+215*i,oy=150;
   return arrow(ox-50,oy,ox+65,oy,ink)+arrow(ox,oy,ox+50*k,oy-80)+t(ox,200,name)+t(ox,225,k===0?'u · v = 0':k>0?'u · v > 0':'u · v < 0',14);
  }).join('');break;
 }
 case 'projection-line': {
  const p=plot({xmin:-.5,xmax:4,ymin:-.5,ymax:4,w:330,left:80});
  s=p.s+p.seg(0,0,3.8,3.8)+p.vec(0,0,2,2)+p.vec(0,0,3,1,ink)+p.vec(2,2,3,1)+p.dot(2,2)+t(500,65,'v = (3,1)')+t(500,100,'p = (2,2)')+t(500,135,'r = (1,−1)')+t(500,180,'r · (1,1) = 0',14);break;
 }
 case 'system-lines': {
  h=210;
  const panels=[
   [[-1,-1,1,1],[-1,1,1,-1]],
   [[-1,-.7,1,.3],[-1,.2,1,1.2]],
   [[-1,-1,1,1],[-1,-1,1,1]]
  ];
  s=panels.map((segments,i)=>{
   const p=plot({left:30+i*210,top:15,w:150,h:125,xmin:-1.4,xmax:1.4,ymin:-1.4,ymax:1.4,ticks:false});
   return p.s+segments.map((a,j)=>p.seg(...a,j?'stroke-dasharray="5 3"':'')).join('')+t(105+i*210,180,['one solution','no solution','infinitely many'][i],15);
  }).join('');break;
 }
 case 'column-combination': {
  const p=plot({xmin:-.5,xmax:6,ymin:-.5,ymax:6});
  s=p.s+p.vec(0,0,4,2)+p.vec(4,2,5,5)+p.vec(0,0,5,5,ink)+p.label(2.6,.6,'2(2,1)',14)+p.label(5.55,3.3,'(1,3)',13)+p.label(3.1,4.3,'target (5,5)',14);break;
 }
 case 'pivot-staircase': {
  const rows=[['1','0','2','0','3'],['0','1','−1','0','1'],['0','0','0','1','2']];
  s=t(320,25,'coefficient columns',16)+rows.map((row,i)=>row.map((v,j)=>rect(145+j*70,45+i*47,70,47,[0,1,3][i]===j?blue:'white')+t(180+j*70,75+i*47,v,18)).join('')).join('')+t(320,220,'pivot columns: 1, 2, 4     free columns: 3, 5',16);break;
 }
 case 'matrix-product': {
  h=210;
  s=rect(30,50,180,105)+rect(270,35,105,130)+rect(465,50,140,105)+
   rect(40,64,160,30,blue)+rect(288,45,30,110,blue)+
   t(120,30,'A: m × k',18)+t(322,22,'B: k × n',18)+t(535,30,'AB: m × n',18)+
   t(120,85,'row i:  aᵢ₁ … aᵢₖ',14)+t(120,132,'other rows',14)+
   t(302,76,'b₁ⱼ',14)+t(302,106,'⋮',18)+t(302,141,'bₖⱼ',14)+
   t(240,108,'×',25)+t(420,108,'=',25)+t(535,106,'Σ aᵢℓbℓⱼ',19)+t(320,197,'Pair k matching entries; sum their products.',16);break;
 }
 case 'shear-square': {
  const p=plot({xmin:-.4,xmax:2.6,ymin:-.3,ymax:1.6,w:400,left:75});
  s=p.s+poly(p,[[0,0],[1,0],[1,1],[0,1]],pale)+poly(p,[[0,0],[1,0],[2,1],[1,1]])+p.vec(0,0,1,0)+p.vec(0,0,1,1)+t(550,75,'(x,y)')+t(550,110,'↓ shear')+t(550,145,'(x+y,y)');break;
 }
 case 'rotation-projection': {
  h=230;
  s=[0,1].map(i=>{
   const p=plot({left:40+i*320,top:20,w:225,h:150,xmin:-2,xmax:3,ymin:-1,ymax:3,ticks:false});
   return p.s+p.vec(0,0,2,1,ink)+p.vec(0,0,i?2:-1,i?0:2)+t(150+i*320,208,i?'projection → (2,0)':'quarter-turn → (−1,2)',15);
  }).join('');break;
 }
 case 'rank-collapse': {
  h=205;s=poly({x:a=>45+a*90,y:b=>150-b*80},[[0,0],[1,0],[1.5,1],[.5,1]])+t(115,190,'two output directions',15)+arrow(225,95,395,95)+t(310,68,'collapse',16)+line(445,125,600,65)+dot(485,110)+dot(550,84)+t(520,190,'one output direction',15);break;
 }
 case 'subspace-affine': {
  const p=plot({xmin:-2,xmax:3,ymin:-2,ymax:4});
  s=p.s+p.seg(-1.7,-1.7,2.8,2.8)+p.seg(-2,-.5,2.5,4,'stroke-dasharray="6 4"')+p.dot(0,0)+t(480,60,'y = x + 1.5',14)+t(470,195,'y = x',14);break;
 }
 case 'basis-directions': {
  h=230;s=[0,1].map(i=>{
   const p=plot({left:40+i*320,top:20,w:230,h:150,xmin:-.5,xmax:3,ymin:-.5,ymax:3,ticks:false});
   return p.s+p.vec(0,0,2,1)+p.vec(0,0,i?1:0.5,i?.5:2)+t(155+i*320,210,i?'parallel: redundant':'independent directions',15);
  }).join('');break;
 }
 case 'basis-coordinates': {
  const p=plot({xmin:-.5,xmax:6,ymin:-.5,ymax:5});
  s=p.s+p.vec(0,0,3,0)+p.vec(3,0,5,4)+p.vec(0,0,5,4,ink)+p.label(1.7,-.2,'3b₁',13)+p.label(4.9,1.5,'2b₂',13)+p.label(2.6,3.4,'v = (5,4)',14);break;
 }
 case 'rank-nullity': {
  h=190;s=Array.from({length:5},(_,i)=>rect(40+i*115,40,100,65,i<2?pale:blue)+t(90+i*115,80,i<2?`k${i+1}`:`v${i-1}`,20)).join('')+t(150,140,'2 kernel directions',16)+t(435,140,'3 independent image directions',16)+t(320,178,'input dimension 5 = nullity 2 + rank 3',17);break;
 }
 case 'four-spaces': {
  h=195;s=t(160,27,'input space R³',18)+t(485,27,'output space R²',18)+
   rect(40,50,160,65,blue)+rect(200,50,80,65,pale)+
   t(120,78,'row space',15)+t(120,101,'dimension 2',14)+t(240,78,'null',15)+t(240,101,'dim 1',14)+
   arrow(295,82,355,82)+rect(375,50,220,65,blue)+t(485,78,'column space',16)+t(485,101,'dimension 2',14)+
   t(160,153,'2 + 1 = 3',17)+t(485,153,'left null space: dimension 0',15)+t(320,187,'Dimension strips are schematic, not coordinate axes.',14);break;
 }
 case 'determinant-area': {
  const p=plot({xmin:-.5,xmax:4,ymin:-.5,ymax:4});
  s=p.s+poly(p,[[0,0],[2,0],[3,3],[1,3]])+p.vec(0,0,2,0)+p.vec(0,0,1,3)+p.label(1.6,1.5,'area = 6',20)+p.label(.6,3.55,'(1,3)',13)+p.label(2,-.2,'(2,0)',13);break;
 }
 case 'eigen-directions': {
  const p=plot({xmin:-1,xmax:4,ymin:-2,ymax:2});
  s=p.s+p.vec(0,0,1,0,ink)+p.vec(0,0,2,0)+p.vec(0,0,0,1,ink)+p.vec(0,0,0,-1)+p.label(2.6,.6,'e₁ → 2e₁',17)+p.label(2.5,-1.4,'e₂ → −e₂',17);break;
 }
 case 'mixing-decay': {
  const p=plot({xmin:0,xmax:6,ymin:0,ymax:1.1,ticks:false,equal:false,xLabel:'k',yLabel:'p₁'});
  s=p.s+p.seg(0,.6,6,.6,'stroke-dasharray="5 4"')+t(550,p.y(.6)-9,'limit 0.6',13);
  const vals=Array.from({length:7},(_,k)=>.6+.4*.5**k);
  s+=vals.slice(1).map((v,i)=>p.seg(i,vals[i],i+1,v)).join('')+vals.map((v,i)=>p.dot(i,v)+t(p.x(i),p.y(0)+18,i,12)).join('')+t(310,245,'update k; first-state proportion = 0.6 + 0.4(0.5)ᵏ',15);h=260;break;
 }
 case 'subspace-projection': {
  h=225;
  s=`<polygon points="90,160 350,190 520,90 260,60" fill="${blue}" fill-opacity=".6" stroke="${ink}"/>`+
   arrow(130,155,345,35,ink)+arrow(130,155,345,130)+arrow(345,130,345,35)+
   t(372,40,'v',19)+t(363,144,'p',19)+t(390,90,'residual',15)+t(240,188,'subspace W',16)+
   `<path d="M345,114 L359,116 L359,132" fill="none" stroke="${ink}"/>`+t(320,218,'schematic: v = p + residual',16);break;
 }
 case 'gram-schmidt': {
  const p=plot({xmin:-.5,xmax:1.8,ymin:-1,ymax:1.5,w:350,left:60});
  s=p.s+p.vec(0,0,1,1)+p.vec(0,0,1,0,ink)+p.vec(.5,.5,1,0)+p.vec(0,0,.5,-.5)+
   t(520,60,'a₂ = (1,0)')+t(520,98,'projection = (½,½)',14)+t(520,138,'residual = (½,−½)',14)+t(520,185,'then normalise',14);break;
 }
 case 'least-squares-residual': {
  const p=plot({xmin:-.5,xmax:4,ymin:-.5,ymax:4,w:350,left:65});
  s=p.s+p.seg(0,0,3.7,3.7)+p.vec(0,0,3,1,ink)+p.vec(0,0,2,2)+p.vec(2,2,3,1)+
   t(520,65,'target b')+t(520,105,'fit p = Ax̂')+t(520,145,'r = b − p')+t(520,190,'Aᵀr = 0');break;
 }
 case 'fitted-line': {
  const p=plot({xmin:-.5,xmax:2.7,ymin:-.3,ymax:3,left:75,w:470,xLabel:'t'});
  s=p.s+p.seg(-.3,7/6-.15,2.5,7/6+1.25)+
   [[0,1],[1,2],[2,2]].map(([a,b])=>p.seg(a,b,a,7/6+a/2,'stroke-dasharray="4 3"')+p.dot(a,b)).join('')+
   t(420,40,'fit: y = 7/6 + t/2',16);break;
 }
 case 'quadratic-ellipse': {
  const p=plot({xmin:-1.3,xmax:1.3,ymin:-1.3,ymax:1.3,left:200,w:240,h:210,ticks:false});
  const a=1/Math.sqrt(2),b=1/Math.sqrt(6);
  s=p.s+param(p,z=>[b*Math.cos(z)+a*Math.sin(z),b*Math.cos(z)-a*Math.sin(z)])+
   p.seg(-.85,-.85,.85,.85,'stroke-dasharray="4 4"')+p.seg(-.85,.85,.85,-.85,'stroke-dasharray="4 4"')+
   t(98,95,'λ = 1',17)+t(98,125,'radius 1',15)+t(535,95,'λ = 3',17)+t(535,125,'radius 1/√3',15);h=255;break;
 }
 case 'svd-circle': {
  h=235;const p=plot({left:30,top:30,w:175,h:160,xmin:-2.5,xmax:2.5,ymin:-2.5,ymax:2.5,ticks:false});
  const q=plot({left:365,top:30,w:235,h:160,xmin:-3.5,xmax:3.5,ymin:-2.5,ymax:2.5,ticks:false});
  s=p.s+param(p,z=>[Math.cos(z),Math.sin(z)])+arrow(235,110,330,110)+q.s+param(q,z=>[3*Math.cos(z),Math.sin(z)])+t(120,225,'unit circle',16)+t(485,225,'semiaxes 3 and 1',16);break;
 }
 case 'low-rank-pieces': {
  h=170;s=rect(25,30,150,95)+t(100,65,'A',19)+t(100,102,'diag(3,1)',18)+t(205,88,'=',26)+
   rect(240,30,155,95,blue)+t(317,65,'largest piece',15)+t(317,102,'diag(3,0)',18)+t(425,88,'+',26)+
   rect(460,30,155,95)+t(537,65,'smaller piece',15)+t(537,102,'diag(0,1)',18)+t(320,158,'Keep the first piece; discarded norm = 1.',16);break;
 }
 default:throw Error(`Unknown figure: ${id}`);
 }
 return wrap(id,h,s);
}
export function coverArt(){
 const p=plot({left:100,top:25,w:400,h:200,xmin:-.5,xmax:3,ymin:-.5,ymax:2.2,ticks:false});
 return wrap('cover-linear-algebra',270,p.s+poly(p,[[0,0],[1.7,0],[2.5,1.6],[.8,1.6]])+p.vec(0,0,1.7,0)+p.vec(0,0,.8,1.6)+t(320,262,'COMBINE  ·  TRANSFORM  ·  UNDERSTAND',14));
}
