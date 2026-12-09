// Original explanatory SVG diagrams for the topology volume.
// Coordinates computed from named sets/functions; diagrams illustrate topology, they do not prove.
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
 if(axes){s+=arrow(left,y(0),left+w+9,y(0),ink)+arrow(x(0),top+h,x(0),top-6,ink);s+=t(left+w+18,y(0)+5,xLabel,13)+t(x(0)-12,top-4,yLabel,13);}
 const g=(inner,clipped=true)=>clipped?`<g clip-path="url(#clip-${id})">${inner}</g>`:inner;
 const curve=(fn,{color=accent,width=2.2,dash='',from=xmin,to=xmax,samples=420}={})=>{const pts=[];let path='',open=false;for(let i=0;i<=samples;i++){const a=from+(to-from)*i/samples,b=fn(a);if(!Number.isFinite(b)||b<ymin-3*(ymax-ymin)||b>ymax+3*(ymax-ymin)){open=false;continue;}const px=x(a),py=y(b);if(!open){path+=`M${px.toFixed(1)},${py.toFixed(1)}`;open=true;}else path+=`L${px.toFixed(1)},${py.toFixed(1)}`;}return g(`<path d="${path}" fill="none" stroke="${color}" stroke-width="${width}" ${dash?`stroke-dasharray="${dash}"`:''}/>`);};
 const seg=(a,b,c,d,extra='',color=ink,width=1.6)=>g(line(x(a),y(b),x(c),y(d),`stroke="${color}" stroke-width="${width}" ${extra}`));
 return {x,y,s,curve,seg,dot:(a,b,color=accent)=>dot(x(a),y(b),color),label:(a,b,z,size=15,anchor='middle',color=ink)=>t(x(a),y(b),z,size,anchor,color),vline:(a,extra='')=>g(line(x(a),top,x(a),top+h,extra)),hline:(b,extra='')=>g(line(left,y(b),left+w,y(b),extra)),g};
}
export function figure(id){
 let s='',h=250;
 switch(id){
 case 'open-closed-disk2':
 case 'open-disk':{
  h=250;s='';
  s+=`<circle cx="230" cy="125" r="85" fill="${blue}" fill-opacity=".45" stroke="${accent}" stroke-width="2.5"/>`;
  s+=dot(230,125,red,5)+t(200,243,'open disk',13,'middle',red);
  s+=`<circle cx="430" cy="125" r="85" fill="none" stroke="${warm}" stroke-width="2.5" stroke-dasharray="7 5"/>`;
  s+=`<circle cx="430" cy="125" r="85" fill="${warm}" fill-opacity=".18"/>`;
  s+=dot(430,125,ink,5)+t(460,243,'closed disk boundary',13,'middle',warm);
  s+=t(320,28,'every point of an open set has a neighbourhood inside it',14);break;}
 case 'basis-boxes':{
  h=250;s='';
  const boxes=[[80,50,140,90],[240,50,140,90],[400,50,140,90]];
  boxes.forEach(([x,y,w,hh],i)=>{s+=rect(x,y,w,hh,pale);s+=t(x+w/2,y+hh/2,['B₁ basis element','B₂: overlap ⇒ union','B₃'][i],12);});
  s+=t(320,185,'a basis: every open set is a union of basis elements; overlaps are unions of basis elements',13);
  s+=t(320,220,'small rectangles near a point generate its neighbourhoods',13,'middle',accent);break;}
 case 'subspace-topology':{
  h=245;s='';
  s+=`<circle cx="270" cy="120" r="85" fill="${blue}" fill-opacity=".4" stroke="${accent}" stroke-width="2"/>`;
  s+=`<line x1="140" y1="120" x2="400" y2="120" stroke="${red}" stroke-width="4"/>`;
  s+=t(270,35,'ambient open disk',13,'middle',accent)+t(270,150,'subspace = diameter line, with relative open intervals',13,'middle',red)+t(320,220,'U ∩ Y is open in Y even if U is not contained in Y',13);break;}
 case 'product-topology':{
  h=250;s='';
  const p=plot({left:60,top:20,w:300,h:170,xmin:0,xmax:3,ymin:0,ymax:3,grid:true});
  s=p.s;
  // grid lines: vertical/horizontal strips = basis boxes U x V
  for(let i=0;i<=3;i++){s+=p.vline(i,'opacity=".5"');s+=p.hline(i,'opacity=".5"');}
  s+=p.g(`<rect x="${p.x(1)}" y="${p.y(2)}" width="${p.x(2)-p.x(1)}" height="${p.y(1)-p.y(2)}" fill="${warm}" fill-opacity=".35" stroke="${warm}" stroke-width="2"/>`);
  s+=t(320,215,'basis boxes U×V in the product topology (one highlighted)',13)+t(320,40,'product of two interval topologies',14);break;}
 case 'quotient-circle':{
  h=260;s='';
  // interval with endpoints identified + circle
  s+=line(70,70,300,70,'stroke-width="3"');s+=dot(70,70,red,6)+dot(300,70,red,6);
  s+=t(185,50,'[0,1] with 0 ~ 1 identified',13,'middle',red)+t(185,100,'quotient map wraps ends together',12);
  s+=`<circle cx="460" cy="135" r="75" fill="none" stroke="${accent}" stroke-width="3"/>`;
  s+=dot(460,60,red,6)+t(460,245,'circle S¹ as quotient',13,'middle',accent);break;}
 case 'torus-quotient':{
  h=255;s='';
  s+=rect(120,45,180,120,pale)+t(210,110,'square: opposite edges identified',13);
  s+=arrow(120,65,300,65,red)+arrow(120,145,300,145,red)+arrow(140,45,140,165,accent)+arrow(280,45,280,165,accent);
  s+=t(210,185,'→ same edge, → same edge',12);
  s+=`<ellipse cx="470" cy="108" rx="98" ry="42" fill="${blue}" fill-opacity=".3" stroke="${accent}" stroke-width="2.5"/><ellipse cx="470" cy="108" rx="46" ry="17" fill="white" stroke="${warm}" stroke-width="2.5"/><path d="M402 108 A68 30 0 0 1 538 108" fill="none" stroke="${warm}" stroke-width="1.6"/>`;
  s+=t(470,195,'torus (schematic): square glued both ways',12,'middle',accent)+t(320,240,'schematic — gluing pattern exact, shape illustrative',12,'middle',red);break;}
 case 'connected-separated':{
  h=240;s='';
  // two disjoint open blobs whose union is interval example schematic
  s+=`<ellipse cx="200" cy="120" rx="95" ry="55" fill="${blue}" fill-opacity=".5" stroke="${accent}" stroke-width="2"/>`;
  s+=`<ellipse cx="440" cy="120" rx="95" ry="55" fill="${warm}" fill-opacity=".4" stroke="${warm}" stroke-width="2"/>`;
  s+=t(200,125,'U',16,'middle',accent)+t(440,125,'V',16,'middle',warm);
  s+=t(320,35,'disconnected = separated by two disjoint nonempty opens',14)+t(320,215,'no path crosses the gap in a separated union',13);break;}
 case 'disk-homotopy':
 case 'path-homotopy':{
  const p=plot({xmin:0,xmax:3,ymin:0,ymax:3,w:300,h:175,left:45});
  s=p.s;
  // two paths from (0,1) to (3,1) via bulges, and intermediate
  s+=p.curve(x=>1+0.8*Math.sin(Math.PI*x/3),{from:0,to:3,color:accent,width:2.2});
  s+=p.curve(x=>1-0.8*Math.sin(Math.PI*x/3),{from:0,to:3,color:warm,width:2.2});
  s+=p.curve(x=>1+0.4*Math.sin(Math.PI*x/3),{from:0,to:3,color:green,dash:'5 4'});
  s+=p.dot(0,1,red,4.5)+p.dot(3,1,red,4.5);
  s+=p.label(1.5,2.4,'paths in a disk: endpoints fixed',12,'middle',accent)+p.label(1.5,0.35,'intermediate dash',12,'middle',green);break;}
 case 'compact-cover-2d-b':
 case 'compact-cover-2d':{
  h=245;s='';
  s+=`<rect x="180" y="45" width="280" height="140" fill="${blue}" fill-opacity=".35" stroke="${accent}" stroke-width="2.5"/>`;
  const cov=[[150,40,170,90],[300,30,180,90],[170,130,180,90],[330,130,180,90]];
  cov.forEach(([x,y,w,hh],i)=>{s+=rect(x,y,w,hh,i%2?warm:green,'opacity=".75"');});
  s+=t(320,220,'closed disk covered by opens: some finite subfamily still covers (compactness)',13);break;}
 case 'hausdorff-separation':{
  h=245;s='';
  s+=dot(220,140,red,6)+dot(420,140,accent,6);
  s+=`<circle cx="220" cy="140" r="55" fill="${blue}" fill-opacity=".45" stroke="${red}" stroke-width="2"/>`;
  s+=`<circle cx="420" cy="140" r="55" fill="${warm}" fill-opacity=".4" stroke="${accent}" stroke-width="2"/>`;
  s+=t(220,90,'U ∋ x',13,'middle',red)+t(420,90,'V ∋ y',13,'middle',accent)+t(220,175,'x',13)+t(420,175,'y',13);
  s+=t(320,225,'Hausdorff (T2): distinct points have disjoint neighbourhoods',13);break;}
 case 'covering-map':{
  h=260;s='';
  // bottom circle, top circle wrapping 3 times schematic arrows
  s+=`<circle cx="320" cy="185" r="65" fill="none" stroke="${accent}" stroke-width="2.5"/>`;
  s+=`<circle cx="320" cy="75" r="65" fill="none" stroke="${warm}" stroke-width="2.5"/>`;
  [0,1,2].forEach(k=>{const a=0.5+k*2*Math.PI/3;s+=dot(320+65*Math.cos(a),75+65*Math.sin(a),red,5);s+=arrow(320+48*Math.cos(a),108+34*Math.sin(a),320+54*Math.cos(a),140+50*Math.sin(a),accent,1.8);});
  s+=t(320,35,'covering circle p: wraps 3 times (schematic — labelled, not drawn to winding scale)',11,'middle',warm);
  s+=t(320,255,'each point below has 3 preimages, each evenly covered',13);break;}
 case 'connected-sum':{
  h=255;s='';
  s+=`<circle cx="180" cy="120" r="70" fill="${blue}" fill-opacity=".4" stroke="${accent}" stroke-width="2.5"/><circle cx="460" cy="120" r="70" fill="${warm}" fill-opacity=".35" stroke="${warm}" stroke-width="2.5"/>`;
  s+=`<circle cx="245" cy="120" r="22" fill="white" stroke="${ink}" stroke-width="1.8"/><circle cx="395" cy="120" r="22" fill="white" stroke="${ink}" stroke-width="1.8"/>`;
  s+=`<path d="M267,120 L373,120" stroke="${red}" stroke-width="3"/>`;
  s+=t(180,225,'surface 1 minus disk',12)+t(460,225,'surface 2 minus disk',12)+t(320,80,'glue boundary circles',13,'middle',red)+t(320,245,'connected sum — schematic (gluing pattern exact)',12,'middle',red);break;}
 case 'mobius-strip':{
  h=255;s='';
  // schematic strip with twist arrows (labelled schematic)
  s+=`<path d="M120,90 L520,90 L520,180 L120,180 Z" fill="${blue}" fill-opacity=".3" stroke="${accent}" stroke-width="2"/>`;
  s+=arrow(150,135,490,135,red,2);
  s+=t(320,70,'strip with ends identified after a half-twist (arrow direction preserved once around)',12,'middle',red);
  s+=t(320,215,'Möbius strip: one-sided, boundary is a single circle — schematic, twist cannot be drawn flat faithfully',12,'middle',warm);
  s+=t(320,240,'caption states the limit of the drawing',12);break;}
 case 'wedge-two-circles':
 case 'wedge-circles':{
  h=245;s='';
  s+=`<circle cx="250" cy="125" r="70" fill="none" stroke="${accent}" stroke-width="2.5"/><circle cx="390" cy="125" r="70" fill="none" stroke="${warm}" stroke-width="2.5"/>`;
  s+=dot(320,125,red,6);
  s+=t(320,230,'wedge of two circles at a point (figure-eight)',13,'middle',red);break;}
 case 'curves-function-space':
 case 'function-space':{
  const p=plot({xmin:0,xmax:3,ymin:-1,ymax:2,w:300,h:165,left:45});
  s=p.s;
  s+=p.curve(x=>Math.sin(x),{from:0,to:3,color:accent});
  s+=p.curve(x=>Math.sin(x)+0.15*Math.sin(3*x),{from:0,to:3,color:warm,dash:'5 4'});
  s+=p.curve(x=>Math.exp(-x),{from:0,to:3,color:green});
  s+=p.label(1.5,1.7,'curves as points of a function space',12,'middle',accent)+p.label(2.2,-0.6,'distance = sup norm (schematic)',12,'middle',green);break;}
 case 'metric-balls-13':{
  h=240;s='';
  s+=`<circle cx="200" cy="115" r="75" fill="${blue}" fill-opacity=".45" stroke="${accent}" stroke-width="2.5"/><circle cx="200" cy="115" r="4" fill="${ink}"/>`;
  s+=`<rect x="365" y="40" width="150" height="150" fill="${warm}" fill-opacity=".3" stroke="${warm}" stroke-width="2.5"/><circle cx="440" cy="115" r="4" fill="${ink}"/>`;
  s+=t(200,220,'Euclidean ball',13,'middle',accent)+t(440,220,'sup-metric ball',13,'middle',warm)+t(320,30,'same finite-dimensional topology, different metrics',12);break;}
 case 'line-with-two-origins':{
  h=240;s='';
  s+=line(90,120,550,120,'stroke-width="3"');
  s+=dot(320,120,red,7)+dot(320,155,accent,7);
  s+=t(320,100,'generic point',12)+t(320,185,'split origin a',12,'middle',red)+t(320,205,'split origin b (schematic fork)',12,'middle',accent);
  s+=t(320,35,'non-Hausdorff warning: two origins cannot be separated (schematic)',13,'middle',red);break;}
 case 'sorgenfrey-warning':{
  h=240;s='';
  s+=line(90,130,550,130,'stroke-width="3"');
  [170,320,470].forEach(xx=>{s+=`<line x1="${xx}" y1="130" x2="${xx+110}" y2="130" stroke="${accent}" stroke-width="5"/><circle cx="${xx}" cy="130" r="6" fill="${accent}"/>`;});
  s+=t(320,60,'half-open basic neighbourhoods [x, x+ε): finer topology (Sorgenfrey line)',13,'middle',accent);
  s+=t(320,190,'identity to usual ℝ is continuous one way — topology comparison warning',13)+t(320,220,'schematic intervals, endpoints marked',12);break;}
 default:{s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/><text x="320" y="130" text-anchor="middle" font-size="16">Missing figure ${esc(id)}</text>`;h=240;}
 }
 return wrap(id,h,s);
}
export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Open disk, circle quotient and torus schematic">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <circle cx="170" cy="150" r="80" fill="#cbdfe8" fill-opacity=".6" stroke="#487e94" stroke-width="2.5"/>
 <circle cx="320" cy="150" r="62" fill="none" stroke="#d9a441" stroke-width="2.5"/>
 <ellipse cx="490" cy="150" rx="85" ry="30" fill="none" stroke="#5d8a6b" stroke-width="2.5"/>
 <circle cx="490" cy="150" r="38" fill="none" stroke="#a85d50" stroke-width="2"/>
 <text x="320" y="45" font-family="Arial,sans-serif" font-size="14" fill="#487e94" text-anchor="middle">shape without coordinates</text>
 <text x="320" y="285" font-family="Arial,sans-serif" font-size="14" fill="#566570" text-anchor="middle">open sets · continuity · compactness · homotopy</text>
 </svg>`;
}
