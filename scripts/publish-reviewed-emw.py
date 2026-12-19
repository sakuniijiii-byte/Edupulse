#!/usr/bin/env python3
"""One-shot publication of rendered, source-reviewed EMW exercises. Never rerun after success.

The three printed answer grids and every numbered question were checked against the
six-page attachment. Disputed scientific/source cells stay in numbered holds.
"""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'; PDF='EECTROMAGNETICS WAVES (EMW).pdf'
SHA='802ce12eaeb596335a52dda1afc2d64ca02c22f5e0ca2a814d3a6195960784db'
CHAPTER='Electromagnetic Waves'; SOURCE='allen-digital-pdf-emw'
KEYS={1:[3,2,2,1,3,2,4,1,2,3,2,4,1,2,3,3,3,4,1,3],
      2:[4,4,3,1,1,3,2,2,1,4,3,1,2,1,4,3,3,2,1,2,3,3,4,2],
      3:[2,2,1,4]}
HOLDS={
 (1,10):"Printed key 3 says the ozone layer reflects ultraviolet rays. Ozone absorbs UV (especially UV-B/UV-C); reflection is not the protective mechanism, so no printed choice correctly states the reason.",
 (1,13):"Both printed option 1 (AM frequencies below 30 MHz) and option 4 (AM frequencies above 20,000 Hz) are true for ordinary AM radio; the keyed first choice is not unique as written.",
 (1,15):"The source keys microwaves as waves related to telecommunication, but infrared light is also used for optical-fibre telecommunications and visible light for optical links. The unrestricted question has multiple correct options.",
 (1,20):"The circuit and location of the two currents are unspecified. Across a capacitor gap displacement equals lead conduction current during AC or a DC charging transient, but steady DC through a conductor can have conduction without displacement. 'Both ac and dc' is not unconditionally true.",
 (2,7):"Printed key 2 claims most efficient microwave-oven heating requires matching a resonant frequency of water molecules. Ordinary 2.45 GHz heating is dielectric loss, not resonance with an isolated water molecule; none of the listed alternatives states the correct mechanism.",
 (2,8):"Photon energy near 15 keV can belong to either X-rays or low-energy gamma rays. The X-ray/gamma distinction is principally by production mechanism, which is not stated; energy alone cannot uniquely select keyed option 2.",
 (2,11):"The source describes a series RC connected to a 220 V AC source, but asks for peak displacement current 'when the capacitor is 50% charged'. Percent charged has no defined maximum in steady AC, nor is the stated reactance tied to a specified frequency. Key 3 gives the sinusoidal peak 2.2 A only if the 50% condition is ignored."
}
# Each row retains the source's ordered alternatives. $$ is not used: the app's
# bundled KaTeX recognizes inline $...$ and the loader keeps these strings intact.
ROWS={
1:[
(1,'For an electromagnetic wave with electric field $\\vec E$ and magnetic field $\\vec B$, the direction of propagation is along:', ['$\\vec E$','$\\vec B$','$\\vec E\\times\\vec B$','None of these']),
(2,'Electromagnetic waves do not transport:', ['Energy','Charge','Momentum','Information']),
(3,'The wave function is $\\psi(x,t)=10^3\\sin\\!\\left[\\pi(3\\times10^6x-9\\times10^{14}t)\\right]$ (SI units). Find its speed.', ['$9\\times10^{14}$ m/s','$3\\times10^8$ m/s','$3\\times10^6$ m/s','$3\\times10^7$ m/s']),
(4,'For the preceding wave $\\psi(x,t)=10^3\\sin[\\pi(3\\times10^6x-9\\times10^{14}t)]$, find the wavelength.', ['666 nm','666 Å','666 μm','6.66 nm']),
(5,'The average energy density of an electromagnetic wave is associated with:', ['Electric field only','Magnetic field only','Equally with electric and magnetic fields','Zero average energy density']),
(6,'The magnetic-field energy density in an electromagnetic wave is:', ['$\\tfrac12 LI^2$','$\\dfrac{B^2}{2\\mu_0}$','$\\tfrac12\\mu_0B^2$','$\\dfrac{\\mu_0}{2B^2}$']),
(7,'For the same electromagnetic wave, the electric-field energy density is:', ['$\\tfrac12 CV^2$','$\\dfrac{q^2}{2C}$','$\\dfrac{\\varepsilon^2}{2E}$','$\\tfrac12\\varepsilon_0E^2$']),
(8,'Without an atmosphere, the average temperature at Earth’s surface would be:', ['Lower','Higher','The same','0 °C']),
(9,'In which part of Earth’s atmosphere is the ozone layer present?', ['Troposphere','Stratosphere','Ionosphere','Mesosphere']),
(11,'The frequency range from $3\\times10^9$ Hz to $3\\times10^{10}$ Hz is:', ['High-frequency band','Super-high-frequency band','Ultra-high-frequency band','Very-high-frequency band']),
(12,'The range 3 MHz to 30 MHz is called the:', ['Audio band','Medium-frequency band','Very-high-frequency band','High-frequency band']),
(14,'Select the WRONG statement about electromagnetic waves:', ['They are transverse','They travel with the same speed in all media','They travel with the speed of light','They are produced by accelerating charges']),
(16,'An electromagnetic wave is:', ['Longitudinal','Longitudinal stationary','Transverse','Transverse stationary']),
(17,'The greenhouse effect keeps Earth’s surface:', ['Cold at night','Dusty and cold','Warm at night','Moist']),
(18,'The speed of electromagnetic radiation in vacuum is:', ['$\\mu_0\\varepsilon_0$','$\\sqrt{\\mu_0\\varepsilon_0}$','$1/(\\mu_0\\varepsilon_0)$','$1/\\sqrt{\\mu_0\\varepsilon_0}$']),
(19,'The greenhouse effect is caused by the trapping of:', ['Infrared radiation','Ultraviolet radiation','X-rays','Radio waves'])],
2:[
(1,'In a medium, $E_x=E_z=0$ and $E_y=2.5\\cos[2\\pi\\times10^6t-(\\pi\\times10^{-2})x]$ N/C, with $t$ in seconds and $x$ in metres. The wave is:', ['Along −x; $10^6$ Hz, 200 m','Along y; $2\\pi\\times10^6$ Hz, 200 m','Along x; $10^6$ Hz, 100 m','Along x; $10^6$ Hz, 200 m']),
(2,'Which statement about electromagnetic waves is FALSE?', ['They do not require a material medium','Electric and magnetic vectors reach maxima and minima at the same place and time','Energy is divided equally between electric and magnetic fields','Electric and magnetic vectors are parallel to each other and perpendicular to propagation']),
(3,'The dimensions of $(\\mu_0\\varepsilon_0)^{-1/2}$ are:', ['$[L^{1/2}T^{-1/2}]$','$[L^{-1}T]$','$[LT^{-1}]$','$[L^{-1/2}T^{1/2}]$']),
(4,'For a wave propagating along $+z$, choose the possible electric and magnetic field directions respectively:', ['$\\vec E=E_0\\hat i,\\ \\vec B=B_0\\hat j$','$\\vec E=E_0\\hat k,\\ \\vec B=B_0\\hat i$','$\\vec E=E_0\\hat j,\\ \\vec B=B_0\\hat i$','$\\vec E=E_0\\hat j,\\ \\vec B=B_0\\hat k$']),
(5,'The decreasing order of wavelength for microwaves, infrared, ultraviolet and gamma rays is:', ['Microwave, infrared, ultraviolet, gamma','Gamma, ultraviolet, infrared, microwave','Microwave, gamma, infrared, ultraviolet','Infrared, microwave, ultraviolet, gamma']),
(6,'In vacuum $\\vec E=40\\cos(kz-6\\times10^8t)\\hat j$ V/m. Find wave number $k$.', ['$6\\,\\mathrm{m}^{-1}$','$3\\,\\mathrm{m}^{-1}$','$2\\,\\mathrm{m}^{-1}$','$0.5\\,\\mathrm{m}^{-1}$']),
(9,'Radiation of energy $E$ falls normally on a perfectly reflecting surface. Momentum transferred to the surface is ($c$ is the speed of light):', ['$2E/c$','$2E/c^2$','$E/c^2$','$E/c$']),
(10,'Which can produce a propagating electromagnetic wave?', ['A charge moving at constant velocity','A stationary charge','A chargeless particle','An accelerating charge']),
(12,'In free space the RMS electric field is 6 V/m. The peak magnetic field is:', ['$2.83\\times10^{-8}$ T','$0.70\\times10^{-8}$ T','$4.23\\times10^{-8}$ T','$1.41\\times10^{-8}$ T']),
(13,'An EM wave propagates along $+x$ and its electric field oscillates along $+y$. In which direction does the magnetic field oscillate?', ['−z','+z','−y','−x']),
(14,'A medium has $\\mu_r=1.0$ and $\\varepsilon_r=1.44$. The light speed in it is:', ['$2.5\\times10^8$ m/s','$3\\times10^8$ m/s','$2.08\\times10^8$ m/s','$4.32\\times10^8$ m/s']),
(15,'A flux of 20 W/cm² is normally incident on a non-reflecting area of 20 cm² for 1 minute. Energy received is:', ['$48\\times10^3$ J','$10\\times10^3$ J','$12\\times10^3$ J','$24\\times10^3$ J']),
(16,'The ratio of the electric and magnetic contributions to an electromagnetic wave’s intensity is:', ['$1:c^2$','$c:1$','$1:1$','$1:c$']),
(17,'Which has the shortest wavelength?', ['Ultraviolet','X-rays','Gamma rays','Microwaves']),
(18,'$B_y=2\\times10^{-7}\\sin(\\pi\\times10^3x+3\\pi\\times10^{11}t)$ T. Find the wavelength.', ['$\\pi\\times10^3$ m','$2\\times10^{-3}$ m','$2\\times10^3$ m','$\\pi\\times10^{-3}$ m']),
(19,'A capacitor of capacitance $C$ is connected to AC voltage $V=V_0\\sin(\\omega t)$. Its displacement current is:', ['$V_0\\omega C\\cos(\\omega t)$','$V_0/(\\omega C)\\cos(\\omega t)$','$V_0/(\\omega C)\\sin(\\omega t)$','$V_0\\omega C\\sin(\\omega t)$']),
(20,'For a plane wave propagating along $+x$, which ordered electric and magnetic field directions are possible?', ['$\\hat j+\\hat k,\\ \\hat j+\\hat k$','$-\\hat j+\\hat k,\\ -\\hat j-\\hat k$','$\\hat j+\\hat k,\\ -\\hat j-\\hat k$','$-\\hat j+\\hat k,\\ -\\hat j+\\hat k$']),
(21,'For light in a material medium of relative permittivity $\\varepsilon_r$ and permeability $\\mu_r$, the speed $v$ is ($c$ is vacuum light speed):', ['$\\sqrt{\\mu_r/\\varepsilon_r}$','$\\sqrt{\\varepsilon_r/\\mu_r}$','$c/\\sqrt{\\varepsilon_r\\mu_r}$','$c$']),
(22,'Match List I (EM waves) to List II (wavelengths) in the attached source table.', ['(a)–(iii), (b)–(ii), (c)–(i), (d)–(iv)','(a)–(iii), (b)–(iv), (c)–(ii), (d)–(i)','(a)–(ii), (b)–(iii), (c)–(iv), (d)–(i)','(a)–(iv), (b)–(iii), (c)–(ii), (d)–(i)']),
(23,'$\\vec B=3\\times10^{-8}\\cos(1.6\\times10^3x+48\\times10^{10}t)\\hat j$ T. The associated electric field is:', ['$3\\times10^{-8}\\cos(1.6\\times10^3x+48\\times10^{10}t)\\hat i$ V/m','$3\\times10^{-8}\\sin(1.6\\times10^3x+48\\times10^{10}t)\\hat i$ V/m','$9\\sin(1.6\\times10^3x-48\\times10^{10}t)\\hat k$ V/m','$9\\cos(1.6\\times10^3x+48\\times10^{10}t)\\hat k$ V/m']),
(24,'For a plane EM wave in vacuum, what is the ratio $B/E$ of field magnitudes?', ['$c$','$1/c$','$c/\\sqrt{\\mu_0\\varepsilon_0}$','$\\sqrt{\\mu_0\\varepsilon_0}/c$'])],
3:[
(1,'For EM waves, which combination is true? (a) γ rays penetrate more strongly than X-rays; (b) X-rays penetrate more strongly than γ rays; (c) infrared has a longer wavelength than X-rays; (d) visible light ranges about 4000–7000 Å.', ['(a), (b) and (d)','(a), (c) and (d)','(a) and (c)','(a), (b) and (d)']),
(2,'An EM wave has $\\vec E=30\\sin(6\\times10^8t+kz)\\hat i$ in free space. Match the four quantities to the source table.', ['a–p, b–r, c–s, d–r','a–s, b–r, c–p, d–q','a–p, b–q, c–s, d–s','a–s, b–r, c–p, d–p']),
(3,'Assertion (A): MRI is less harmful than CT scanning. Reason (R): CT uses X-rays while MRI uses radio waves. Choose the correct relation.', ['Both A and R are true, and R correctly explains A','Both A and R are true, but R does not explain A','A is true but R is false','A is false but R is true']),
(4,'Match the four laws in Column I to their mathematical formulas in Column II in the attached source table.', ['A→R, B→Q, C→S, D→P','A→P, B→Q, C→S, D→R','A→P, B→S, C→Q, D→R','A→R, B→S, C→Q, D→P'])]
}
FIGURES={(2,22):'physics-electromagnetic-waves-ex2-q022-table.png',
         (3,2):'physics-electromagnetic-waves-ex3-q002-table.png',
         (3,4):'physics-electromagnetic-waves-ex3-q004-table.png'}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def page(ex,n):return 1 if ex==1 and n<=16 else 2 if ex==1 else 3 if ex==2 and n<=9 else 4 if ex==2 and n<=20 else 5 if ex==2 else 6
