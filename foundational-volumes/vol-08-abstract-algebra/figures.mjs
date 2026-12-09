// Original explanatory SVG diagrams for the abstract algebra volume.
// Diagrams illustrate definitions and finite examples; they are not proofs.
const ink='#234654',accent='#487e94',pale='#edf3f5',blue='#cbdfe8',warm='#d9a441',green='#5d8a6b',red='#a85d50';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
const T=(x,y,s,size=15,anchor='middle',fill=ink,weight='400')=>`<text x="${x}" y="${y}" fill="${fill}" font-size="${size}" font-weight="${weight}" text-anchor="${anchor}" font-family="Arial,sans-serif">${esc(s)}</text>`;
const line=(x,y,a,b,extra='')=>`<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${ink}" stroke-width="1.5" ${extra}/>`;
const rect=(x,y,w,h,fill=pale,extra='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="3" fill="${fill}" stroke="${ink}" ${extra}/>`;
function arrow(x,y,a,b,color=accent,width=2){
 const theta=Math.atan2(b-y,a-x),r=8;
 return `<path d="M${x},${y} L${a},${b} M${(a-r*Math.cos(theta-.45)).toFixed(1)},${(b-r*Math.sin(theta-.45)).toFixed(1)} L${a},${b} L${(a-r*Math.cos(theta+.45)).toFixed(1)},${(b-r*Math.sin(theta+.45)).toFixed(1)}" fill="none" stroke="${color}" stroke-width="${width}"/>`;
}
const dot=(x,y,color=accent,r=5)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${color}"/>`;
const wrap=(id,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 ${h}" role="img" aria-labelledby="title-${id}" style="font-family:Arial,sans-serif"><title id="title-${id}">${esc(id.replaceAll('-',' '))}</title>${s}</svg>`;
function node(x,y,label,r=22,fill='#ffffff',color=ink){
 return `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${color}" stroke-width="1.8"/>`+T(x,y+6,label,14,'middle',ink,'700');
}
function box(x,y,w,h,label,sub='',fill=pale){
 return rect(x,y,w,h,fill)+T(x+w/2,y+h/2+(sub?-4:5),label,15,'middle',ink,'700')+(sub?T(x+w/2,y+h/2+17,sub,11,'middle',accent):'');
}
function cayley(labels,op){
 const cell=58,h=34,x0=165,y0=26;
 let s='';
 s+=T(x0-24,y0+22,'·',16,'middle',ink,'700');
 labels.forEach((c,j)=>{s+=rect(x0+j*cell,y0,cell,h,blue)+T(x0+j*cell+cell/2,y0+23,c,15,'middle',ink,'700');});
 labels.forEach((r,i)=>{
   s+=rect(x0-cell,y0+(i+1)*h,cell,h,blue)+T(x0-cell/2,y0+(i+1)*h+23,r,15,'middle',ink,'700');
   labels.forEach((c,j)=>{s+=rect(x0+j*cell,y0+(i+1)*h,cell,h,'#ffffff')+T(x0+j*cell+cell/2,y0+(i+1)*h+23,op(r,c),14);});
 });
 const W=x0+labels.length*cell+30,H=y0+(labels.length+1)*h+18;
 return {svg:s,W,H};
}

export function figure(id){
 let s='',h=250;
 switch(id){
 case 'equivalence-partition': {
  h=235;
  s=rect(35,45,570,160,'#ffffff')+T(320,32,'one set, four disjoint classes covering everything',13,'middle',accent);
   s+=rect(50,70,128,105,'#eaf1f4')+rect(192,70,128,105,blue)+rect(334,70,128,105,'#f7ecd2')+rect(476,70,128,105,'#e6efe7');
   s+=T(114,110,'[0]',16,'middle',ink,'700')+T(114,136,'0, 4, 8, \u2026',12)+T(114,160,'residue 0 mod 4',11,'middle',accent);
   s+=T(256,110,'[1]',16,'middle',ink,'700')+T(256,136,'1, 5, 9, \u2026',12)+T(256,160,'residue 1 mod 4',11,'middle',accent);
   s+=T(398,110,'[2]',16,'middle',ink,'700')+T(398,136,'2, 6, 10, \u2026',12)+T(398,160,'residue 2 mod 4',11,'middle',accent)+T(540,110,'[3]',16,'middle',ink,'700')+T(540,136,'3, 7, 11, \u2026',12)+T(540,160,'residue 3 mod 4',11,'middle',accent);
  s+=T(320,218,'disjoint  ·  cover all  ·  each element in exactly one class',13);break;
 }
 case 'function-mapping': {
  h=250;
  s+=rect(40,55,180,110,'#ffffff')+rect(420,55,180,110,'#ffffff');
  s+=T(130,85,'domain A',15,'middle',ink,'700')+T(130,112,'a',14,'middle',ink,'700')+T(130,138,'b',14,'middle',ink,'700')+T(130,152,'c',14,'middle',ink,'700');
  s+=T(510,85,'codomain B',15,'middle',ink,'700')+T(510,112,'1',14,'middle',ink,'700')+T(510,138,'2',14,'middle',ink,'700')+T(510,152,'3',14,'middle',ink,'700');
  s+=arrow(225,112,415,112)+arrow(225,138,415,138)+arrow(225,152,415,152);
  s+=T(320,195,'each input: exactly one output',14)+T(320,222,'injective? surjective? bijective? — check separately',12,'middle',accent);break;
 }
 case 'modular-clock': {
  h=260;const cx=220,cy=135,r=95;
  s=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#ffffff" stroke="${ink}" stroke-width="1.8"/>`;
  for(let k=0;k<12;k++){const a=Math.PI/2-k*Math.PI/6;const x=cx+r*Math.cos(a),y=cy-r*Math.sin(a);s+=dot(x,y,accent,3)+T(x,y-12,String(k%12),13,'middle',ink,'700');}
  s+=arrow(cx,cy,cx+r*0.62*Math.cos(0.6),cy-r*0.62*Math.sin(0.6),warm,3);
  s+=T(455,80,'Z₁₂: add going round the clock',16,'start',ink,'700');
  s+=T(455,112,'4 + 5 = 9',15,'start');
  s+=T(455,140,'8 + 7 = 15 ≡ 3 (mod 12)',15,'start');
  s+=T(455,175,'−2 ≡ 10 (mod 12)',15,'start');
  s+=T(455,210,'only remainders 0,…,11 remain',12,'start',accent);break;
 }
 case 'cayley-z4': {
  const {svg}=cayley(['0','1','2','3'],(a,b)=>String((+a+ +b)%4));h=190;s=svg+T(430,55,'addition mod 4',13,'start',accent);break;
 }
 case 'dihedral-square': {
  h=250;const cx=200,cy=125;
  s+=rect(cx-82,cy-82,164,164,pale)+T(cx,cy+5,'square',14,'middle',ink,'700');
  s+=node(cx-82,cy-82,'A',17,warm)+node(cx+82,cy-82,'B',17)+node(cx+82,cy+82,'C',17)+node(cx-82,cy+82,'D',17);
  s+=arrow(cx-70,cy-95,cx+55,cy-95,warm)+T(cx,cy-105,'rotation r: A→B→C→D→A',12,'middle',warm,'700');
  s+=T(455,85,'D₄: symmetries of the square',16,'start',ink,'700');
  s+=T(455,115,'4 rotations',14,'start')+T(455,142,'4 reflections',14,'start')+T(455,175,'8 elements; r s ≠ s r',13,'start',accent);break;
 }
 case 'subgroup-lattice-z12': {
  h=300;s='';
  // nodes labelled by order; generator notes placed clear of edges
  s+=node(320,58,'1');s+=T(320,28,'order 1: {0}',11,'middle',accent);
  s+=node(200,125,'2');s+=T(200,92,'⟨6⟩',12,'middle',ink,'700');
  s+=node(440,125,'3');s+=T(440,92,'⟨4⟩',12,'middle',ink,'700');
  s+=node(130,195,'4');s+=T(130,162,'⟨3⟩',12,'middle',ink,'700');
  s+=node(320,195,'6');s+=T(320,162,'⟨2⟩',12,'middle',ink,'700');
  s+=node(510,195,'12');s+=T(510,162,'whole group',12,'middle',ink,'700');
  s+=line(290,72,225,108)+line(350,72,415,108);
  s+=line(225,140,165,178)+line(262,140,300,178)+line(415,140,475,178)+line(380,140,340,178);
   s+=line(150,208,320,250)+line(320,250,490,208); // cover edges 4<12 and 6<12 routed below the row
   s+=T(320,268,'subgroups of Z\u2081\u2082 ordered by inclusion \u2014 every order dividing 12 appears',13);
   s+=T(320,286,'(orders: 1, 2, 3, 4, 6, 12)',11,'middle',accent);break;
 }
 case 'coset-partition': {
  h=250;
  const cols=['#eaf1f4',blue,'#f7ecd2'];
  const labels=['H = {0,2}','1+H = {1,3}','G = H ⊔ (1+H)'];
  for(let i=0;i<3;i++){s+=rect(50+i*200,55,165,130,cols[i])+T(132+i*200,100,labels[i],14,'middle',ink,'700')+(i<2?T(132+i*200,130,i===0?'{0, 2}':'{1, 3}',13):T(132+i*200,130,'|G| = |H| · index',13));}
  s+=T(320,225,'G = Z₄, H = ⟨2⟩: two left cosets, each the size of H',13);break;
 }
 case 'quotient-map': {
  h=245;
  s+=box(40,45,170,66,'G','group')+box(430,45,170,66,'G/N','cosets gN');
  s+=arrow(215,78,425,78,warm,3)+T(320,62,'π : g ↦ gN',15,'middle',warm,'700')+T(320,100,'surjective homomorphism',12,'middle',accent);
  s+=T(320,150,'kernel = N  (the coset sent to the identity)',13);
  s+=T(320,180,'elements in the same coset have the same image',13);
  s+=T(320,215,'G/ker φ ≅ im φ — the first isomorphism theorem',12,'middle',accent);break;
 }
 case 'homomorphism-kernel': {
  h=250;
  s+=box(35,70,165,70,'G','φ')+box(440,70,165,70,'H','φ');
  s+=arrow(205,105,435,105,warm,3)+T(320,92,'φ(ab) = φ(a)φ(b)',15,'middle',warm,'700');
  s+=rect(255,160,130,55,pale)+T(320,188,'ker φ ⊲ G',14,'middle',ink,'700');
  s+=T(320,235,'normal  ·  image is a subgroup  ·  φ(e)=e always',12,'middle',accent);break;
 }
 case 'permutation-cycle': {
  h=255;const pts=[[160,70],[300,55],[410,120],[360,210],[210,225],[95,150]];
  const labels=['1','2','3','4','5','6'];
  s='';
  for(let i=0;i<6;i++){if(i===2||i===5) continue; const [x,y]=pts[i],[x2,y2]=pts[(i+1)%6];s+=arrow(x+16*Math.cos(Math.atan2(y2-y,x2-x)),y+16*Math.sin(Math.atan2(y2-y,x2-x)),x2-20*Math.cos(Math.atan2(y2-y,x2-x)),y2-20*Math.sin(Math.atan2(y2-y,x2-x)), i<3?warm:accent, i<3?3:2);} // chains 1->2->3 and 4->5->6; closing arrows below make two rings, no 3->4 or 6->1 arrows
   {const [x,y]=pts[2],[x2,y2]=pts[0];s+=arrow(x+16*Math.cos(Math.atan2(y2-y,x2-x)),y+16*Math.sin(Math.atan2(y2-y,x2-x)),x2-20*Math.cos(Math.atan2(y2-y,x2-x)),y2-20*Math.sin(Math.atan2(y2-y,x2-x)),warm,3);} // 3->1 closes (123)
   {const [x,y]=pts[5],[x2,y2]=pts[3];s+=arrow(x+16*Math.cos(Math.atan2(y2-y,x2-x)),y+16*Math.sin(Math.atan2(y2-y,x2-x)),x2-20*Math.cos(Math.atan2(y2-y,x2-x)),y2-20*Math.sin(Math.atan2(y2-y,x2-x)),accent,2);} // 6->4 closes (456)
  pts.forEach(([x,y],i)=>{s+=node(x,y,labels[i],20,i<3?'#f7ecd2':'#ffffff');});
  s+=T(320,28,'cycle (1 2 3) and cycle (4 5 6) drawn as rings',13,'middle',accent);
  s+=T(500,120,'(123)(456)',15,'start',ink,'700')+T(500,148,'disjoint cycles commute',12,'start');break;
 }
 case 'parity': {
  h=240;
  s+=box(40,70,170,70,'even','Aₙ')+box(430,70,170,70,'odd','outside Aₙ');
  s+=arrow(215,105,425,105,warm,2)+T(320,92,'multiply by a transposition',13,'middle',warm,'700');
  s+=rect(200,165,240,45,pale)+T(320,193,'sign:  +1  /  −1',15,'middle',ink,'700');
  s+=T(320,228,'parity is a homomorphism Sₙ → {±1}',12,'middle',accent);break;
 }
 case 'orbit-stabiliser': {
  h=255;
  s+=rect(45,55,240,150,'#eaf1f4')+rect(355,55,240,150,'#f7ecd2');
  s+=T(165,85,'one orbit',15,'middle',ink,'700')+T(165,115,'{g·x : g ∈ G}',13)+T(165,145,'size = |G| / |Stab(x)|',13,'middle',accent);
  s+=T(475,85,'stabiliser of x',15,'middle',ink,'700')+T(475,115,'{g : g·x = x}',13)+T(475,145,'a subgroup (maybe trivial)',12);
  s+=arrow(290,130,350,130,warm,2)+T(320,115,'orbit–stabiliser',11,'middle',warm,'700');
  s+=T(320,228,'Example: D₄ acting on vertices — orbit size 4, stabiliser size 2, |D₄| = 8',12,'middle',accent);break;
 }
 case 'direct-product-grid': {
  h=250;
  for(let i=0;i<3;i++)for(let j=0;j<4;j++){s+=rect(120+j*62,50+i*48,58,42, (i+j)%2?blue:pale)+T(120+j*62+29,50+i*48+27,`${j},${i}`,12);}
  s+=T(245,30,'Z₄ × Z₃: 12 pairs',13,'middle',accent);
  s+=T(500,95,'componentwise:',14,'start',ink,'700')+T(500,125,'(a,b)+(c,d)',14,'start')+T(500,155,'= (a+c, b+d)',14,'start');
  s+=T(320,225,'each coordinate lives its own life — orders are lcms',13);break;
 }
 case 'zero-divisors': {
  h=235;
  s+=box(40,60,180,70,'Z₆','2 · 3 = 0 mod 6')+box(420,60,180,70,'F₃ = Z₃','no zero divisors');
  s+=arrow(225,95,415,95,warm,2)+T(320,80,'2 · 3 ≡ 0',14,'middle',red,'700');
  s+=T(130,160,'2, 3 are zero divisors',13,'middle',red)+T(510,160,'field: only 0 · x = 0',13,'middle',green);
  s+=T(320,205,'a domain forbids the left picture; a field also inverts every non-zero element',12,'middle',accent);break;
 }
 case 'ideal-quotient': {
  h=250;
  s+=box(45,55,165,66,'R','ring')+box(250,150,165,66,'R/I','cosets r+I')+box(445,55,150,66,'I','ideal');
  s+=arrow(180,135,275,155,accent,2)+arrow(475,135,400,165,warm,2);
  s+=T(320,105,'quotient map π(r) = r + I',14,'middle',ink,'700');
  s+=T(320,238,'maximal ideal ⇔ quotient is a field  ·  prime ideal ⇔ quotient is a domain',12,'middle',accent);break;
 }
 case 'factor-tree': {
  h=255;
  s+=box(260,35,120,52,'x⁴ − 5x² + 4','');
  s+=arrow(290,92,210,135)+arrow(302,166,338,166); // top -> quadratics, then quadratics -> fully split
  s+=box(120,140,180,52,'(x²−1)(x²−4)','');
  s+=box(340,140,180,52,'(x−1)(x+1)(x−2)(x+2)','');
  s+=T(210,225,'step 1: quadratics',12,'middle',accent)+T(430,225,'fully split over ℤ',12,'middle',accent);break;
 }
 case 'extension-tower': {
  h=272;
  const levels=['ℚ(√2, √3)  degree 4 over ℚ','ℚ(√2)  degree 2 over ℚ(√2)','ℚ','degree 2'];
  // draw tower bottom-up
  s+=rect(170,45,300,52,pale)+T(320,78,'ℚ(√2, √3)',15,'middle',ink,'700');
  s+=rect(170,115,300,52,blue)+T(320,148,'ℚ(√2)',15,'middle',ink,'700');
  s+=rect(170,185,300,52,'#f7ecd2')+T(320,218,'ℚ',15,'middle',ink,'700');
  s+=arrow(320,110,320,102,accent)+arrow(320,180,320,172,accent);
  s+=T(500,80,'[top : ℚ] = 4',13,'start')+T(500,140,'each step: adjoin one root',12,'start',accent)+T(500,205,'degrees multiply',13,'start');
  s+=T(320,258,'degrees multiply up a tower:  [k(θ):ℚ] = [k(θ):k]·[k:ℚ]',12,'middle',accent);break;
 }
 case 'finite-field-f4': {
  h=260;
  const pts=[[180,70],[330,60],[430,140],[360,225],[195,225],[95,140]];
  const labs=['0','1','ω','ω²','ω+1','1+ω²'];
  // simpler: show F2[x]/(x^2+x+1) elements as pairs
  s='';
  const elems=[['0','(0,0)'],['1','(1,0)'],['ω','(0,1)'],['ω²=ω+1','(1,1)']];
  elems.forEach(([a,b],i)=>{const x=70+i*150;s+=node(x+55,105,a,30,i===0?'#f7ecd2':'#ffffff')+T(x+55,165,b,12,'middle',accent);});
  s+=T(320,60,'𝔽₄ = 𝔽₂[x] / (x² + x + 1) — four elements a + bω, ω² = ω + 1',13,'middle',accent);
  s+=T(320,205,'× table: ω·ω = ω², ω·ω² = 1, every non-zero element invertible',13);
  s+=T(320,232,'the multiplicative group 𝔽₄ˣ is cyclic of order 3',12,'middle',accent);break;
 }
 case 'hamming-cube': {
  h=260;
  const pts=[[150,70],[300,55],[410,115],[330,200],[180,215],[85,140]];
  s='';
  const labs=['000','001','010','011','100','101'];
  // draw cube-like graph with 7 codewords schematic
  const P=[[140,80],[270,60],[400,110],[330,210],[170,220],[90,150],[460,180]];
  const L=['0000000','1010101','0110011','1110000','1100110','0100101','1001100']; // all genuine Hamming(7,4) codewords for the book's H (syndrome 0)
  const E=[[0,1],[1,2],[2,5],[5,3],[3,4],[4,0],[6,2],[6,4]];
  E.forEach(([a,b])=>{s+=line(P[a][0],P[a][1],P[b][0],P[b][1],'stroke="#487e94"');});
  P.forEach(([x,y],i)=>{s+=`<circle cx="${x}" cy="${y}" r="24" fill="#ffffff" stroke="${ink}" stroke-width="1.6"/>`+T(x,y+4,L[i],10,'middle',ink,'700');});
  s+=T(320,30,'Hamming codewords (schematic): distance at least 3 apart',13,'middle',accent);
  s+=T(320,250,'any single-bit error lands closer to the sent codeword than to any other',12,'middle',accent);break;
 }
 case 'rsa-flow': {
  h=250;
  s+=box(35,70,150,66,'message m','0 ≤ m < n')+box(245,70,150,66,'c = mᵉ mod n','encrypt')+box(445,70,160,66,'m = cᵈ mod n','decrypt with d');
  s+=arrow(190,103,240,103,warm,3)+arrow(400,103,440,103,green,3);
  s+=T(215,92,'e',13,'middle',warm,'700')+T(420,92,'d',13,'middle',green,'700');
  s+=T(320,175,'ed ≡ 1 (mod φ(n))  ·  φ(n) = (p−1)(q−1) kept secret',13);
  s+=T(320,205,'security rests on factoring n; textbook RSA alone is not secure encryption',12,'middle',red);break;
 }
 case 'crystallography': {
  h=258;
  // square tiling with rotations/reflections hint
  for(let i=0;i<4;i++)for(let j=0;j<3;j++){
    const x=70+i*120,y=45+j*62;
    s+=rect(x,y,104,50,pale,'stroke="#487e94"')+T(x+52,y+30,(i+j)%2?'◇':'□',16,'middle',accent);
  }
  s+=T(320,242,'wallpaper symmetry: translations + point group (here square symmetries)',12,'middle',accent);break;
 }
 case 'invariant-lens': {
  h=250;
  s+=box(45,70,170,70,'object','group / ring / field')+box(430,70,170,70,'invariants','order, parity, degree…');
  s+=arrow(220,105,425,105,warm,3)+T(320,92,'homomorphism',14,'middle',warm,'700');
  s+=T(320,175,'isomorphic objects share invariants; different invariants prove non-isomorphic',13);
  s+=T(320,205,'same invariants do not always prove isomorphic — check the structure, not one number',12,'middle',accent);break;
 }
 case 'structure-ladder': {
  h=250;
  s+=box(240,35,160,52,'ℤ','')+box(70,130,160,52,'groups','additive')+box(250,130,160,52,'rings','+ ·')+box(430,130,150,52,'fields','÷ allowed');
  s+=arrow(270,92,170,125)+arrow(320,92,330,125)+arrow(370,92,470,125);
  s+=T(320,225,'one set, more operations, more laws — and more to check',13);break;
 }
 case 'structure-map': {
  h=250;
  s+=box(240,35,160,52,'ℤ','')+box(70,130,160,52,'groups','additive')+box(250,130,160,52,'rings','+ ·')+box(430,130,150,52,'fields','÷ allowed');
  s+=arrow(270,92,170,125)+arrow(320,92,330,125)+arrow(370,92,470,125);
  s+=T(320,225,'one set, more operations, more laws — and more to check',13);break;
 }
 default: {
  s=`<rect x="20" y="20" width="600" height="200" fill="${pale}" stroke="${accent}"/>`+T(320,130,`Missing figure ${esc(id)}`,16);h=240;
 }
 }
 return wrap(id,h,s);
}

export function coverArt(){
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" role="img" aria-label="Symmetry group of a square beside a clock of residues">
 <rect width="640" height="300" fill="#f1f5f6"/>
 <rect x="70" y="55" width="190" height="190" fill="none" stroke="#234654" stroke-width="3"/>
 <circle cx="70" cy="55" r="10" fill="#d9a441"/><circle cx="260" cy="55" r="10" fill="#487e94"/><circle cx="260" cy="245" r="10" fill="#5d8a6b"/><circle cx="70" cy="245" r="10" fill="#a85d50"/>
 <path d="M70 55 L260 245 M260 55 L70 245" stroke="#487e94" stroke-width="1.5" stroke-dasharray="5 4"/>
 <text x="165" y="282" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#566570">symmetry</text>
 <circle cx="460" cy="150" r="88" fill="#ffffff" stroke="#234654" stroke-width="2"/>
 <text x="460" y="140" text-anchor="middle" font-family="Arial,sans-serif" font-size="22" fill="#234654">0 1 2 … 11</text>
 <text x="460" y="175" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#487e94">residues mod 12</text>
 <text x="460" y="282" text-anchor="middle" font-family="Arial,sans-serif" font-size="14" fill="#566570">structure</text>
 </svg>`;
}
