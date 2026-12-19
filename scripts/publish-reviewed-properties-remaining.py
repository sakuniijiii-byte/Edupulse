#!/usr/bin/env python3
"""One-shot, rendered-print review of Properties Exercises II p.13–16 and III p.17–19.

The tuples below are independently checked against the rendered page and printed grids.
A held cell has no bank card. Do not rerun this publisher after release.
"""
from pathlib import Path
import hashlib,json,re
import pymupdf
R=Path(__file__).resolve().parents[1];D=R/'data';PDF='Properties of Matter and Fluid Mechanics - Exercise (1).pdf'
SOLID='Mechanical Properties of Solids';FLUID='Mechanical Properties of Fluids'
# page: (exercise, first number, printed publisher codes, card tuples)
# card tuple: number, chapter (S/F), stem, four ordered choices, scientific check.
PAGES={
13:('ex2',10,'FL0130 FL0131 FL0135 FL0136 FL0138 FL0139 FL0205 FL0206 FL0207',[
(10,'F','A liquid film changes from 4 cm × 2 cm to 5 cm × 4 cm. Work done is 3×10⁻⁴ J. What is its surface tension?',['0.2 N/m','8.0 N/m','0.250 N/m','0.125 N/m'],'Two surfaces: ΔA=2(20−8) cm²=0.0024 m²; T=W/ΔA=0.125 N/m.'),
(11,'F','Three liquids of densities ρ₁>ρ₂>ρ₃ and equal surface tension rise to the same height in identical capillaries. How do their contact angles compare?',['π/2<θ₁<θ₂<θ₃<π','π>θ₁>θ₂>θ₃>π/2','π/2>θ₁>θ₂>θ₃≥0','0≤θ₁<θ₂<θ₃<π/2'],'Equal positive h implies cosθ∝ρ, thus θ₁<θ₂<θ₃<π/2, including possible θ₁=0.'),
(12,'S','A sphere of bulk modulus B is subjected to uniform pressure p. What is its fractional decrease in radius?',['B/(3p)','3p/B','p/(3B)','p/B'],'ΔV/V≈3Δr/r=p/B, hence Δr/r=p/(3B).'),
(13,'F','In the shown U-tube, water rises 65 mm in one arm and falls 65 mm in the other when oil is poured. Its free surface is 10 mm higher than the water free surface. What is the oil density?',['425 kg/m³','800 kg/m³','928 kg/m³','650 kg/m³'],'Oil column=130+10=140 mm; water head=130 mm; ρoil=1000×130/140≈928.6 kg/m³.'),
(14,'F','A small sphere of radius r falls through viscous liquid. How does the viscous heating rate at terminal velocity scale with r?',['r³','r²','r⁵','r⁴'],'Stokes terminal speed∝r²; drag∝rv and power Fv∝r×r⁴=r⁵.'),
(15,'S','Two wires of equal volume and material have cross sections A and 3A. If force F stretches the first by Δl, what force stretches the second by Δl?',['9F','6F','4F','F'],'Equal volume implies L₂=L₁/3; Δl=FL/(AY), so F₂/F₁=(A₂/A₁)(L₁/L₂)=9.'),
(16,'F','A soap bubble of radius 1 mm has surface tension 2.5×10⁻² N/m. At what water depth is the hydrostatic gauge pressure equal to its excess pressure? Take ρ=10³ kg/m³, g=10 m/s².',['100 cm','10 cm','1 cm','0.5 cm'],'4T/r=100 Pa=ρgh; h=0.01 m=1 cm.'),
(17,'S','A mass M stretches a long wire from length L to L+l. What elastic potential energy is stored?',['Mgl','MgL','½Mgl','½MgL'],'Linear elastic loading stores half the final force times extension: U=Mgl/2.'),
(18,'F','An open tank is filled to 2 m depth and has a 2 mm² hole near its bottom. With g=10 m/s², what is the approximate initial volume flow rate?',['12.6×10⁻⁶ m³/s','8.9×10⁻⁶ m³/s','2.23×10⁻⁶ m³/s','6.4×10⁻⁶ m³/s'],'Torricelli: v=√(2gh)=√40≈6.32 m/s; Av≈12.6×10⁻⁶ m³/s.')]),
14:('ex2',19,'FL0208 FL0209 FL0210 FL0211 FL0212 FL0213 FL0214 FL0215 FL0216',[
(19,'F','Two equal-mass metal spheres of densities ρ₁=8ρ₂ have radii 1 and 2 mm. In a viscous fluid of density 0.1ρ₂, what is terminal speed ratio v₁/v₂?',['79/72','19/36','39/72','79/36'],'Stokes speed∝r²(ρsphere−ρfluid). Ratio=(1/4)(8−0.1)/(1−0.1)=79/36.'),
(20,'F','The shown open U-tube has water 15 cm high on one side and oil 20 cm high on the other. With ρwater=1000 kg/m³, what is the oil density?',['1200 kg/m³','750 kg/m³','1000 kg/m³','1333 kg/m³'],'Equal interface pressure gives ρoil=1000×15/20=750 kg/m³.'),
(21,'S','For material X the ultimate strength and fracture points on a stress–strain curve are near one another; for Y they are far apart. Which types are X and Y?',['ductile and brittle','brittle and ductile','brittle and plastic','plastic and ductile'],'A brittle material fractures near ultimate strength; a ductile material continues deforming before fracture.'),
(22,'F','Water rising in a capillary of radius r has mass 5 g. What mass rises in another capillary of radius 2r under the same conditions?',['20.0 g','2.5 g','5.0 g','10.0 g'],'h∝1/r, hence m=ρπr²h∝r; doubling r doubles mass to 10 g.'),
(23,'S','A wire of initial length L and area A becomes L₁ when a mass M is hung from it. What is its Young modulus?',['MgL/[A(L₁−L)]','MgL₁/(AL)','Mg(L₁−L)/(AL)','MgL/(AL₁)'],'Y=(F/A)/(ΔL/L)=MgL/[A(L₁−L)].'),
(24,'F','At which contact angle does a liquid not wet a solid surface?',['45°','60°','greater than 90°','zero'],'Non-wetting contact angle is obtuse, θ>90°.'),
(25,'F','A liquid of density 760 kg/m³ replaces mercury (density 13600 kg/m³) in a barometer reading 76 cm Hg. What is the new column height?',['1.36 m','13.6 m','136 m','0.76 m'],'Equal pressure: h=(13600/760)×0.76 m=13.6 m.'),
(26,'F','A ball of mass M and density d reaches terminal speed in glycerine of density d/2. What is the viscous drag?',['Mg/2','Mg','3Mg/2','2Mg'],'At terminal speed drag=weight−buoyancy=Mg−Mg/2=Mg/2.'),
(27,'F','Two soap bubbles in vacuum of radii r₁ and r₂ coalesce isothermally. What is their new radius?',['(r₁+r₂)/2','√(r₁²+r₂²)','r₁r₂/(r₁−r₂)','r₁r₂/(r₂−r₁)'],'Ideal-gas amount n∝PV∝(4T/r)r³∝r²; conservation gives R²=r₁²+r₂².')]),
15:('ex2',28,'FL0217 FL0218 FL0219 FL0220 FL0221 FL0222 FL0223 FL0224',[
(28,'F','A full open rectangular vessel takes 20√2 min to drain through a bottom orifice. How long will it take to drain when initially half full?',['10 min','15 min','20 min','25 min'],'Tank cross-section constant; drainage time∝√initial height. (20√2)/√2=20 min.'),
(29,'F','A ball is dropped from rest in a highly viscous fluid. Which labelled speed–time curve in the source graph approaches a constant terminal speed from below?',['B','C','D','A'],'Stokes motion from rest gives v=vₜ(1−e⁻ᵗ/τ), an increasing concave-down curve B.'),
(30,'F','If a soap bubble expands, what happens to its internal pressure (with fixed outside pressure and surface tension)?',['increases','remains the same','equals atmospheric pressure','decreases'],'Laplace excess pressure=4T/r; as r grows internal pressure falls toward ambient pressure.'),
(31,'S','Assertion: stretching of a coil spring is determined by shear modulus. Reason: a copper coil spring has greater tensile strength than an otherwise identical steel spring. Choose the source answer.',['Both true; reason not explanation','Assertion true; reason false','Assertion false; reason true','Both true; reason explains assertion'],'Coil extension arises from torsion (shear), so assertion true; copper is not stronger than steel in this comparison, so reason false.'),
(32,'F','With increasing temperature, which viscosity statement is correct?',['Both liquids and gases increase','Liquids increase','Liquids decrease','Gases decrease'],'Liquid viscosity generally decreases with temperature, while gas viscosity increases.'),
(33,'F','For steady ideal flow through the pictured pipe with changing area and height, which is the complete Bernoulli equation?',['p+½ρv²=constant','½ρv²+ρgh=constant','p+ρgh=constant','p+½ρv²+ρgh=constant'],'Along a streamline with no dissipation, sum of static, dynamic and elevation pressure is constant.'),
(34,'F','Air is carefully pushed into a soap bubble, doubling its radius from r to 2r at surface tension T. What is surface work?',['24πr²T','4πr²T','8πr²T','12πr²T'],'Two surfaces: ΔE=2T×4π[(2r)²−r²]=24πr²T.'),
(35,'F','Two differently shaped vessels have the same base area and water height, but vessel A holds twice as much water as B. Which statement is correct?',['Base pressure is the same in both','Base pressure is different','Both filled vessels weigh the same','Vessel B weighs twice as much as A'],'Hydrostatic gauge pressure ρgh depends on height, not vessel shape or volume.')]),
16:('ex2',36,'FL0225 FL0226 FL0227 FL0228 FL0229 FL0230 FL0231',[
(36,'F','A copper ball of radius 5 mm has terminal speed 10 cm/s in oil of viscosity 0.9 kg m⁻¹ s⁻¹. What is the viscous drag?',['8.48×10⁻³ N','8.48×10⁻⁵ N','4.23×10⁻³ N','4.23×10⁻⁶ N'],'Stokes drag=6πηrv=6π×0.9×0.005×0.1≈8.48×10⁻³ N.'),
(37,'F','How much surface energy forms a soap bubble of radius 2 cm at T=0.03 N/m?',['5.06×10⁻⁴ J','3.01×10⁻⁴ J','50.1×10⁻⁴ J','30.16×10⁻⁴ J'],'Both interfaces: E=8πr²T=8π(0.02)²(0.03)≈3.01×10⁻⁴ J.'),
(38,'F','On which principle does a venturi meter work?',['Bernoulli’s principle','parallel-axes principle','perpendicular-axes principle','Huygens’ principle'],'Narrowing increases speed and reduces static pressure per Bernoulli.'),
(39,'S','A negligible-weight uniform wire is stretched by weight W hanging at its end. What is longitudinal stress at any cross section of area A?',['W/A','W/(2A)','zero','2W/A'],'Neglecting wire self-weight as in the idealized source, transmitted tension W gives stress W/A.'),
(40,'S','A steel wire 100 cm long stretches 1 mm, with Young modulus 2.0×10¹¹ N/m². What is elastic energy per unit volume in SI units?',['10¹¹','10¹⁷','10⁷','10⁵'],'Energy density ½Yε²=½×2×10¹¹×(0.001/1)²=10⁵ J/m³.'),
(41,'F','Which statement is NOT true?',['Viscosity coefficient is scalar','Surface tension is scalar','Pressure is a vector','Relative density is scalar'],'Pressure is a scalar (the pressure force has direction), hence choice 3 is false.'),
(42,'F','What is Stokes drag on a sphere of diameter 1 mm moving at 2 m/s through fluid of viscosity 0.8 Pa·s?',['15×10⁻³ N','30×10⁻³ N','1.5×10⁻³ N','20×10⁻³ N'],'6πηrv=6π×0.8×0.0005×2≈0.015 N; the source implicitly assumes Stokes regime.')]),
17:('ex3',1,'FL0145 FL0146 FL0147 FL0148 FL0149 FL0150 FL0151 FL0152',[
(1,'S','For a 1 m wire the source graph plots extensions 2 and 4 mm at stresses 4000 and 8000 kN/m². What is Young modulus?',['2×10⁹ N/m²','1×10⁹ N/m²','2×10¹⁰ N/m²','1×10¹⁰ N/m²'],'Y=stress/strain=(4000×1000)/(0.002/1)=2×10⁹ Pa.'),
(3,'F','A cylindrical vessel of diameter d contains liquid to height h. When does the total outward liquid force on the vertical side equal the force on its bottom?',['h=d','h=2d','h=3d','h=d/2'],'Side: ρg(h/2)×πdh; bottom: ρgh×πd²/4. Equality gives h=d/2.'),
(4,'F','A ball of density ρ floats at the interface of liquids of densities ρ₁<ρ<ρ₂. What fraction of its volume is in the denser liquid?',['(ρ−ρ₂)/(ρ₁−ρ₂)','ρ₁/(ρ₁−ρ₂)','(ρ₁−ρ)/(ρ₁−ρ₂)','(ρ₁−ρ₂)/ρ₂'],'ρV=ρ₁(V−V₂)+ρ₂V₂, so V₂/V=(ρ−ρ₁)/(ρ₂−ρ₁), equal to choice 3.'),
(5,'F','A cylinder floats at a two-liquid interface with L/4 in the lower liquid of density 2d and 3L/4 in upper liquid of density d. What is its density?',['5d/4','4d/5','4d','d/5'],'Displaced-weight balance: D=(1/4)(2d)+(3/4)d=5d/4.'),
(6,'F','A ball is released into viscous liquid from a large height. Which labelled source graph shows its speed evolving toward terminal speed?',['A','B','C','D'],'From a large height the ball can enter with speed above terminal; drag decelerates it to a positive terminal speed. Curve C approaches the asymptote from above.'),
(7,'F','A ball rises steadily in liquid four times denser than the ball. What is drag-to-weight ratio?',['3:1','4:1','1:3','1:4'],'Buoyancy=4W; force balance gives drag=4W−W=3W.'),
(8,'F','A steel ball (7.8 g/cm³) has terminal speed 10 cm/s in water (η=8.5×10⁻⁴ Pa·s). What is its approximate terminal speed in glycerine (ρ=1.2 g/cm³, η=13.2 Pa·s)?',['1.6×10⁻⁵ cm/s','3.98×10⁻⁴ cm/s','6.25×10⁻⁴ cm/s','1.5×10⁻⁵ cm/s'],'Stokes ratio (7.8−1.2)/(7.8−1.0)×(8.5×10⁻⁴/13.2)×10≈6.25×10⁻⁴ cm/s.')]),
18:('ex3',9,'FL0153 FL0154 FL0156 FL0157 FL0158 FL0159 FL0160 FL0161',[
(10,'F','The illustrated valve joins two soap bubbles on equal-radius tube ends. End 1 has a hemisphere of radius r; end 2 a sub-hemisphere. What happens just after opening the valve?',['Air moves 1→2, with no volume change','Air moves 1→2; end 1 shrinks','No change','Air moves 2→1; end 1 grows'],'For equal rim radius the sub-hemisphere has a larger curvature radius and lower Laplace pressure; air flows 1→2 and end 1 shrinks.'),
(11,'S','A stretched wire changes length but not volume. What is its Poisson ratio?',['+0.50','−0.50','0.25','−0.25'],'For small uniaxial strain, ΔV/V≈εlong+2εtrans=(1−2ν)εlong=0; ν=1/2.'),
(13,'F','A wooden cube is just fully submerged when loaded with 200 g; without the mass it protrudes 2 cm above water. What is its side length?',['5 cm','10 cm','15 cm','20 cm'],'Extra displaced volume=200 cm³=side²×2 cm, so side=10 cm.'),
(14,'F','Water stands to height h behind a vertical dam of width σ. What horizontal hydrostatic force acts on it (water density ρ)?',['2hσg','ρgσh²/2','ρgσh²/4','ρgσh/4'],'Integrate pressure ρgz over area σdz from z=0 to h: F=ρgσh²/2.'),
(15,'F','Oil (density 0.8 g/cm³) is poured into one arm of an equal-area U-tube until water rises by 25 cm in the other. By how much is the oil surface above the water surface?',['6.25 cm','12.50 cm','18.75 cm','25.00 cm'],'Water interface falls 25 cm; water height difference is 50 cm. Oil column 50/0.8=62.5 cm; excess=12.5 cm.'),
(16,'F','In the illustrated open U-tube, the oil column above the interface is ℓ+d with ℓ=135 mm and d=12.5 mm; the water column is ℓ. Find oil density (ρwater=1000 kg/m³).',['1092 kg/m³','961 kg/m³','915 kg/m³','843 kg/m³'],'ρoil(ℓ+d)=ρwaterℓ; 1000×135/147.5≈915 kg/m³.')]),
19:('ex3',17,'FL0162 FL0163 FL0164 FL0165 FL0166 FL0168 FL0169',[
(17,'F','A water tank bottom has total pressure 3 atm (1 atm=10⁵ Pa). With a hole venting to atmospheric pressure, what is ideal outflow speed for ρwater=1000 kg/m³?',['√400 m/s','√600 m/s','√60 m/s','none of these'],'Driving gauge pressure=(3−1)atm=2×10⁵ Pa; v=√(2Δp/ρ)=√400 m/s.'),
(18,'F','Water at 5.0 m/s in a 4.0 cm² pipe descends 10 m as the area grows to 8.0 cm². If upper pressure is 1.5×10⁵ Pa, what is lower pressure (ρ=1000 kg/m³, g≈10 m/s²)?',['2.8×10⁵ Pa','2.6×10⁵ Pa','2.4×10⁵ Pa','2.1×10⁵ Pa'],'Continuity gives v₂=2.5 m/s. Bernoulli gives p₂=1.5×10⁵+10⁵+½×1000(25−6.25)≈2.59×10⁵ Pa.'),
(20,'F','A soap bubble of radius 8 mm has inside–outside pressure difference equal to 6 mm of water. What is its surface tension in dyn/cm?',['117.6','256','378','450'],'Δp=1000×9.8×0.006=58.8 Pa; T=Δpr/4=0.1176 N/m=117.6 dyn/cm.'),
(21,'F','An air bubble of radius 1 mm lies just below water surface (T=70×10⁻³ N/m, atmospheric pressure=1.013×10⁵ Pa). What is its internal pressure?',['1.0270×10⁵ Pa','1.0160×10⁵ Pa','1.0144×10⁵ Pa','1.0131×10⁵ Pa'],'One liquid–gas surface: Δp=2T/r=140 Pa; p=101300+140=101440 Pa.'),
(22,'F','A U-tube has arm diameters 2 mm and 5 mm. For water T=70 dyn/cm, ρ=1000 kg/m³ and g=10 m/s², what is the capillary level difference (assume wetting)?',['8.4 m','8.4 cm','84 cm','0.84 cm'],'Δh=2T/(ρg)(1/r₁−1/r₂)=0.14/10000×(1000−400)=0.0084 m=0.84 cm; printed density unit kg/m² is a typo.')])
}
HELD={
(17,2):'Equal-volume wires, cross sections A and 3A and required force 9F exactly repeat published Exercise II Q15.',
(18,9):'If more air is pushed into a soap bubble, its pressure decreases: same Laplace-pressure calculation already published as Exercise II Q30.',
(18,12):'Bubble radius doubles on ascent; keyed 7H follows Boyle isothermal gas law, but the source gives no temperature/thermal-process condition. Hold missing assumption.',
(19,19):'Stokes formula predicts keyed 4.6 m/s for 1 mm aluminium sphere, but at this speed water Reynolds number is ~10⁴, contradicting the stated laminar-flow assumption. Hold physical inconsistency.',
(19,23):'Doubling capillary radius doubles risen water mass: repeats published Exercise II Q22, with only reordered numerical options.'
}
# Coordinates in PDF points, independently checked against rendered pages. Preserve explanatory diagrams/graphs.
BOXES={(13,13):(88,594,251,716),(14,20):(88,364,244,465),(15,29):(100,265,236,360),(15,33):(332,245,543,320),
(17,1):(113,172,230,261),(17,4):(109,580,230,632),(17,5):(385,203,457,295),(17,6):(396,404,503,483),
(18,10):(76,246,268,353),(18,16):(375,578,498,661)}
EX2=[2,3,2,2,3,3,3,2,4,4,4,3,3,3,1,3,3,1,4,2,2,4,1,3,2,1,2,3,1,4,2,3,4,1,1,1,2,1,1,4,3,1]
EX3=[1,2,4,3,1,3,1,3,1,2,1,3,2,2,2,3,1,2,3,1,3,4,3]
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(s):return re.sub(r'\W+','',s.lower())
def main():
 src=next(x for x in json.loads((D/'pdf-new-physics-intake.json').read_text())['sources'] if x['source_pdf']==PDF)
 digest=sha((R/'source-pdfs'/PDF).read_bytes());assert digest==src['sha256']
 assert [(s['exercise'],s['text_layer_key_candidate'],s['printed_key_pdf_page']) for s in src['sections'][1:]]==[('ex2',EX2,16),('ex3',EX3,19)]
 idx=json.loads((D/'practice-bank-index.json').read_text());assert len(idx['files'])==510
 assert idx['chapterCounts']['Physics|'+SOLID]==22 and idx['chapterCounts']['Physics|'+FLUID]==71
 doc=pymupdf.open(R/'source-pdfs'/PDF)
 existing={norm(q['q']) for f in idx['files'] for q in json.loads((D/f).read_text()).get('questions',[]) if isinstance(q.get('q'),str)}
 for page,(ex,first,codestr,cards) in PAGES.items():
  codes=codestr.split();key=EX2 if ex=='ex2' else EX3;numbers=range(first,first+len(codes));held={n:HELD[(page,n)] for n in numbers if (page,n) in HELD}
  assert set(n for n,*_ in cards)|set(held)==set(numbers) and not(set(n for n,*_ in cards)&set(held))
  assert all(doc[page-1].get_text().count(code)==1 for code in codes)
  suffix=f'{ex}-page{page}';review=f'pdf-properties-{suffix}-source-review.json';manifest=f'pdf-properties-{suffix}-chapter-manifest.json'
  chapters={SOLID:[t for t in cards if t[1]=='S'],FLUID:[t for t in cards if t[1]=='F']}
  banks={ch:f'physics-mechanical-properties-of-{("solids" if ch==SOLID else "fluids")}-allen-pdf-properties-{ex}z{page-(11 if ex=="ex2" else 16):02}.json' for ch,items in chapters.items() if items}
  assert not any((D/f).exists() for f in [review,manifest,*banks.values()])
  figpaths={};raw={}
  for (p,n),box in BOXES.items():
   if p!=page:continue
   fname=f'q{n:02}-diagram';figpaths[fname]=f'pdf-figures/physics-mechanical-properties-of-{("solids" if next(t for t in cards if t[0]==n)[1]=="S" else "fluids")}-{ex}-{fname}.png'
   raw[fname]=doc[page-1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*box),alpha=False).tobytes('png')
  out={ch:[] for ch in banks};rows=[]
  for n,kind,stem,choices,reason in cards:
   ch=SOLID if kind=='S' else FLUID;a=key[n-1];assert reason and len(choices)==len(set(choices))==4 and norm(stem) not in existing,(page,n)
   existing.add(norm(stem));ident=f'physics-properties-pdf-{ex}-q{n:03}';imgs=[v for k,v in figpaths.items() if k.startswith(f'q{n:02}-')];opts=[[],[],[],[]]
   q={'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':a,'acceptedCorrect':[a-1],'c':ch,'source':'allen-pdf-properties','section':ex,'sourcePdf':PDF,'sourcePage':page,'lockOrder':True,'img':imgs,'optionImages':opts,'note':f'Exercise {2 if ex=="ex2" else 3} · Q{n} · PDF p.{page} · {codes[n-first]}','pdfReviewComplete':False}
   out[ch].append(q);rows.append({'id':ident,'printed_number':n,'pdf_page':page,'publisher_code':codes[n-first],'printed_key':a,'chapter':ch,'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(c.encode()) for c in choices],'stem_figures':imgs,'ordered_option_figures':opts,'transcribed_from_rendered_print':True,'scientific_answer_check':reason})
  ordered=sorted([q for group in out.values() for q in group],key=lambda q:q['no'])
  audit={'status':f'LOCALLY PUBLISHED PROPERTIES {ex.upper()} PDF P.{page}; PRODUCTION UNVERIFIED','source_pdf':PDF,'source_sha256':digest,'source_question_pdf_pages':[page],'printed_key_pdf_page':16 if ex=='ex2' else 19,'questions':rows,'held_source_questions':{str(n):{'pdf_page':page,'publisher_code':codes[n-first],'printed_key':key[n-1],'chapter':SOLID if (page,n)==(17,2) else FLUID,'reason':reason} for n,reason in held.items()},'transcription_digest':sha(json.dumps(ordered,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()),'figure_sha256':{name:sha(b) for name,b in raw.items()},'production_verified':False}
  mf={'source_pdf':PDF,'source_sha256':digest,'bank_files':list(banks.values()),'chapter_bank_files':banks,'new_questions':len(cards),'new_ordered_choices':len(cards)*4,'held_questions':sorted(held),'source_review_file':'data/'+review,'figure_files':figpaths,'production_verified':False}
  for name,b in raw.items():
   path=R/'images'/figpaths[name];path.parent.mkdir(parents=True,exist_ok=True);assert not path.exists();path.write_bytes(b)
  for ch,name in banks.items():
   (D/name).write_text(json.dumps({'sourceId':'allen-pdf-properties','sourceLabel':f'ALLEN PDF · Properties of Matter and Fluid Mechanics (Exercise {"II" if ex=="ex2" else "III"} partial)','exercise':ex,'exerciseLabel':f'Exercise {2 if ex=="ex2" else 3} (partial)','chapter':ch,'subject':'Physics','sourcePdf':PDF,'questions':out[ch]},ensure_ascii=False,indent=2)+'\n');idx['chapterCounts']['Physics|'+ch]+=len(out[ch]);idx['files'].append(name)
  for name,obj in ((review,audit),(manifest,mf)):(D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
  print(ex,page,len(cards),'published',len(held),'held',len(raw),'figures')
 idx['files'].sort();(D/'practice-bank-index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
