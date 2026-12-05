const ink='#234654', blue='#527e90', pale='#edf2f4';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;');
const text=(x,y,s,size=16,extra='')=>`<text x="${x}" y="${y}" fill="${ink}" font-size="${size}" ${extra}>${esc(s)}</text>`;
const line=(x1,y1,x2,y2,extra='')=>`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const rect=(x,y,w,h,fill=pale)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${ink}" stroke-width="1.2"/>`;
const dot=(x,y,filled=true,r=4)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${filled?blue:'white'}" stroke="${ink}" stroke-width="1.5"/>`;
const circle=(x,y,r,fill='none',extra='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const poly=(pts,fill='none',extra='')=>`<polygon points="${pts.map(p=>p.join(',')).join(' ')}" fill="${fill}" stroke="${ink}" stroke-width="1.6" ${extra}/>`;
const wrap=(id,h,b)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-',' '))}</title>${b}</svg>`;
const arrow=(x1,y1,x2,y2,extra='')=>{
  const a=Math.atan2(y2-y1,x2-x1),r=8;
  return line(x1,y1,x2,y2,extra)+`<path d="M${x2-r*Math.cos(a-.5)},${y2-r*Math.sin(a-.5)} L${x2},${y2} L${x2-r*Math.cos(a+.5)},${y2-r*Math.sin(a+.5)}" fill="none" stroke="${ink}" stroke-width="1.5"/>`;
};
function tick(a,b,count=1){
  const dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy);
  let out='';
  for(let i=0;i<count;i++){
    const z=(i-(count-1)/2)*6,x=(a[0]+b[0])/2+z*dx/len,y=(a[1]+b[1])/2+z*dy/len;
    out+=line(x-4*dy/len,y+4*dx/len,x+4*dy/len,y-4*dx/len);
  }
  return out;
}
function plot({left=90,top=25,w=460,h=200,xmin=-3,xmax=5,ymin=-2,ymax=6,xt=null,yt=null}={}){
  const x=a=>left+(a-xmin)*w/(xmax-xmin),y=a=>top+h-(a-ymin)*h/(ymax-ymin);
  const auto=(min,max)=>Array.from({length:Math.floor(max)-Math.ceil(min)+1},(_,i)=>Math.ceil(min)+i).filter((_,i)=>i%Math.max(1,Math.ceil((max-min)/10))===0);
  const xs=xt??auto(xmin,xmax),ys=yt??auto(ymin,ymax);
  let b=rect(left,top,w,h,'white');
  for(const v of xs)b+=line(x(v),top,x(v),top+h,'opacity=".12"');
  for(const v of ys)b+=line(left,y(v),left+w,y(v),'opacity=".12"');
  const y0=ymin<=0&&ymax>=0?y(0):top+h,x0=xmin<=0&&xmax>=0?x(0):left;
  b+=line(left,y0,left+w,y0)+line(x0,top,x0,top+h);
  for(const v of xs)b+=text(x(v),y0+16,v,11,'text-anchor="middle"');
  for(const v of ys)if(v!==0)b+=text(x0-8,y(v)+4,v,11,'text-anchor="end"');
  b+=text(left+w+12,y0+5,'x',13)+text(x0-10,top-7,'y',13);
  return {x,y,b,xmin,xmax,ymin,ymax};
}
function curve(p,fn,min=p.xmin,max=p.xmax,extra=''){
  let d='',active=false;
  for(let i=0;i<=400;i++){
    const u=min+(max-min)*i/400,v=fn(u);
    if(!Number.isFinite(v)||v<p.ymin||v>p.ymax){active=false;continue;}
    d+=`${active?'L':'M'}${p.x(u)},${p.y(v)} `;active=true;
  }
  return `<path d="${d}" fill="none" stroke="${blue}" stroke-width="2.3" ${extra}/>`;
}
function rightMark(x,y,size=11){return `<path d="M${x-size},${y} L${x-size},${y-size} L${x},${y-size}" fill="none" stroke="${ink}" stroke-width="1.3"/>`;}

