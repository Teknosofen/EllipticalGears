const fs=require('fs'),d=require('docx');const {Paragraph:Pg,TextRun:R,Math:M,MathRun:m,MathFraction:F,MathSubScript:Sb,MathSuperScript:Su,MathRadical:Q,Table,TableRow,TableCell,WidthType:W,AlignmentType:Al}=d;
const p=(t,o={})=>new Pg({spacing:{after:140,line:290},...o,children:t.split('*').map((x,i)=>new R({text:x,bold:i%2==1}))});
const h=t=>new Pg({heading:d.HeadingLevel.HEADING_1,children:[new R(t)]}),h2=t=>new Pg({heading:d.HeadingLevel.HEADING_2,children:[new R(t)]});
const li=t=>p(t,{numbering:{reference:'b',level:0},spacing:{after:70,line:280}}),nl=t=>p(t,{numbering:{reference:'n',level:0},spacing:{after:70,line:280}});
const eq=(...c)=>new Pg({alignment:Al.CENTER,spacing:{before:80,after:160},children:[new M({children:c.map(x=>typeof x=='string'?new m(x):x)})]});
const r=x=>new m(x),sb=(a,b)=>new Sb({children:[r(a)],subScript:[r(b)]}),fr=(a,b)=>new F({numerator:a.map(x=>typeof x=='string'?r(x):x),denominator:b.map(x=>typeof x=='string'?r(x):x)});
let fn=0;const fig=(f,w,cap,alt)=>{const b=fs.readFileSync(f),H=Math.round(w*b.readUInt32BE(20)/b.readUInt32BE(16));fn++;return[new Pg({alignment:Al.CENTER,keepNext:true,spacing:{before:80,after:40},children:[new d.ImageRun({type:'png',data:b,transformation:{width:w,height:H},altText:{name:f,title:'Figur '+fn,description:alt}})]}),new Pg({alignment:Al.CENTER,spacing:{after:200},children:[new R({text:`Figur ${fn}. ${cap}`,size:20,color:'444444'})]})]};
const tb=(w,rows)=>new Table({columnWidths:w,width:{size:w.reduce((a,b)=>a+b),type:W.DXA},rows:rows.map((x,i)=>new TableRow({tableHeader:!i,cantSplit:true,children:x.map((c,j)=>new TableCell({width:{size:w[j],type:W.DXA},margins:{top:60,bottom:60,left:100,right:100},shading:i?undefined:{type:d.ShadingType.CLEAR,fill:'E3ECEC'},children:[new Pg({keepNext:i<rows.length-1,alignment:j?Al.RIGHT:Al.LEFT,children:[new R({text:c,bold:!i})]})]}))}))}),gap=()=>new Pg({spacing:{after:120},children:[]});
const st=(s,b,a)=>({run:{font:'Calibri',size:s,bold:true,color:'1B4A50'},paragraph:{spacing:{before:b,after:a},keepNext:true}});
const body=[
new Pg({heading:d.HeadingLevel.TITLE,children:[new R('Geometrin bakom två elliptiska kugghjulsmodeller')]}),
p('Båda modellerna bygger på samma egenskap hos ellipsen: två likadana ellipser som roterar kring var sin brännpunkt rullar mot varandra utan att glida, med fast avstånd mellan axlarna. Farten växlar däremot hela tiden. Modellerna använder detta på olika sätt:'),
li('*Lobkedjan* har fem hjul med en till fem lober. Hjulen är olika stora men passar ändå ihop.'),
li('*De staplade ellipserna* är tre par äkta ellipser i olika storlek, där paren delar axel och fartväxlingarna multipliceras.'),
h('1. Grunden: två ellipser som rullar'),
p('Avståndet r från brännpunkten till ellipsens kant beror på vinkeln θ, räknad från den punkt som ligger längst bort. Här är a halva långaxeln och e excentriciteten, alltså hur utdragen ellipsen är. Båda modellerna har e = 0,4.'),
eq('r(θ) = ',fr(['a(1 − ',new Su({children:[r('e')],superScript:[r('2')]}),')'],['1 − e cos θ'])),
p('Summan av avstånden från en punkt på ellipsen till de två brännpunkterna är alltid 2a. Därför blir axelavståndet 2a i varje läge: när det ena hjulet når ut långt når det andra ut precis så mycket kortare. Farten bestäms av förhållandet mellan radierna:'),
eq(fr([sb('ω','2')],[sb('ω','1')]),' = ',fr(['r'],['2a − r'])),
p('Med e = 0,4 varierar kvoten mellan 0,43 och 2,33. De gränserna är (1 − e)/(1 + e) och (1 + e)/(1 − e).'),
...fig('f1.png',590,'Samma ellipspar i tre lägen. Kontaktpunkten flyttar sig, men axelavståndet är alltid 23,5 mm.','Två ellipser i tre rotationslägen med radierna utritade mellan axlarna'),
h('2. Kuggarna'),
p('Kurvan som hjulen rullar på kallas delningskurva. Kuggarna läggs ut längs den i båda modellerna så här:'),
nl('Kurvan mäts i båglängd, inte i vinkel. Då blir alla kuggar lika breda trots att radien varierar.'),
nl('Omkretsen väljs till ett helt antal kuggar: omkretsen är N · π · modulen. Modulen är 1,5 mm, så varje kugge med lucka tar 4,71 mm.'),
nl('Antalet kuggar per ellips, eller per lob, är udda. Då hamnar en kugge längst ut och en lucka längst in, och de möts alltid.'),
nl('Ett tänkt runt skärhjul med 20 kuggar rullas runt kurvan i steg om 0,12 mm. Allt det sveper över tas bort. Det som blir kvar är kuggformen.'),
...fig('f2.png',370,'Skärhjulet (grått) rullar runt delningskurvan (streckad) och formar kuggarna.','Kugghjul med skärhjulets konturer i flera lägen runt om'),
p('Ingreppsvinkeln är 25 grader. Kuggen når 1,5 mm utanför delningskurvan och luckan 1,875 mm innanför, så att topp och botten inte tar i varandra. Skärhjulets kuggar är gjorda något för breda, vilket ger det spel som en 3D-utskrift behöver.'),
h('3. Variant 1: lobkedjan'),
p('Vanliga ellipser av olika storlek passar inte ihop. Lösningen är att behålla ellipsens vågrörelse men lägga den runt en större cirkel, flera gånger per varv.'),
p('Skriv ellipsens radie som ett medelvärde plus en våg g(s), där s är sträckan längs kanten. Hjulet med n lober får samma våg men en större grundradie:'),
eq(sb('r','n'),'(s) = ',sb('R','n'),' + g(s)'),
p('Vågen är spegelvänd efter en halv lob: g(s + L/2) = −g(s), där L är lobens längd. När ett hjul har en topp har grannen alltså en lika djup dal. Därför kan vilka två hjul som helst i serien kopplas ihop, och axelavståndet är summan av deras grundradier.'),
p('Grundradien väljs så att n lober fyller exakt ett varv. Varje lob ska då uppta vinkeln 2π/n:'),
eq(new d.MathIntegral({children:[fr([new Q({children:[r('1 − g′'),new Su({children:[r('(s)')],superScript:[r('2')]})]})],[sb('R','n'),' + g(s)']),r(' ds')],subScript:[r('0')],superScript:[r('L')]}),' = ',fr(['2π'],['n'])),
p('Ekvationen har ingen enkel lösning i formel, så den löses numeriskt. Varje lob har 15 kuggar och är 70,7 mm lång. Vågen går 4,7 mm upp och ner på alla hjul, vilket är anledningen till att det minsta ser mest utdraget ut.'),
tb([2100,1300,2300,1700,1600],[['Hjul','Kuggar','Grundradie (mm)','Minsta (mm)','Största (mm)'],['1 lob (ellips)','15','11,73','7,04','16,43'],['2 lober','30','22,02','17,32','26,71'],['3 lober','45','32,60','27,91','37,30'],['4 lober','60','43,27','38,58','47,97'],['5 lober','75','53,98','49,28','58,67']]),gap(),
...fig('f3.png',400,'Lobkedjan i ett läge. Siffran anger antalet lober, och de streckade delningskurvorna rullar mot varandra.','De fem hjulen i ingrepp med delningskurvor'),
p('Axelavstånden blir 33,75, 54,62, 75,88 och 97,25 mm. I snitt går det minsta hjulet fem varv per varv på det största. I ögonblicket varierar farten mellan 2,2 och 11,3 gånger det största hjulets.'),
h('4. Variant 2: staplade ellipser'),
p('Här är alla hjul äkta ellipser, och varje hjul griper i en exakt kopia av sig själv. Mellan paren sitter två hjul ihop på samma axel, i olika våningar. Alla hjul går ett varv per varv, men inte i jämn takt.'),
tb([2100,1500,2600,2800],[['Par','Kuggar','Halv långaxel a (mm)','Axelavstånd 2a (mm)'],['1 (störst)','31','24,25','48,50'],['2','27','21,12','42,24'],['3 (minst)','23','17,99','35,99']]),gap(),
p('Det sista hjulets fart är produkten av de tre parens kvoter. Hur mycket de förstärker varandra beror på hur de staplade hjulen är vridna mot varandra:'),
li('*0 grader:* alla par når sin topp samtidigt. Största farten blir 2,33³ = 12,7 gånger, minsta 0,08.'),
li('*90 grader:* topparna är förskjutna. Farten varierar mellan 0,14 och 6,9 gånger.'),
li('*180 grader:* två av paren tar ut varandra helt. Kvar blir ett enda pars variation, 0,43 till 2,33 gånger.'),
...fig('f4.png',490,'Sista hjulets fart under ett varv, vid tre vridningar. Skalan är logaritmisk.','Diagram över sista hjulets fart vid vridning 0, 90 och 180 grader'),
p('Kopplingen mellan våningarna har tolv räfflor, så vridningen ändras i steg om 30 grader. Kraften följer farten åt andra hållet: när sista hjulet går 12,7 gånger så fort krävs, utan friktion, 12,7 gånger så stort vridmoment på veven.'),
p('Storlekarna begränsas av att hjulen inte får slå i andra axlar. Det största hjulet sveper ut till 35,5 mm från sin axel, och nästa axel ligger 42,2 mm bort. Kvar blir 6,8 mm till axelns mitt, som ska rymma axelns sockel och lite luft. Därför kan storleken inte minska mycket snabbare från par till par.'),
h('5. Så kontrollerades modellerna'),
li('Hjulen vreds i små steg genom hela rörelsen i en simulering. Inget par överlappade, och avståndet mellan kuggarna höll sig mellan 0,21 och 0,23 mm.'),
li('De staplade ellipserna provades dessutom som färdiga 3D-delar, med platta, lock och vev, i 30 lägen för var och en av de tre vridningarna. Inget tog i.'),
li('Simuleringen räknar med perfekta delar. Krympning, friktion och skrivarens noggrannhet är inte med, så den verkliga passningen visar sig först i en testutskrift.')];
const lv=(f,t)=>[{level:0,format:f,text:t,alignment:Al.LEFT,style:{paragraph:{indent:{left:500,hanging:280}}}}];
const doc=new d.Document({title:'Geometrin bakom två elliptiska kugghjulsmodeller',styles:{default:{document:{run:{font:'Calibri',size:23,language:{value:'sv-SE'}}},title:st(46,0,200),heading1:st(30,320,120),heading2:st(25,200,80)}},numbering:{config:[{reference:'b',levels:lv(d.LevelFormat.BULLET,'•')},{reference:'n',levels:lv(d.LevelFormat.DECIMAL,'%1.')}]},sections:[{properties:{page:{margin:{top:1300,bottom:1200,left:1440,right:1440}}},footers:{default:new d.Footer({children:[new Pg({alignment:Al.CENTER,children:[new R({children:[d.PageNumber.CURRENT],size:20})]})]})},children:body}]});
d.Packer.toBuffer(doc).then(b=>fs.writeFileSync('Elliptiska_kugghjul_geometri.docx',b));
