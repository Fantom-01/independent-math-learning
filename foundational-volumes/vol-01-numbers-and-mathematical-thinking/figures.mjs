const ink = '#234654';
const fill = '#527e90';
const pale = '#edf2f4';
const escape = s => String(s).replaceAll('&', '&amp;').replaceAll('<', '&lt;');
const rect = (x,y,w,h,c=fill, extra='') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}" stroke="${ink}" stroke-width="1" ${extra}/>`;
const line = (x1,y1,x2,y2, extra='') => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const text = (x,y,s,size=16,extra='') => `<text x="${x}" y="${y}" fill="${ink}" font-size="${size}" ${extra}>${escape(s)}</text>`;
const circle = (x,y,r=7,c=fill) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${ink}" stroke-width="1.3"/>`;
const wrap = (id,h,body) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${escape(id.replaceAll('-',' '))}</title>${body}</svg>`;
function bar(x,y,w,h,n,shaded) {
  return Array.from({length:n},(_,i)=>rect(x+i*w/n,y,w/n,h,i<shaded?fill:'white')).join('');
}
function grid(x,y,cols,rows,size,shaded=cols*rows) {
  return Array.from({length:cols*rows},(_,i)=>rect(x+(i%cols)*size,y+Math.floor(i/cols)*size,size,size,i<shaded?fill:'white')).join('');
}
function numberLine(id,min,max,labels,highlight=null) {
  const left=45,right=595,y=70,step=(right-left)/(max-min);
  let b=line(left-15,y,right+15,y);
  for(let n=min;n<=max;n++){
    const x=left+(n-min)*step;
    b+=line(x,y-6,x,y+6);
    if(labels(n))b+=text(x,y+29,n,16,'text-anchor="middle"');
  }
  if(highlight){
    const [a,z]=highlight,x1=left+(a-min)*step,x2=left+(z-min)*step;
    b+=line(x1,y-27,x2,y-27,'stroke-dasharray="5 3"');
    b+=circle(x1,y,4,'white')+circle(x2,y,4);
    b+=text((x1+x2)/2,y-39,`${z-a} steps`,14,'text-anchor="middle"');
  }
  return wrap(id,125,b);
}
function pie(x,y,r,n,k) {
  let b='';
  for(let i=0;i<n;i++){
    const a=-Math.PI/2+i*2*Math.PI/n,z=a+2*Math.PI/n;
    const x1=x+r*Math.cos(a),y1=y+r*Math.sin(a),x2=x+r*Math.cos(z),y2=y+r*Math.sin(z);
    b+=`<path d="M ${x} ${y} L ${x1} ${y1} A ${r} ${r} 0 0 1 ${x2} ${y2} Z" fill="${i<k?fill:'white'}" stroke="${ink}" stroke-width="1.5"/>`;
  }
  return b;
}

export function figure(id) {
  switch(id) {
    case 'place-value': {
      let b=grid(25,25,10,10,8)+grid(120,25,10,10,8);
      for(let i=0;i<4;i++)b+=grid(250+i*20,25,1,10,8);
      for(let i=0;i<3;i++)b+=rect(425+i*18,65,8,8);
      b+=text(110,135,'200',17,'text-anchor="middle"')+text(283,135,'40',17,'text-anchor="middle"')+text(447,135,'3',17,'text-anchor="middle"');
      b+=text(540,80,'= 243',20,'text-anchor="middle"');
      return wrap(id,160,b);
    }
    case 'whole-line': return numberLine(id,0,8,()=>true,[2,5]);
    case 'array': {
      let b='';
      for(let r=0;r<4;r++)for(let c=0;c<6;c++)b+=circle(210+c*35,25+r*30);
      b+=text(320,155,'4 rows × 6 = 24',17,'text-anchor="middle"');
      return wrap(id,180,b);
    }
    case 'regroup': return wrap(id,110,
      rect(15,20,160,55,pale)+text(95,53,'1 hundred',18,'text-anchor="middle"')+
      text(195,55,'→',25)+rect(235,20,140,55,pale)+text(305,53,'10 tens',18,'text-anchor="middle"')+
      text(395,55,'→',25)+rect(435,20,190,55,pale)+text(530,44,'9 tens',17,'text-anchor="middle"')+text(530,64,'+ 10 ones',17,'text-anchor="middle"'));
    case 'factor-tree': {
      const nodes=[[320,25,'60'],[190,80,'6'],[450,80,'10'],[125,140,'2'],[255,140,'3'],[385,140,'2'],[515,140,'5']];
      let b='';
      for(const [a,z] of [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]){
        b+=line(nodes[a][0],nodes[a][1]+8,nodes[z][0],nodes[z][1]-17);
      }
      for(const [x,y,s] of nodes)b+=text(x,y,s,20,'text-anchor="middle"');
      return wrap(id,170,b);
    }
    case 'fraction-parts': return wrap(id,100,bar(80,20,480,42,4,3)+text(320,88,'3 of 4 equal parts',16,'text-anchor="middle"'));
    case 'fraction-line': {
      let b=line(65,45,575,45);
      for(let i=0;i<5;i++)b+=line(65+i*127.5,38,65+i*127.5,52)+text(65+i*127.5,83,['0','1/4','2/4','3/4','1'][i],16,'text-anchor="middle"');
      b+=circle(65+3*127.5,45,5);
      return wrap(id,110,b);
    }
    case 'equivalent-strips': {
      let b='';
      [[2,1,'1/2'],[4,2,'2/4'],[8,4,'4/8']].forEach(([n,k,s],i)=>{
        b+=text(55,39+i*48,s,17)+bar(130,17+i*48,440,30,n,k);
      });
      return wrap(id,165,b);
    }
    case 'common-sixths': {
      let b='';
      [[2,1,'1/2'],[6,3,'3/6'],[3,1,'1/3'],[6,2,'2/6']].forEach(([n,k,s],i)=>{
        const y=14+i*51+(i>1?10:0);
        b+=text(45,y+23,s,17)+bar(125,y,450,30,n,k);
      });
      return wrap(id,235,b);
    }
    case 'five-sixths': return wrap(id,190,
      pie(190,80,65,6,5)+pie(450,80,65,6,6)+
      text(190,175,'5/6 < 1',18,'text-anchor="middle"')+text(450,175,'6/6 = 1',18,'text-anchor="middle"'));
    case 'orange-groups': {
      let b='';
      for(let g=0;g<4;g++){
        b+=rect(15+g*156,10,142,100,g<3?pale:'white','rx="6"');
        for(let i=0;i<5;i++)b+=circle(40+g*156+i*23,50,8,g<3?fill:'white');
        b+=text(86+g*156,91,`Group ${g+1}`,14,'text-anchor="middle"');
      }
      b+=text(320,140,'3 selected groups × 5 oranges = 15 oranges',17,'text-anchor="middle"');
      return wrap(id,165,b);
    }
    case 'fraction-product': {
      let b='';
      for(let r=0;r<2;r++)for(let c=0;c<4;c++)b+=rect(160+c*80,15+r*45,80,45,c<3?(r===0?fill:'#cddce2'):'white');
      b+=text(320,140,'Dark region: 3 of 8 equal parts',17,'text-anchor="middle"');
      return wrap(id,165,b);
    }
    case 'half-groups': {
      let b='';
      for(let i=0;i<3;i++)b+=bar(30+i*205,15,180,45,2,2)+text(120+i*205,87,'1 litre',16,'text-anchor="middle"');
      b+=text(320,125,'6 half-litre groups in 3 litres',17,'text-anchor="middle"');
      return wrap(id,150,b);
    }
    case 'decimal-grid':
    case 'percent-grid': return wrap(id,205,
      grid(65,15,10,10,16,id==='decimal-grid'?25:35)+
      text(410,87,id==='decimal-grid'?'25/100 = 0.25':'35/100 = 35%',22,'text-anchor="middle"')+
      text(410,125,'100 equal squares = one whole',15,'text-anchor="middle"'));
    case 'signed-line': return numberLine(id,-6,6,()=>true);
    case 'squares': {
      let b='';
      for(let n=1;n<=4;n++)b+=grid(45+(n-1)*150,100-n*20,n,n,20)+text(45+(n-1)*150+n*10,135,`${n} × ${n} = ${n*n}`,16,'text-anchor="middle"');
      return wrap(id,165,b);
    }
    case 'ratio-bar': return wrap(id,115,
      bar(65,15,510,45,5,2)+text(167,89,'2 concentrate parts',16,'text-anchor="middle"')+text(422,89,'3 water parts',16,'text-anchor="middle"'));
    case 'area-perimeter': return wrap(id,210,
      grid(195,25,5,3,43,0)+text(302,18,'5 units',16,'text-anchor="middle"')+
      text(170,95,'3',17,'text-anchor="middle"')+text(302,189,'Area = 15 square units; perimeter = 16 units',16,'text-anchor="middle"'));
    case 'tile-grid': return wrap(id,220,
      grid(200,15,8,6,27,0)+text(308,205,'8 × 6 = 48 tiles',17,'text-anchor="middle"'));
    case 'odd-pairs': {
      let b='';
      for(let i=0;i<3;i++)b+=circle(65+i*27,45,8,i===2?'white':fill);
      b+=text(165,52,'+',24);
      for(let i=0;i<5;i++)b+=circle(215+i*27,45,8,i===4?'white':fill);
      b+=text(390,52,'=',24);
      for(let i=0;i<8;i++)b+=circle(440+(i%4)*32,28+Math.floor(i/4)*35,8,i>=6?'white':fill);
      b+=text(320,115,'The two leftovers form one more pair.',17,'text-anchor="middle"');
      return wrap(id,145,b);
    }
    default: throw new Error(`Unknown figure: ${id}`);
  }
}

export function coverArt() {
  let b='';
  for(let i=0;i<9;i++)b+=line(50+i*60,40,50+i*60,270,'opacity=".12"')+line(50,40+i*28,530,40+i*28,'opacity=".12"');
  b+=line(50,270,560,270)+line(50,270,50,25);
  const pts=[[50,250],[110,240],[170,217],[230,193],[290,160],[350,118],[410,75],[470,35]];
  for(let i=0;i<pts.length;i++){
    if(i)b+=line(...pts[i-1],...pts[i],'style="stroke-width:3"');
    b+=circle(...pts[i],5,i%2?'white':fill);
  }
  b+=text(555,296,'1',16)+text(38,296,'0',16);
  return wrap('cover',320,b);
}