export function figure(id){
  switch(id){
    case 'geometric-objects': return wrap(id,175,
      line(45,45,175,45)+dot(45,45)+dot(175,45)+text(110,76,'segment',15,'text-anchor="middle"')+
      arrow(245,45,385,45)+dot(245,45)+text(315,76,'ray',15,'text-anchor="middle"')+
      arrow(465,45,610,45)+arrow(610,45,465,45)+text(537,76,'line',15,'text-anchor="middle"')+
      line(220,140,325,140)+line(220,140,285,96)+text(203,156,'B',16)+text(331,146,'C',16)+text(285,90,'A',16)+
      text(460,140,'angle ABC: vertex B',17,'text-anchor="middle"'));
    case 'parallel-angles': {
      const upper=365.45,lower=279.09;
      return wrap(id,230,line(70,60,570,60)+line(70,155,570,155)+line(220,220,420,0)+
        text(upper-25,86,'α',21)+text(lower+24,142,'β',21)+
        text(120,46,'parallel',14)+text(120,179,'parallel',14)+text(480,211,'α = β',18));
    }
    case 'triangle-angle-proof': return wrap(id,220,
      poly([[310,50],[170,170],[510,170]],pale)+line(100,50,565,50)+
      text(310,35,'A',17,'text-anchor="middle"')+text(155,188,'B',17)+text(515,188,'C',17)+
      text(305,93,'α',20)+text(204,160,'β',20)+text(465,160,'γ',20)+
      text(255,73,'β',20)+text(350,73,'γ',20)+text(320,212,'α + β + γ = 180°',18,'text-anchor="middle"'));
    case 'congruent-triangles': {
      const A=[90,170],B=[210,170],C=[130,70],D=[400,60],E=[400,180],F=[500,100];
      return wrap(id,220,poly([A,B,C],pale)+poly([D,E,F],pale)+
        tick(A,B)+tick(A,C,2)+tick(B,C,3)+tick(D,E)+tick(D,F,2)+tick(E,F,3)+
        text(74,187,'A')+text(213,187,'B')+text(122,60,'C')+
        text(387,49,'D')+text(385,201,'E')+text(510,101,'F'));
    }
    case 'similar-triangles': return wrap(id,245,
      poly([[65,205],[185,205],[185,115]],pale)+rightMark(185,205)+
      text(125,228,'4',17,'text-anchor="middle"')+text(198,167,'3',17)+text(111,151,'5',17)+
      poly([[325,205],[565,205],[565,25]],pale)+rightMark(565,205)+
      text(445,228,'8',17,'text-anchor="middle"')+text(579,120,'6',17)+text(429,103,'10',17));
    case 'scale-area': return wrap(id,220,
      rect(100,95,70,70)+text(135,138,'A',22,'text-anchor="middle"')+
      arrow(205,130,310,130)+text(258,105,'length × 2',15,'text-anchor="middle"')+
      rect(365,25,140,140)+line(435,25,435,165)+line(365,95,505,95)+
      text(435,197,'area × 4',18,'text-anchor="middle"'));
    case 'pythagoras-squares': return wrap(id,255,
      poly([[245,150],[325,150],[325,90]],'white')+rightMark(325,150)+
      poly([[245,150],[325,90],[265,10],[185,70]],'#cddce2')+
      rect(245,150,80,80)+rect(325,90,60,60)+
      text(245,78,'25',22,'text-anchor="middle"')+text(285,199,'16',22,'text-anchor="middle"')+
      text(355,126,'9',22,'text-anchor="middle"')+text(285,143,'4',15)+text(310,121,'3',15)+text(276,111,'5',15));
    case 'circle-parts': return wrap(id,235,
      circle(235,115,75)+line(160,115,310,115)+line(235,115,280,55)+line(190,55,280,55)+
      dot(235,115)+text(220,137,'O')+text(264,88,'r')+text(235,218,'diameter = 2r',17,'text-anchor="middle"')+
      text(235,42,'chord',16,'text-anchor="middle"')+text(376,107,'radius: centre to circle',17));
    case 'circle-angle': {
      const A=[320+85*Math.sqrt(3)/2,77.5],B=[320-85*Math.sqrt(3)/2,77.5],C=[320,205];
      return wrap(id,245,circle(320,120,85)+poly([A,C,B],'none')+line(320,120,...A,'stroke-dasharray="4 3"')+line(320,120,...B,'stroke-dasharray="4 3"')+
        text(310,138,'O')+text(A[0]+9,A[1],'A')+text(B[0]-21,B[1],'B')+text(318,228,'C')+
        text(320,111,'120°',16,'text-anchor="middle"')+text(320,184,'60°',16,'text-anchor="middle"'));
    }
    case 'tangent-radius': return wrap(id,240,
      circle(240,150,60)+line(300,25,300,225)+line(240,150,300,150)+line(240,150,300,70)+rightMark(300,150)+
      dot(240,150)+dot(300,70)+text(224,170,'O')+text(310,155,'T')+text(311,70,'P')+text(392,138,'OT ⟂ PT',20));
    case 'cylinder-net': return wrap(id,200,
      circle(135,100,24,pale)+circle(515,100,24,pale)+rect(245,55,48*Math.PI,90)+
      text(320,40,'2πr',19,'text-anchor="middle"')+text(412,104,'h',19)+
      text(191,106,'+',23)+text(455,106,'+',23)+
      text(320,178,'two ends + curved rectangle',17,'text-anchor="middle"'));
    case 'trig-sides': return wrap(id,230,
      poly([[155,185],[395,185],[395,55]],pale)+rightMark(395,185)+
      text(141,206,'A')+text(402,206,'B')+text(403,52,'C')+
      text(275,210,'adjacent',17,'text-anchor="middle"')+text(407,123,'opposite',17)+
      text(240,104,'hypotenuse',17)+text(188,175,'θ',21));
    case 'special-triangles': {
      const bx=350+70*Math.sqrt(3);
      return wrap(id,220,poly([[80,165],[190,165],[190,55]],pale)+rightMark(190,165)+
        text(135,187,'1',16)+text(204,113,'1',16)+text(122,101,'√2',18)+text(105,151,'45°',15)+
        poly([[350,165],[bx,165],[bx,95]],pale)+rightMark(bx,165)+
        text(410,187,'√3',18)+text(bx+13,133,'1',16)+text(399,114,'2',17)+text(376,153,'30°',15));
    }
    case 'elevation': return wrap(id,245,
      line(65,205,560,205)+line(460,205,460,45,'style="stroke-width:3"')+
      line(130,175,460,175,'stroke-dasharray="5 3"')+line(130,175,460,45)+
      circle(130,166,7)+line(130,173,130,205)+text(155,166,'θ',20)+
      text(295,193,'horizontal distance',16,'text-anchor="middle"')+
      text(103,192,'eye',14,'text-anchor="end"')+text(482,126,'total height',15));
    case 'coordinate-plane': {
      const p=plot({left:140,w:350,h:200,xmin:-4,xmax:6,ymin:-3,ymax:5});
      return wrap(id,255,p.b+dot(p.x(-3),p.y(2))+text(p.x(-3)+9,p.y(2)-8,'(−3, 2)',16)+
        dot(p.x(2),p.y(-3))+text(p.x(2)+8,p.y(-3)-8,'(2, −3)',16));
    }
    case 'displacement': {
      const p=plot({left:120,w:400,h:180,xmin:-1,xmax:7,ymin:-3,ymax:3});
      return wrap(id,240,p.b+arrow(p.x(0),p.y(2),p.x(3),p.y(0))+arrow(p.x(3),p.y(1),p.x(6),p.y(-1))+
        text(320,228,'both arrows: (3, −2)',18,'text-anchor="middle"'));
    }
    case 'slope-triangle': {
      const p=plot({left:195,w:240,h:240,xmin:0,xmax:10,ymin:0,ymax:10,xt:[0,2,4,6,8,10],yt:[0,2,4,6,8,10]});
      return wrap(id,300,p.b+curve(p,x=>2*x)+
        line(p.x(1),p.y(2),p.x(4),p.y(2),'stroke-dasharray="5 3"')+
        line(p.x(4),p.y(2),p.x(4),p.y(8),'stroke-dasharray="5 3"')+
        dot(p.x(1),p.y(2))+dot(p.x(4),p.y(8))+
        text(p.x(2.5),p.y(2)+22,'3',17,'text-anchor="middle"')+text(p.x(4)+11,p.y(5),'6',17));
    }
    case 'function-mapping': {
      let b=`<ellipse cx="185" cy="105" rx="60" ry="88" fill="${pale}" stroke="${ink}"/><ellipse cx="455" cy="105" rx="60" ry="88" fill="${pale}" stroke="${ink}"/>`;
      [-2,0,2].forEach((v,i)=>b+=text(185,53+i*55,v,19,'text-anchor="middle"'));
      b+=text(455,74,'0',19,'text-anchor="middle"')+text(455,144,'4',19,'text-anchor="middle"');
      b+=arrow(208,48,428,138)+arrow(208,103,428,68)+arrow(208,158,428,138);
      return wrap(id,220,b);
    }
    case 'vertical-test': return wrap(id,235,
      circle(175,125,65)+line(175,40,175,207,'stroke-dasharray="5 3"')+dot(175,60)+dot(175,190)+
      `<path d="M400,155 A65,65 0 0 1 530,155" fill="none" stroke="${blue}" stroke-width="2.3"/>`+
      line(465,55,465,195,'stroke-dasharray="5 3"')+dot(465,90)+
      text(175,229,'circle: fails',17,'text-anchor="middle"')+text(465,229,'upper half: passes',17,'text-anchor="middle"'));
    case 'shift-parabola': {
      const p=plot({xmin:-2,xmax:6,ymin:-1,ymax:10});
      return wrap(id,265,p.b+curve(p,x=>x*x)+curve(p,x=>(x-3)**2+2,p.xmin,p.xmax,'stroke-dasharray="6 4"')+
        dot(p.x(0),p.y(0))+dot(p.x(3),p.y(2))+text(p.x(3)+10,p.y(2)-8,'(3, 2)',15));
    }
    case 'quadratic-features': {
      const p=plot({xmin:-1,xmax:5,ymin:-2,ymax:6});
      let b=p.b+curve(p,x=>x*x-4*x+3);
      for(const [x,y,label,dx,dy] of [[1,0,'(1, 0)',-40,26],[3,0,'(3, 0)',8,26],[2,-1,'(2, −1)',10,15],[0,3,'(0, 3)',9,-8]])b+=dot(p.x(x),p.y(y))+text(p.x(x)+dx,p.y(y)+dy,label,14);
      return wrap(id,265,b);
    }
    case 'cubic-graph': {
      const p=plot({xmin:-2,xmax:3,ymin:-5,ymax:7});
      return wrap(id,265,p.b+curve(p,x=>x*(x+1)*(x-2))+[-1,0,2].map(x=>dot(p.x(x),p.y(0))).join(''));
    }
    case 'reciprocal-graph': {
      const p=plot({xmin:-2,xmax:8,ymin:-4,ymax:6});
      return wrap(id,265,p.b+line(p.x(3),25,p.x(3),225,'stroke-dasharray="5 4"')+
        line(90,p.y(1),550,p.y(1),'stroke-dasharray="5 4"')+
        curve(p,x=>2/(x-3)+1,-2,2.999)+curve(p,x=>2/(x-3)+1,3.001,8)+
        text(p.x(3)+8,42,'x = 3',14)+text(487,p.y(1)-8,'y = 1',14));
    }
    case 'rational-hole': {
      const p=plot({xmin:-2,xmax:4,ymin:-1,ymax:5});
      return wrap(id,265,p.b+curve(p,x=>x+1)+dot(p.x(1),p.y(2),false,6)+text(p.x(1)+12,p.y(2)-9,'(1, 2) removed',15));
    }
    case 'exponential-pair': {
      const p=plot({xmin:-3,xmax:3,ymin:-.5,ymax:8,yt:[0,1,2,4,8]});
      return wrap(id,265,p.b+curve(p,x=>2**x)+curve(p,x=>2**(-x),-3,3,'stroke-dasharray="6 4"')+
        text(450,52,'2ˣ',17)+text(140,52,'(1/2)ˣ',17)+dot(p.x(0),p.y(1)));
    }
    case 'exponential-inverse': {
      const p=plot({left:200,w:230,h:230,xmin:-1,xmax:5,ymin:-1,ymax:5});
      return wrap(id,285,p.b+line(p.x(-1),p.y(-1),p.x(5),p.y(5),'stroke-dasharray="3 4"')+
        curve(p,x=>2**x)+curve(p,x=>Math.log2(x),.001,5,'stroke-dasharray="7 3"')+
        text(445,67,'solid: 2ˣ',15)+text(445,95,'dashed: log₂x',15));
    }
    case 'log-scale': {
      let b='';
      for(let row=0;row<2;row++){
        const y=55+95*row;b+=line(90,y,550,y);
        [0,1,2,3].forEach((i)=>{const x=90+i*153.333;b+=line(x,y-5,x,y+5)+text(x,y+27,row?[1,10,100,1000][i]:i,16,'text-anchor="middle"');});
        b+=text(320,y-21,row?'logarithmic: multiply by 10':'linear: add 1',17,'text-anchor="middle"');
      }
      return wrap(id,210,b);
    }
    case 'unit-circle': {
      const cx=320,cy=125,r=90,px=cx+r/2,py=cy-r*Math.sqrt(3)/2;
      return wrap(id,265,circle(cx,cy,r)+line(195,cy,445,cy)+line(cx,15,cx,235)+
        line(cx,cy,px,py)+line(px,py,px,cy,'stroke-dasharray="4 3"')+dot(px,py)+
        text(px+10,py-7,'(cos θ, sin θ)',16)+text(cx+17,cy-12,'θ',18)+
        text(343,cy+20,'cos θ',15)+text(px+12,90,'sin θ',15)+
        text(419,cy+6,'1',15)+text(213,cy+17,'−1',15)+text(cx+8,38,'1',15)+text(cx+8,227,'−1',15));
    }
    case 'trig-graphs': {
      let b='';
      for(let i=0;i<3;i++){
        const min=i===2?-Math.PI:0,max=i===2?Math.PI:2*Math.PI;
        const p=plot({left:38+i*210,top:35,w:160,h:145,xmin:min,xmax:max,ymin:i===2?-2.5:-1.3,ymax:i===2?2.5:1.3,xt:[],yt:i===2?[-2,0,2]:[-1,0,1]});
        b+=p.b+text(118+i*210,20,['sine','cosine','tangent'][i],17,'text-anchor="middle"');
        if(i<2){
          b+=curve(p,i===0?Math.sin:Math.cos)+text(p.x(Math.PI),p.y(0)+17,'π',13,'text-anchor="middle"')+text(p.x(2*Math.PI),p.y(0)+17,'2π',13,'text-anchor="middle"');
        }else{
          for(const x of [-Math.PI/2,Math.PI/2])b+=line(p.x(x),35,p.x(x),180,'stroke-dasharray="4 3"');
          b+=curve(p,Math.tan,min,-Math.PI/2-.001)+curve(p,Math.tan,-Math.PI/2+.001,Math.PI/2-.001)+curve(p,Math.tan,Math.PI/2+.001,max);
          b+=text(p.x(-Math.PI/2),202,'−π/2',12,'text-anchor="middle"')+text(p.x(Math.PI/2),202,'π/2',12,'text-anchor="middle"');
        }
      }
      return wrap(id,225,b);
    }
    case 'triangle-labels': return wrap(id,245,
      poly([[160,190],[490,190],[340,45]],pale)+text(140,210,'C',19)+text(496,210,'B',19)+text(335,30,'A',19)+
        text(324,214,'a',21)+text(235,113,'b',21)+text(427,113,'c',21));
    case 'ambiguous-triangles': {
      const A=[100,210],C=[324,210],short=4*Math.sqrt(3)-3,long=4*Math.sqrt(3)+3;
      const pos=c=>[100+28*c*Math.cos(Math.PI/6),210-14*c],B1=pos(long),B2=pos(short);
      return wrap(id,275,`<path d="M184,210 A140,140 0 0 1 464,210" fill="none" stroke="${ink}" stroke-dasharray="4 4" opacity=".4"/>`+
        poly([A,B1,C],pale)+line(...B2,...C,'stroke-dasharray="6 3"')+dot(...B1)+dot(...B2)+
        text(80,228,'A')+text(330,232,'C')+text(B1[0]+10,B1[1]-10,'B₁')+text(B2[0]-24,B2[1]-10,'B₂')+
        text(134,204,'30°',16)+text(212,239,'b = 8',17,'text-anchor="middle"')+
        text(350,142,'a = 5',16)+text(244,177,'a = 5',16));
    }
    case 'reflected-route': {
      const p=plot({left:110,w:400,h:230,xmin:-1,xmax:7,ymin:-5,ymax:5,xt:[0,2,4,6],yt:[-4,-2,0,2,4]});
      const A=[p.x(0),p.y(2)],B=[p.x(6),p.y(4)],R=[p.x(6),p.y(-4)],P=[p.x(2),p.y(0)];
      return wrap(id,290,p.b+line(...A,...P)+line(...P,...B)+line(...A,...R,'stroke-dasharray="6 4"')+line(...B,...R,'stroke-dasharray="3 5"')+
        [A,B,R,P].map(z=>dot(...z)).join('')+text(A[0]-15,A[1]-10,'A')+text(B[0]+9,B[1]-7,'B')+text(R[0]+9,R[1]+6,'B′')+text(P[0]+8,P[1]-9,'P'));
    }
    case 'three-side-fence': return wrap(id,255,
      line(85,35,555,35,'style="stroke-width:6;opacity:.5"')+text(320,23,'wall',17,'text-anchor="middle"')+
      line(170,35,170,195)+line(470,35,470,195)+line(170,195,470,195)+
        text(150,120,'x',21)+text(482,120,'x',21)+text(320,223,'100 − 2x',19,'text-anchor="middle"'));
    default:throw new Error(`Unknown figure ${id}`);
  }
}

export function coverArt(){
  const p=plot({left:340,top:35,w:235,h:210,xmin:-2,xmax:4,ymin:-2,ymax:5,xt:[],yt:[]});
  return wrap('cover',300,
    poly([[50,225],[245,225],[245,80]],pale)+rightMark(245,225)+
    text(147,251,'geometry',18,'text-anchor="middle"')+
    p.b+curve(p,x=>(x-1)**2-1)+text(457,277,'coordinates → functions',17,'text-anchor="middle"'));
}
