// Original explanatory SVG diagrams for the real analysis volume.
// Coordinates computed from the functions named in each caption; diagrams illustrate, they do not prove.
const ink='#234654',accent='#487e94',pale='#edf3f5',blue='#cbdfe8',warm='#d9a441',green='#5d8a6b',red='#a85d50';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const t=(x,y,s,size=15,anchor='middle',fill=ink,weight='400')=>`<text x="${x}" y="${y}" fill="${fill}" font-size="${size}" font-weight="${weight}" text-anchor="${anchor}" font-family="Arial,sans-serif">${esc(s)}</text>`;
const line=(x,y,a,b,extra='')=>`<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const rect=(x,y,w,h,fill=pale,extra='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${fill}" stroke="${ink}" ${extra}/>`;
function arrow(x,y,a,b,color=accent,width=2){const th=Math.atan2(b-y,a-x),r=8;return `<path d="M${x},${y} L${a},${b} M${a-r*Math.cos(th-.45)},${b-r*Math.sin(th-.45)} L${a},${b} L${a-r*Math.cos(th+.45)},${b-r*Math.sin(th+.45)}" fill="none" stroke="${color}" stroke-width="${width}"/>`;}
const dot=(x,y,color=accent,r=4)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${color}"/>`;
const wrap=(id,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-',' '))}</title>${s}</svg>`;
let plotSeq=0;
function plot({left=62,top=22,w=500,h=195,xmin=-1,xmax=5,ymin=-1,ymax=5,equal=false,grid=true,axes=true,xLabel='x',yLabel='y'}={}){
 if(equal){const sc=Math.min(w/(xmax-xmin),h/(ymax-ymin)),nw=sc*(xmax-xmin),nh=sc*(ymax-ymin);left+=(w-nw)/2;top+=(h-nh)/2;w=nw;h=nh;}
 const x=v=>left+(v-xmin)*w/(xmax-xmin),y=v=>top+h-(v-ymin)*h/(ymax-ymin);const id=`p${++plotSeq}`;let s='';
 if(grid){const xs=Math.max(1,Math.round((xmax-xmin))),ys=Math.max(1,Math.round((ymax-ymin)));for(let i=0;i<=xs;i++){const v=xmin+(xmax-xmin)*i/xs;s+=line(x(v),top,x(v),top+h,'opacity=".09"');}for(let j=0;j<=ys;j++){const v=ymin+(ymax-ymin)*j/ys;s+=line(left,y(v),left+w,y(v),'opacity=".09"');}}
 s+=`<defs><clipPath id="clip-${id}"><rect x="${left}" y="${top}" width="${w}" height="${h}"/></clipPath></defs>`;
 if(axes){s+=arrow(left,y(0),left+w+9,y(0),ink)+arrow(x(0),top+h,x(0),top-6,ink);s+=t(left+w+18,y(0)+5,xLabel,13)+t(x(0)-12,top-4,yLabel,13);for(let v=Math.ceil(xmin);v<=xmax;v++){if(v!==0&&Math.abs(v)<=20)s+=t(x(v),y(0)+16,v,11);}for(let v=Math.ceil(ymin);v<=ymax;v++){if(v!==0&&Math.abs(v)<=20)s+=t(x(0)-8,y(v)+4,v,11,'end');}}
 const g=(inner,clipped=true)=>clipped?`<g clip-path="url(#clip-${id})">${inner}</g>`:inner;
 const curve=(fn,{color=accent,width=2.2,dash='',from=xmin,to=xmax,samples=420}={})=>{const pts=[];let path='',open=false;for(let i=0;i<=samples;i++){const a=from+(to-from)*i/samples,b=fn(a);if(!Number.isFinite(b)||b<ymin-3*(ymax-ymin)||b>ymax+3*(ymax-ymin)){open=false;continue;}const px=x(a),py=y(b);if(!open){path+=`M${px.toFixed(1)},${py.toFixed(1)}`;open=true;}else path+=`L${px.toFixed(1)},${py.toFixed(1)}`;}return g(`<path d="${path}" fill="none" stroke="${color}" stroke-width="${width}" ${dash?`stroke-dasharray="${dash}"`:''}/>`);};
 const seg=(a,b,c,d,extra='',color=ink,width=1.6)=>g(line(x(a),y(b),x(c),y(d),`stroke="${color}" stroke-width="${width}" ${extra}`));
 const tangent=(a,b,m,color=warm,len=1.6)=>seg(a-len,b-m*len,a+len,b+m*len,'',color,2.2);
 const area=(fn,a,b,fill=blue,opacity=.55,baseline=0)=>{const pts=[[a,baseline]];for(let i=0;i<=160;i++){const z=a+(b-a)*i/160;pts.push([z,fn(z)]);}pts.push([b,baseline]);return g(`<polygon points="${pts.map(([u,v])=>`${x(u).toFixed(1)},${y(v).toFixed(1)}`).join(' ')}" fill="${fill}" fill-opacity="${opacity}" stroke="none"/>`);};
 return {x,y,s,curve,seg,tangent,area,dot:(a,b,color=accent)=>dot(x(a),y(b),color),label:(a,b,z,size=15,anchor='middle',color=ink)=>t(x(a),y(b),z,size,anchor,color),vline:(a,extra='')=>g(line(x(a),top,x(a),top+h,extra)),hline:(b,extra='')=>g(line(left,y(b),left+w,y(b),extra)),g};
}
export function figure(id){
 let s='',h=250;
 switch(id){
 case 'sup-inf-interval':{
  h=225;s='';
  const X=v=>90+(v+0.5)*460/3;
  s+=line(60,110,600,110);
  s+=`<line x1="${X(0)}" y1="95" x2="${X(1)}" y2="95" stroke="${accent}" stroke-width="5"/><line x1="${X(0)}" y1="125" x2="${X(1)}" y2="125" stroke="${accent}" stroke-width="5"/>`;
  s+=`<circle cx="${X(0)}" cy="110" r="7" fill="white" stroke="${red}" stroke-width="2.5"/><circle cx="${X(1)}" cy="110" r="7" fill="white" stroke="${red}" stroke-width="2.5"/>`;
  s+=t(X(0),90,'0 = inf (0,1)',14,'middle',red)+t(X(1),90,'1 = sup (0,1)',14,'middle',red);
  s+=t(X(0.5),150,'(0,1): bounds not attained',14,'middle',accent);
  s+=t(320,195,'sup is the least upper bound; inf the greatest lower bound',14);break;}
 case 'nested-intervals':{
  const p=plot({xmin:0.8,xmax:2.2,ymin:-1.5,ymax:5,w:480,h:190,left:65});
  s=p.s+p.curve(x=>x*x-2)+p.hline(0,'stroke="#65737c"');
  const iv=[[1,2],[1,1.5],[1.25,1.5],[1.375,1.5]];
  iv.forEach(([a,b],i)=>{const yy=4.2-i*1.25;s+=p.seg(a,yy,b,yy,'',warm,3)+p.dot(a,yy,warm,3.5)+p.dot(b,yy,warm,3.5);});
  s+=p.dot(Math.SQRT2,0,green,5)+p.label(1.7,-1.1,'√2',12,'middle',green)+p.label(1.5,4.9,'lengths halve: 1, 1/2, 1/4, 1/8',12);break;}
 case 'quantifier-band':
 case 'sequence-convergence':{
  const p=plot({xmin:0,xmax:12,ymin:-0.6,ymax:1.2,w:500,h:180,left:65});
  s=p.s+p.hline(0.125,'stroke-dasharray="5 4" stroke="#a85d50"')+p.hline(-0.125,'stroke-dasharray="5 4" stroke="#a85d50"');
  for(let n=1;n<=11;n++){s+=p.dot(n,1/n,accent,3.5)+p.seg(n,0,n,1/n,'',accent,1.1);}
  s+=p.label(6,1.05,'aₙ = 1/n → 0',12,'middle',accent)+p.label(9,0.32,'ε = 1/8 band',12,'middle',red)+p.label(3.2,0.55,'from n = 9 on, |aₙ| < ε',12);break;}
 case 'oscillating-sequence':{
  const p=plot({xmin:0,xmax:11,ymin:-1.6,ymax:1.6,w:480,h:185,left:65});
  s=p.s;
  for(let n=0;n<=10;n++){const v=(n%2?-1:1)*(1-1/(n+2));s+=p.dot(n,v,red,4)+p.seg(n,0,n,v,'',red,1.2);}
  s+=p.label(5,1.35,'(-1)ⁿ(1 − 1/(n+2)): terms near ±1, no limit',12,'middle',red);break;}
 case 'subsequence-picture':{
  const p=plot({xmin:0,xmax:12,ymin:-0.7,ymax:1.3,w:480,h:185,left:65});
  s=p.s;
  for(let n=1;n<=11;n++){const v=(-1)**n/n;s+=p.dot(n,v,accent,3.2);}
  for(let k=1;k<=5;k++){s+=p.dot(2*k,1/(2*k),warm,5);}
  s+=p.label(6,1.12,'even subsequence (amber) → 0',12,'middle',warm);break;}
 case 'cauchy-clustering':{
  const p=plot({xmin:0,xmax:12,ymin:-0.4,ymax:1.1,w:480,h:185,left:65});
  s=p.s;
  for(let n=1;n<=11;n++){s+=p.dot(n,1/n,accent,4);}
  s+=p.hline(0.2,'stroke-dasharray="5 4" stroke="#5d8a6b"');
  s+=p.label(6,0.75,'tails cluster: for m,n ≥ N, |aₘ − aₙ| small',12,'middle',green);break;}
 case 'geometric-partial-sums':{
  const p=plot({xmin:0,xmax:12,ymin:0,ymax:2.4,w:480,h:190,left:65});
  s=p.s+p.hline(2,'stroke-dasharray="5 4" stroke="#5d8a6b"');
  let sum=0;for(let n=0;n<=11;n++){sum+=1/(2**n);s+=p.dot(n,sum,accent,3.5)+p.seg(n,0,n,sum,'',accent,1);}
  s+=p.label(6,2.15,'partial sums → 2',12,'middle',green)+p.label(3,1.15,'Σ 2⁻ⁿ',12,'middle',accent);break;}
 case 'alternating-series':{
  const p=plot({xmin:0,xmax:10,ymin:0.4,ymax:1.1,w:480,h:190,left:65});
  s=p.s;
  let sum=0;const pts=[];
  for(let n=1;n<=10;n++){sum+=((-1)**(n+1))/n;pts.push(sum);s+=p.dot(n,sum,warm,3.5);}
  for(let n=1;n<pts.length;n++)s+=p.seg(n,pts[n-1],n+1,pts[n],'',warm,1.2);
  s+=p.label(5,0.55,'even/odd partial sums bracket ln 2 ≈ 0.693',12,'middle',warm);break;}
 case 'open-closed-intervals':{
  h=240;s='';
  const row=(yy,lab,a,b,leftClosed,rightClosed)=>{const X=v=>120+v*80;s+=line(90,yy,540,yy,'opacity=".5"');s+=`<line x1="${X(a)}" y1="${yy}" x2="${X(b)}" y2="${yy}" stroke="${accent}" stroke-width="5"/>`;const fl=leftClosed?accent:'white',fr=rightClosed?accent:'white';s+=`<circle cx="${X(a)}" cy="${yy}" r="6" fill="${fl}" stroke="${accent}" stroke-width="2"/><circle cx="${X(b)}" cy="${yy}" r="6" fill="${fr}" stroke="${accent}" stroke-width="2"/>`;s+=t(95,yy+5,lab,13,'end')+t(X(a),yy-14,a,12)+t(X(b),yy-14,b,12);};
  row(55,'(0,2) open',0,2,false,false);row(115,'[0,2] closed',0,2,true,true);row(175,'(0,2] neither',0,2,false,true);
  s+=t(320,228,'filled endpoint = point included; open interval contains no endpoint but contains a neighbourhood of each of its points',13);break;}
 case 'compact-cover':{
  h=230;s='';
  const X=v=>90+v*220;
  s+=line(70,190,590,190);s+=`<line x1="${X(0)}" y1="190" x2="${X(2)}" y2="190" stroke="${ink}" stroke-width="3"/>`;
  const cov=[[-0.3,0.7],[0.5,1.3],[1.1,2.3]];
  cov.forEach(([a,b],i)=>{const yy=45+i*42;s+=`<line x1="${X(a)}" y1="${yy}" x2="${X(b)}" y2="${yy}" stroke="${i%2?warm:accent}" stroke-width="6"/>`;s+=t(X(a),yy-12,a.toFixed(1),11)+t(X(b),yy-12,b.toFixed(1),11);});
  s+=t(320,215,'a finite subcover of [0,2]: every point still covered',14);break;}
 case 'continuity-epsilon-delta':{
  const p=plot({xmin:-0.5,xmax:2.5,ymin:-1,ymax:5,w:480,h:190,left:65});
  s=p.s+p.curve(x=>x*x-1)+p.dot(1,0,red,5);
  s+=p.vline(0.6,'stroke-dasharray="4 3" stroke="#a85d50"')+p.vline(1.4,'stroke-dasharray="4 3" stroke="#a85d50"')+p.hline(-0.9,'stroke-dasharray="4 3" stroke="#a85d50"')+p.hline(0.9,'stroke-dasharray="4 3" stroke="#a85d50"');
  s+=p.label(1,1.8,'f(x)=x²−1 at x₀=1: δ-band maps into ε-band',12,'middle',red);break;}
 case 'discontinuity-types':{
  const p=plot({xmin:-2,xmax:2,ymin:-2.5,ymax:2.5,w:290,h:170,left:40});
  s=p.s+p.curve(x=>x<0?x:x+1,{from:-1.8,to:0,color:red,width:2.2})+p.curve(x=>x<0?x:x+1,{from:0,to:1.8,color:red,width:2.2});
  s+=p.dot(0,0,red,4)+t(165,205,'jump: left ≠ right limit',12,'middle',red);
  const q=plot({left:350,top:22,w:270,h:170,xmin:-1,xmax:1,ymin:-2.5,ymax:2.5});
  s+=q.s+q.curve(x=>Math.sin(1/x),{from:-1,to:-0.05,color:accent,width:1.6})+q.curve(x=>Math.sin(1/x),{from:0.05,to:1,color:accent,width:1.6});
  s+=t(485,205,'sin(1/x): essential oscillation',12,'middle',accent);break;}
 case 'uniform-continuity':{
  const p=plot({xmin:0,xmax:3,ymin:0,ymax:4,w:480,h:190,left:65});
  s=p.s+p.curve(x=>1/x,{from:0.15,to:3,color:red})+p.curve(x=>1/x,{from:0.15,to:3,color:red});
  s+=p.label(1.9,2.2,'1/x on (0,1]: no single δ works for ε=1',12,'middle',red)+p.label(0.5,3.6,'near 0 the graph steepens without bound',12);break;}
 case 'extreme-value':{
  const p=plot({xmin:-1,xmax:4,ymin:-2,ymax:5,w:480,h:190,left:65});
  const f=x=>Math.sin(x)+0.4*x;
  const xs=Math.acos(-0.4); // true maximiser of sin x + 0.4x on [0,π]: cos x = -0.4, x≈1.982, f≈1.710
  s=p.s+p.curve(f,{from:0,to:3.14})+p.dot(xs,f(xs),green,5)+p.dot(3.14,f(3.14),red,4);
  s+=p.label(0.9,3.4,'maximum attained inside',12,'middle',green)+p.label(2.6,0.8,'continuous on [0,π]: EVT applies',12);break;}
 case 'corner-nondifferentiable':{
  const p=plot({xmin:-2,xmax:2,ymin:-1,ymax:3,w:480,h:190,left:65,equal:true});
  s=p.s+p.curve(x=>Math.abs(x),{color:red,width:2.4})+p.dot(0,0,red,5);
  s+=p.label(0.8,2.2,'|x|: left slope −1, right slope +1 at 0',12,'middle',red);break;}
 case 'mean-value-theorem':{
  const p=plot({xmin:-0.5,xmax:3.5,ymin:-1,ymax:6,w:480,h:190,left:65});
  const f=x=>x*x;
  const a=0,b=2,m=(f(b)-f(a))/(b-a);
  s=p.s+p.curve(f)+p.seg(a,f(a),b,f(b),'stroke-dasharray="5 4"',accent,2)+p.tangent(1,1,m,warm,1.2);
  s+=p.dot(1,1,warm,4.5)+p.label(1.8,3.2,'secant slope = 2 = f′(1)',12,'middle',warm);break;}
 case 'taylor-approximations':{
  const p=plot({xmin:-1.5,xmax:1.5,ymin:-0.5,ymax:3.5,w:480,h:190,left:65});
  s=p.s+p.curve(x=>Math.exp(x),{color:ink,width:2.4})+p.curve(x=>1+x+x*x/2,{from:-1.2,to:1.5,color:accent,dash:'6 4'})+p.curve(x=>1+x+x*x/2+x**3/6+x**4/24,{from:-1.5,to:1.5,color:warm});
  s+=p.label(0.9,2.8,'eˣ and Taylor polynomials',12,'middle',ink)+p.label(-1.1,1.4,'degree 4 tracks further',12,'middle',warm);break;}
 case 'riemann-rectangles':{
  const p=plot({xmin:0,xmax:3,ymin:0,ymax:5,w:480,h:190,left:65});
  const f=x=>x+0.5;
  s=p.s+p.curve(f,{color:ink,width:2.2})+p.area(f,0,3,blue,0.25);
  for(let i=0;i<6;i++){const a=i*0.5,b=a+0.5;s+=p.g(`<rect x="${p.x(a)}" y="${p.y(f(a))}" width="${p.x(b)-p.x(a)}" height="${p.y(f(a))-p.y(f(b))}" fill="none" stroke="${warm}" stroke-width="1.4"/>`);}
  s+=p.label(1.5,4.6,'lower rectangles on a 6-panel partition',12,'middle',warm);break;}
 case 'integrable-jump':{
  const p=plot({xmin:0,xmax:3,ymin:-0.5,ymax:3,w:480,h:190,left:65});
  s=p.s+p.curve(x=>x<1?1:x<2?2:1.5,{from:0,to:3,color:accent,width:2.2})+p.dot(1,1,accent,4)+p.dot(1,2,accent,4);
  s+=p.label(1.5,2.7,'two jumps only: integrable',12,'middle',accent);break;}
 case 'integral-function':{
  const p=plot({xmin:0,xmax:3,ymin:0,ymax:5,w:480,h:190,left:65});
  s=p.s+p.area(x=>0.5*x+1,0,2,blue,0.5)+p.curve(x=>0.5*x+1,{from:0,to:3,color:ink})+p.curve(x=>x*x/4+x,{from:0,to:3,color:red,width:2.2});
  s+=p.dot(2,3,green,5)+p.label(2.2,4.3,'F(x)=∫₀ˣ f: accumulated area',12,'middle',red);break;}
 case 'xn-uniform':{
  const p=plot({xmin:0,xmax:1,ymin:0,ymax:1.15,w:480,h:190,left:65});
  s=p.s;
  [1,2,4,8].forEach(n=>{s+=p.curve(x=>Math.pow(x,n),{from:0,to:1,color:n===8?red:accent,width:n===8?2.2:1.5});});
  s+=p.dot(1,1,red,5)+p.label(0.55,0.85,'xⁿ on [0,1]: pointwise → discontinuous limit',12,'middle',red)+p.label(0.3,0.35,'sup gap stays 1 near x=1',12);break;}
 case 'power-series-disk':{
  h=250;s='';
  s+=`<circle cx="320" cy="120" r="95" fill="${blue}" fill-opacity=".45" stroke="${accent}" stroke-width="2"/><circle cx="320" cy="120" r="4" fill="${ink}"/>`;
  s+=t(320,245,'series converges inside its radius, diverges outside; boundary separate',13)+t(320,115,'centre',12,'start');break;}
 case 'metric-balls':{
  h=240;s='';
  s+=`<circle cx="180" cy="115" r="70" fill="${blue}" fill-opacity=".5" stroke="${accent}" stroke-width="2"/><circle cx="180" cy="115" r="4" fill="${ink}"/>`;
  s+=`<rect x="360" y="45" width="140" height="140" fill="${blue}" fill-opacity=".5" stroke="${warm}" stroke-width="2"/><circle cx="430" cy="115" r="4" fill="${ink}"/>`;
  s+=t(180,215,'Euclidean ball',13,'middle',accent)+t(430,215,'square (sup-metric) ball',13,'middle',warm)+t(320,30,'different metrics, same topology in finite dimensions',13);break;}
 case 'cantor-schematic':{
  h=230;s='';const X=v=>80+v*160;
  s+=line(70,60,560,60,'stroke-width="3"');s+=t(90,45,'[0,1]',12,'start');
  s+=line(X(0),115,X(2),115,'stroke-width="3"');s+=line(X(2),115,X(3),115,'stroke-width="3"');
  // second stage intervals [0,1/3],[2/3,1] scaled X: 80..560 maps 0..3, so 0..1 is 80..240 etc.
  s+=t(320,150,'middle thirds removed at each stage (first step shown)',13)+t(320,195,'intersection is closed, bounded, perfect, nowhere dense, uncountable',13,'middle',green);break;}
 case 'weierstrass-spikes':{
  const p=plot({xmin:0,xmax:2,ymin:-0.5,ymax:2.5,w:480,h:190,left:65});
  s=p.s;
  const tent=(c,w)=>x=>Math.max(0,1-Math.abs(x-c)/w);
  s+=p.curve(x=>tent(0.7,0.35)(x),{from:0,to:2,color:accent})+p.curve(x=>tent(1.3,0.2)(x),{from:0,to:2,color:warm});
  s+=p.label(1,2.2,'moving tent: pointwise 0, sup = 1 (no uniform convergence)',12);break;}
 default:{s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/><text x="320" y="130" text-anchor="middle" font-size="16">Missing figure ${esc(id)}</text>`;h=240;}
 }
 return wrap(id,h,s);
}
export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Number line with nested intervals converging to a point and a curve">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <line x1="60" y1="200" x2="580" y2="200" stroke="#234654" stroke-width="2"/>
 <line x1="140" y1="115" x2="500" y2="115" stroke="#487e94" stroke-width="5"/>
 <line x1="200" y1="150" x2="440" y2="150" stroke="#d9a441" stroke-width="5"/>
 <circle cx="320" cy="200" r="6" fill="#a85d50"/>
 <path d="M80 260 Q320 40 560 260" fill="none" stroke="#5d8a6b" stroke-width="2.5"/>
 <text x="320" y="40" font-family="Arial,sans-serif" font-size="14" fill="#487e94" text-anchor="middle">the real line, made rigorous</text>
 <text x="320" y="285" font-family="Arial,sans-serif" font-size="14" fill="#566570" text-anchor="middle">completeness · convergence · continuity</text>
 </svg>`;
}