def main():
 src=ROOT/'source-pdfs'/PDF
 assert src.exists() and sha(src.read_bytes())==SHA,'source PDF absent or changed'
 assert {e:len(KEYS[e]) for e in KEYS}=={1:20,2:24,3:4}
 assert {e:len(ROWS[e]) for e in ROWS}=={1:16,2:21,3:4}
 assert all((e,n) not in HOLDS for e in ROWS for n,*_ in ROWS[e])
 assert {(e,n) for e in KEYS for n in range(1,len(KEYS[e])+1)}==set(HOLDS)|{(e,n) for e in ROWS for n,*_ in ROWS[e]}
 import pymupdf
 doc=pymupdf.open(src)
 assert len(doc)==6
 # These are independently read from the rendered printed grids (pp.2, 5, 6).
 # A second script validates the grid *text* when the source PDF is available.
 pages_sha=[sha(x.get_text().encode()) for x in doc]
 cards={};review=[]
 for e in (1,2,3):
  name=f'physics-electromagnetic-waves-allen-digital-emw-ex{e}.json'
  assert not (DATA/name).exists(),f'one-shot publisher already ran: {name}'
  qs=[]
  for n,stem,opts in ROWS[e]:
   pg=page(e,n);assert 1<=pg<=6 and len(opts)==4 and n<=len(KEYS[e]);assert f'{n}. ' in doc[pg-1].get_text(),(e,n,pg)
   answer=KEYS[e][n-1]
   ident=f'physics-emw-pdf-ex{e}-q{n:03}'
   img=['pdf-figures/'+FIGURES[(e,n)]] if (e,n) in FIGURES else []
   qs.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':answer,'acceptedCorrect':[answer-1],
     'c':CHAPTER,'source':SOURCE,'section':f'ex{e}','sourcePdf':PDF,'sourcePage':pg,
     'lockOrder':True,'img':img,'optionImages':[[],[],[],[]],
     'note':f'Exercise {e} · Q{n} · PDF p.{pg} (printed p.{252+pg}; no publisher marker)',
     'pdfReviewComplete':False})
   review.append({'exercise':f'ex{e}','printed_number':n,'pdf_page':pg,'printed_key':answer,'id':ident,
      'stem_sha256':sha(stem.encode()),'ordered_choices_sha256':[sha(o.encode()) for o in opts],
      'source_table_figure':img})
  cards[name]={'sourceId':SOURCE,'sourceLabel':'ALLEN Digital PDF · Electromagnetic Waves',
     'exercise':f'ex{e}','exerciseLabel':f'Exercise {e} (source-reviewed partial)' if e<3 else 'Exercise 3',
     'chapter':CHAPTER,'subject':'Physics','sourcePdf':PDF,'questions':qs}
 figure_sha={name:sha((ROOT/'images/pdf-figures'/name).read_bytes()) for name in FIGURES.values()}
 for name,bank in cards.items():(DATA/name).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
 out={'status':'LOCALLY PUBLISHED / NUMBERED HOLDS / PRODUCTION UNVERIFIED','source_pdf':PDF,
      'source_sha256':SHA,'source_pdf_pages':6,'printed_key_pdf_pages':{'ex1':2,'ex2':5,'ex3':6},
      'printed_key_grids':{f'ex{e}':keys for e,keys in KEYS.items()},
      'page_text_sha256':pages_sha,'questions':review,
      'held_source_questions':{f'ex{e}-q{n:02}':{'exercise':f'ex{e}','printed_number':n,'pdf_page':page(e,n),
        'printed_key':KEYS[e][n-1],'reason':reason} for (e,n),reason in HOLDS.items()},
      'bank_transcription_sha256':{name:sha(json.dumps(b['questions'],ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()) for name,b in cards.items()},
      'figure_sha256':figure_sha,'production_verified':False}
 (DATA/'pdf-electromagnetic-waves-emw-source-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('PUBLISHED LOCALLY 41/48 EMW cards, held seven disputed cells; production unverified')
if __name__=='__main__':main()
