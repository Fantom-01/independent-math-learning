// Original, locally generated teaching diagrams. No external visual assets.
const ink='#234654', pale='#edf2f4', blue='#cddfe6';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;');
const t=(x,y,s,size=17)=>`<text x="${x}" y="${y}" text-anchor="middle" fill="${ink}" font-size="${size}">${esc(s)}</text>`;
const l=(x,y,a,b)=>`<path d="M${x},${y} L${a},${b}" fill="none" stroke="${ink}" stroke-width="2"/>`;
const r=(x,y,w,h,fill=pale)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="5" fill="${fill}" stroke="${ink}"/>`;
const c=(x,y,label,fill=pale)=>`<circle cx="${x}" cy="${y}" r="19" fill="${fill}" stroke="${ink}"/>${t(x,y+6,label)}`;
const arrow=(x,y,a,b)=>l(x,y,a,b)+`<path d="M${a-7},${b-5} L${a},${b} L${a-7},${b+5}" fill="none" stroke="${ink}" stroke-width="2"/>`;
const wrap=(id,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-',' '))}</title>${s}</svg>`;
function grid(headers,rows,width=600){
  const cw=width/headers.length, rh=32;
  return [headers,...rows].map((row,i)=>row.map((v,j)=>r(20+j*cw,10+i*rh,cw,rh,i===0?blue:'white')+t(20+(j+.5)*cw,32+i*rh,v,16)).join('')).join('');
}
function tree(nodes,edges){return edges.map(([a,b])=>l(...nodes[a].slice(0,2),...nodes[b].slice(0,2))).join('')+nodes.map(([x,y,s])=>c(x,y,s)).join('');}
export function figure(id){
 let s='',h=180;
 switch(id){
 case 'connective-cases': h=180;s=grid(['P','Q','AND','OR'],[['T','T','T','T'],['T','F','F','T'],['F','T','F','T'],['F','F','F','F']]);break;
 case 'implication-cases': h=180;s=grid(['P','Q','P implies Q'],[['T','T','T'],['T','F','F: rule violated'],['F','T','T'],['F','F','T']]);break;
 case 'quantifier-grid': h=180;s=grid(['x \\ y','1','2','3'],[['1','true','false','false'],['2','false','true','false'],['3','false','false','true']]);break;
 case 'set-regions': h=200;s=`<circle cx="250" cy="88" r="70" fill="${blue}" fill-opacity=".65" stroke="${ink}"/><circle cx="350" cy="88" r="70" fill="${blue}" fill-opacity=".65" stroke="${ink}"/>`+t(215,90,'A only')+t(300,90,'both',14)+t(390,90,'B only')+t(320,185,'A ∪ B includes all three regions');break;
 case 'subset-choices': h=180;s=grid(['include a?','include b?','subset'],[['no','no','∅'],['yes','no','{a}'],['no','yes','{b}'],['yes','yes','{a, b}']]);break;
 case 'equivalence-classes': s=[['remainder 0','0, 3, 6, …'],['remainder 1','1, 4, 7, …'],['remainder 2','2, 5, 8, …']].map(([a,b],i)=>r(25+205*i,30,185,105)+t(117+205*i,65,a)+t(117+205*i,103,b)).join('');break;
 case 'subset-order': h=220;s=tree([[320,28,'{a,b}'],[185,110,'{a}'],[455,110,'{b}'],[320,192,'∅']],[[0,1],[0,2],[1,3],[2,3]]);break;
 case 'proof-routes': s=t(110,52,'Direct:')+c(235,45,'P')+arrow(265,45,435,45)+c(470,45,'Q')+t(115,130,'Contrapositive:')+c(235,123,'¬Q')+arrow(265,123,435,123)+c(470,123,'¬P');break;
 case 'induction-chain': h=140;s=[['P(0)',65],['P(1)',215],['P(2)',365],['P(3)',515]].map(([a,x],i)=>r(x-40,40,80,45)+t(x,69,a)+(i<3?arrow(x+45,62,x+105,62):'')).join('')+t(320,120,'base + general successor step → all natural-number cases',16);break;
 case 'invariant-jars': s=r(45,35,180,70)+t(135,77,'4 + 6 = 10')+arrow(245,70,380,70)+t(313,45,'transfer 1',15)+r(400,35,180,70)+t(490,77,'3 + 7 = 10')+t(320,153,'The total stays 10; individual counts need not.');break;
 case 'choice-tree': h=255;s=tree([[80,125,'start'],[280,65,'S1'],[280,190,'S2'],[530,25,'T1'],[530,65,'T2'],[530,105,'T3'],[530,150,'T1'],[530,190,'T2'],[530,230,'T3']],[[0,1],[0,2],[1,3],[1,4],[1,5],[2,6],[2,7],[2,8]]);break;
 case 'ordered-unordered': s=r(30,25,210,120)+t(135,65,'One committee')+t(135,110,'{A, B, C}',21)+arrow(255,85,350,85)+r(370,25,240,120)+t(490,61,'ABC   ACB   BAC')+t(490,101,'BCA   CAB   CBA')+t(490,130,'six distinct role orders',14);break;
 case 'overlap-counting': h=180;s=r(35,30,175,90)+r(230,30,175,90,blue)+r(425,30,175,90)+t(122,65,'Python only')+t(122,101,'4')+t(317,65,'Both')+t(317,101,'3')+t(512,65,'JavaScript only')+t(512,101,'2')+t(320,160,'4 + 3 + 2 = 9 distinct learners');break;
 case 'pigeonholes': s=[3,2,2].map((n,i)=>r(45+i*200,30,150,110)+Array.from({length:n},(_,j)=>c(75+i*200+j*40,80,'●',blue)).join('')).join('')+t(320,170,'7 objects / 3 boxes → some load at least 3');break;
 case 'euclidean-chain': h=180;s=grid(['a','b','remainder'],[['252','198','54'],['198','54','36'],['54','36','18'],['36','18','0 → gcd 18']]);break;
 case 'prime-factor-tree': h=235;s=tree([[320,25,'84'],[180,95,'2'],[440,95,'42'],[350,160,'2'],[530,160,'21'],[470,215,'3'],[590,215,'7']],[[0,1],[0,2],[2,3],[2,4],[4,5],[4,6]]);h=245;break;
 case 'modular-clock': h=225;s=Array.from({length:7},(_,i)=>{const a=-Math.PI/2+2*Math.PI*i/7;return c(200+85*Math.cos(a),110+85*Math.sin(a),i,i===1||i===5?blue:pale);}).join('')+t(465,85,'5 + 3 = 8')+t(465,121,'8 ≡ 1 (mod 7)')+t(465,165,'5 → 6 → 0 → 1');break;
 case 'affine-encoding': s=r(25,45,150,60)+t(100,82,'p = 7 (H)')+arrow(185,75,445,75)+t(315,50,'5p + 3 modulo 26',16)+r(460,45,155,60)+t(537,82,'c = 12 (M)')+t(320,155,'Decode: 21(12 − 3) ≡ 7 (mod 26)');break;
 case 'graph-degrees': h=225;s=tree([[160,40,'A'],[460,40,'B'],[460,170,'C'],[160,170,'D']],[[0,1],[1,2],[2,3],[3,0],[0,2]])+t(320,215,'degrees: A = 3, B = 2, C = 3, D = 2');break;
 case 'rooted-tree': case 'binary-levels': h=230;s=tree([[320,28,'R'],[170,100,'A'],[470,100,'B'],[90,180,'C'],[245,180,'D'],[395,180,'E'],[550,180,'F']],[[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]])+t(320,225,id==='binary-levels'?'depth 0: 1     depth 1: 2     depth 2: 4':'parent of C is A; root-to-C distance is 2',16);h=240;break;
 case 'fibonacci-dependencies': h=235;s=tree([[320,28,'F5'],[170,100,'F4'],[470,100,'F3'],[80,180,'F3'],[250,180,'F2'],[390,180,'F2'],[560,180,'F1']],[[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]])+t(320,225,'Repeated labels mean repeated subproblems, not new values.',16);h=240;break;
 case 'recurrence-levels': h=180;s=grid(['level','subproblems × size','level cost'],[['0','1 × 8','8'],['1','2 × 4','8'],['2','4 × 2','8'],['3 (leaves)','8 × 1','8']]);break;
 case 'search-halving': h=200;s=[8,4,2,1].map((n,i)=>r(35,15+i*46,n*50,30,blue)+t(525,37+i*46,`${n} candidates`,15)).join('');break;
 case 'growth-counts': h=150;s=grid(['n','linear: n','quadratic: n²','exponential: 2ⁿ'],[['5','5','25','32'],['10','10','100','1,024'],['20','20','400','1,048,576']]);break;
 case 'prefix-invariant': h=170;s=Array.from({length:6},(_,i)=>r(60+i*85,35,85,55,i<3?blue:'white')+t(102+i*85,68,`A[${i}]`,16)).join('')+t(187,125,'processed: sum = s')+t(357,150,'↑ next index i = 3',16)+t(485,125,'unprocessed');break;
 case 'graph-frontier': h=210;s=tree([[90,95,'S'],[300,45,'A'],[300,145,'B'],[540,45,'C'],[540,145,'D']],[[0,1],[0,2],[1,3],[2,4]])+t(90,190,'distance 0',15)+t(300,190,'distance 1',15)+t(540,190,'distance 2',15);break;
 default: throw Error(`Unknown figure ${id}`);
 }
 return wrap(id,h,s);
}
export function coverArt(){
 return wrap('cover-logic-network',210,tree([[55,105,'P'],[205,45,'Q'],[205,165,'R'],[385,105,'S'],[565,105,'✓']],[[0,1],[0,2],[1,3],[2,3],[3,4]])+t(320,208,'STATEMENTS  →  STRUCTURE  →  JUSTIFICATION',14));
}
