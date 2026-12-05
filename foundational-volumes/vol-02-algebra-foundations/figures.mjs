const ink = '#234654';
const blue = '#527e90';
const pale = '#edf2f4';
const escape = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;');
const text = (x,y,s,size=16,extra='') => `<text x="${x}" y="${y}" fill="${ink}" font-size="${size}" ${extra}>${escape(s)}</text>`;
const line = (x1,y1,x2,y2,extra='') => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const rect = (x,y,w,h,fill=pale) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${ink}" stroke-width="1.2"/>`;
const dot = (x,y,filled=true,r=5) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${filled?blue:'white'}" stroke="${ink}" stroke-width="1.7"/>`;
const wrap = (id,h,b) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${escape(id.replaceAll('-',' '))}</title>${b}</svg>`;
const arrow = (x1,y,x2) => line(x1,y,x2,y)+`<path d="M${x2-7},${y-4} L${x2},${y} L${x2-7},${y+4}" fill="none" stroke="${ink}" stroke-width="1.5"/>`;
function box(x,y,w,label,fill=pale,size=16) {
  return rect(x,y,w,39,fill)+text(x+w/2,y+25,label,size,'text-anchor="middle"');
}
function chain(labels,y=20,width=130) {
  const gap=32,start=(640-(labels.length*width+(labels.length-1)*gap))/2;
  return labels.map((s,i)=>box(start+i*(width+gap),y,width,s)+(i<labels.length-1?arrow(start+i*(width+gap)+width+4,y+19,start+(i+1)*(width+gap)-5):'')).join('');
}
function numberAxis(y,min=-5,max=6,left=65,right=575) {
  let b=line(left-15,y,right+15,y);
  const x=n=>left+(n-min)*(right-left)/(max-min);
  for(let n=min;n<=max;n++)b+=line(x(n),y-5,x(n),y+5)+text(x(n),y+23,n,13,'text-anchor="middle"');
  return {b,x};
}
function ray(x1,x2,y,leftward=false) {
  let b=line(x1,y,x2,y,'style="stroke-width:4"');
  const end=leftward?x1:x2,sgn=leftward?1:-1;
  b+=`<path d="M${end+sgn*8},${y-6} L${end},${y} L${end+sgn*8},${y+6}" fill="none" stroke="${ink}" stroke-width="2"/>`;
  return b;
}
function plotPanel({left,top,w=240,h=160,xmin=0,xmax=6,ymin=0,ymax=6}) {
  const x=a=>left+(a-xmin)*w/(xmax-xmin);
  const y=a=>top+h-(a-ymin)*h/(ymax-ymin);
  let b='';
  for(let a=Math.ceil(xmin);a<=xmax;a++)b+=line(x(a),top,x(a),top+h,'opacity=".13"');
  for(let a=Math.ceil(ymin);a<=ymax;a++)b+=line(left,y(a),left+w,y(a),'opacity=".13"');
  if(ymin<=0&&ymax>=0)b+=line(left,y(0),left+w+10,y(0));
  if(xmin<=0&&xmax>=0)b+=line(x(0),top-10,x(0),top+h);
  return {x,y,b};
}
function curve(plot,fn,min,max,extra='') {
  const pts=Array.from({length:81},(_,i)=>{
    const x=min+(max-min)*i/80;
    return `${plot.x(x)},${plot.y(fn(x))}`;
  }).join(' ');
  return `<polyline points="${pts}" fill="none" stroke="${blue}" stroke-width="2.7" ${extra}/>`;
}

export function figure(id) {
  switch(id) {
    case 'input-machine': return wrap(id,130,
      chain(['n notebooks','multiply by 250','250n naira'],15,155)+
      text(320,103,'Example: 5 → 1,250 naira',17,'text-anchor="middle"'));
    case 'expression-order': return wrap(id,155,
      chain(['x','square','multiply by 2','add 3'],13,115)+
      chain(['x','multiply by 2','square'],85,145)+
      text(15,150,'Top: 2x² + 3     Bottom: (2x)²',14));
    case 'distributive-area': return wrap(id,205,
      rect(150,30,225,90,'#cddce2')+rect(375,30,120,90)+
      text(262,21,'x',17,'text-anchor="middle"')+text(435,21,'4',17,'text-anchor="middle"')+
      text(126,82,'3',18,'text-anchor="middle"')+
      text(262,84,'3x',22,'text-anchor="middle"')+text(435,84,'12',22,'text-anchor="middle"')+
      text(320,183,'3(x + 4) = 3x + 12',19,'text-anchor="middle"'));
    case 'opposite-terms': return wrap(id,120,
      chain(['x','× (−1)','−x'],10,120)+
      chain(['−4','× (−1)','+4'],65,120)+text(24,41,'−(x − 4)',15));
    case 'balance': {
      let b=line(75,90,565,90)+`<path d="M320,90 L300,125 L340,125 Z" fill="${pale}" stroke="${ink}"/>`;
      b+=box(95,35,85,'x');
      for(let i=0;i<3;i++)b+=rect(192+i*28,48,20,20,blue);
      for(let i=0;i<7;i++)b+=rect(355+i*27,48,20,20,blue);
      b+=text(320,159,'x + 3 = 7   →   x = 4',19,'text-anchor="middle"');
      return wrap(id,185,b);
    }
    case 'inverse-chain': return wrap(id,165,
      chain(['x','× 3','+ 7','y'],12,115)+
      chain(['y','− 7','÷ 3','x'],87,115)+
      text(320,153,'Undo operations in reverse order.',15,'text-anchor="middle"'));
    case 'inequality-rays': {
      const a=numberAxis(45),b=numberAxis(133);
      return wrap(id,185,a.b+b.b+ray(45,a.x(3),45,true)+dot(a.x(3),45,false)+
        ray(b.x(-1),595,133)+dot(b.x(-1),133,true)+
        text(100,20,'x < 3',16)+text(100,108,'x ≥ −1',16));
    }
    case 'order-reflection': {
      const a=numberAxis(65,-6,6);
      let b=a.b+dot(a.x(2),65)+dot(a.x(5),65)+dot(a.x(-2),65,false)+dot(a.x(-5),65,false);
      b+=line(a.x(2),28,a.x(-2),28,'stroke-dasharray="4 3"')+line(a.x(5),16,a.x(-5),16,'stroke-dasharray="4 3"');
      b+=text(320,125,'2 < 5      but      −2 > −5',19,'text-anchor="middle"');
      return wrap(id,150,b);
    }
    case 'compound-interval': {
      const a=numberAxis(48),b=numberAxis(133);
      return wrap(id,190,a.b+b.b+
        line(a.x(-2),48,a.x(4),48,'style="stroke-width:4"')+dot(a.x(-2),48,false)+dot(a.x(4),48,true)+
        ray(45,b.x(-2),133,true)+dot(b.x(-2),133,false)+ray(b.x(4),595,133)+dot(b.x(4),133,false)+
        text(85,20,'−2 < x ≤ 4',16)+text(85,105,'x < −2 or x > 4',16));
    }
    case 'root-squares': return wrap(id,205,
      rect(80,110,24,24)+text(92,128,'2',16,'text-anchor="middle"')+
      text(92,165,'side √2',16,'text-anchor="middle"')+
      arrow(170,105,265)+text(218,83,'× 6 in length',14,'text-anchor="middle"')+
      rect(345,15,144,144,'#cddce2')+text(417,96,'72',25,'text-anchor="middle"')+
      text(417,193,'side 6√2',17,'text-anchor="middle"'));
    case 'product-grid': return wrap(id,220,
      rect(240,25,110,110,'#cddce2')+rect(350,25,44,110)+rect(240,135,110,66)+rect(350,135,44,66,'white')+
      text(295,18,'x',17,'text-anchor="middle"')+text(372,18,'2',17,'text-anchor="middle"')+
      text(220,87,'x',17,'text-anchor="middle"')+text(220,174,'3',17,'text-anchor="middle"')+
      text(295,89,'x²',23,'text-anchor="middle"')+text(372,88,'2x',18,'text-anchor="middle"')+
      text(295,174,'3x',21,'text-anchor="middle"')+text(372,174,'6',21,'text-anchor="middle"'));
    case 'excluded-values': {
      const a=numberAxis(55,-2,5);
      return wrap(id,140,a.b+dot(a.x(3),55,false,7)+
        text(320,108,'(x² − 9)/(x − 3) = x + 3 only when x ≠ 3',17,'text-anchor="middle"'));
    }
    case 'crossing-lines': {
      const p=plotPanel({left:160,top:20,w:330,h:200});
      let b=p.b+line(p.x(0),p.y(5),p.x(5),p.y(0),'style="stroke-width:2.5"')+
        line(p.x(1),p.y(0),p.x(6),p.y(5),'style="stroke-width:2.5;stroke-dasharray:7 4"')+
        dot(p.x(3),p.y(2),true,5)+text(p.x(3)+11,p.y(2)-9,'(3, 2)',17);
      b+=text(p.x(3),240,'x',16)+text(139,22,'y',16)+text(142,238,'0',14)+
        text(320,270,'Solid: x + y = 5     Dashed: x − y = 1',16,'text-anchor="middle"');
      return wrap(id,290,b);
    }
    case 'parallel-coincident': {
      const p=plotPanel({left:45,top:20,w:225,h:145}),q=plotPanel({left:365,top:20,w:225,h:145});
      let b=p.b+q.b;
      b+=line(p.x(0),p.y(3),p.x(3),p.y(0),'style="stroke-width:2.5"')+
        line(p.x(0),p.y(5),p.x(5),p.y(0),'style="stroke-width:2.5;stroke-dasharray:6 4"');
      b+=line(q.x(0),q.y(4),q.x(4),q.y(0),'style="stroke-width:5;opacity:.35"')+
        line(q.x(0),q.y(4),q.x(4),q.y(0),'style="stroke-width:1.5;stroke-dasharray:5 3"');
      b+=text(157,195,'No common point',17,'text-anchor="middle"')+text(477,195,'Every line point shared',17,'text-anchor="middle"');
      return wrap(id,220,b);
    }
    case 'quadratic-roots': {
      let b='';
      for(let i=0;i<3;i++){
        const p=plotPanel({left:35+i*210,top:15,w:155,h:150,xmin:-2,xmax:2,ymin:-1.5,ymax:3});
        b+=p.b+curve(p,x=>x*x+i-1,-1.4,1.4);
        if(i===0)b+=dot(p.x(-1),p.y(0))+dot(p.x(1),p.y(0));
        if(i===1)b+=dot(p.x(0),p.y(0));
        b+=text(112+i*210,196,['Two roots','Repeated root','No real roots'][i],16,'text-anchor="middle"');
      }
      return wrap(id,220,b);
    }
    case 'completing-square': return wrap(id,235,
      rect(210,25,120,120,'#cddce2')+rect(330,25,72,120)+rect(210,145,120,72)+rect(330,145,72,72,'white')+
      text(270,18,'x',16,'text-anchor="middle"')+text(366,18,'3',16,'text-anchor="middle"')+
      text(190,92,'x',17,'text-anchor="middle"')+text(190,187,'3',17,'text-anchor="middle"')+
      text(270,94,'x²',23,'text-anchor="middle"')+text(366,94,'3x',20,'text-anchor="middle"')+
      text(270,187,'3x',20,'text-anchor="middle"')+text(366,187,'add 9',17,'text-anchor="middle"'));
    case 'log-machine': return wrap(id,160,
      chain(['3','2 raised to input','8'],15,155)+
      chain(['8','log₂ of input','3'],92,155));
    case 'sequence-steps': return wrap(id,120,
      [3,5,7,9].map((n,i)=>box(35+i*155,30,105,n)+
        (i<3?arrow(145+i*155,49,184+i*155)+text(166+i*155,20,'+2',15,'text-anchor="middle"'):'')).join(''));
    case 'arithmetic-pairs': {
      let b='';
      const top=[2,5,8,11],bottom=[11,8,5,2];
      for(let i=0;i<4;i++)b+=rect(65+i*140,15,95,110)+
        text(112+i*140,43,top[i],19,'text-anchor="middle"')+
        text(112+i*140,75,`+ ${bottom[i]}`,19,'text-anchor="middle"')+
        line(78+i*140,86,146+i*140,86)+
        text(112+i*140,112,'13',19,'text-anchor="middle"');
      b+=text(320,160,'2S₄ = 4 × 13 = 52, so S₄ = 26',18,'text-anchor="middle"');
      return wrap(id,185,b);
    }
    default: throw new Error(`Unknown figure ${id}`);
  }
}

export function coverArt() {
  let b='';
  for(let i=0;i<5;i++)b+=line(65+i*120,35,65+i*120,282,'opacity=".12"');
  for(let i=-1;i<=3;i++)b+=line(65,220-i*50,555,220-i*50,'opacity=".12"');
  b+=line(65,220,575,220)+line(65,285,65,25);
  b+=`<path d="M65,70 Q305,470 545,70" fill="none" stroke="${blue}" stroke-width="3"/>`;
  b+=dot(185,220,false,5)+dot(425,220,false,5);
  b+=text(185,244,'1',16,'text-anchor="middle"')+text(425,244,'3',16,'text-anchor="middle"')+
    text(48,239,'0',15,'text-anchor="middle"')+text(588,225,'x',16)+
    text(320,318,'x² − 4x + 3 = (x − 1)(x − 3)',20,'text-anchor="middle"');
  return wrap('cover',340,b);
}
