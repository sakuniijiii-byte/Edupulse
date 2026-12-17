#!/usr/bin/env python3
"""Stage Circular Motion Exercise I (64) for visual review, NOT publication.

The PDF text layer loses roots, exponents, diagrams and some split alternatives.
Every REPAIRS entry below is transcribed from rendered PDF pp.2–9. Any still
unreconciled card must be held; preview output is in ignored .cache only.
"""
import hashlib,json
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/circular-ex1-preview'
NAME='Circular Motion - Exercise (1).pdf'
# First pass of source-page transcription, completed by REPAIRS.update below.
# Raw Python strings for TeX to avoid control bytes; nothing is published here.
REPAIRS={
1:(r'A particle of mass $m$ moves in a circle of radius $r$ with centripetal acceleration $4/r^2$. What is its momentum?',
   [r'$\frac{2m}{r}$',r'$\frac{2m}{\sqrt r}$',r'$\frac{4m}{r}$',r'$\frac{4m}{\sqrt r}$']),
2:(None,[r'$\frac{\omega^2}{r}$',r'$\frac{\omega}{r}$',r'$v\omega$','$vr$']),
5:(None,[r'$\pi^2$',r'$8\pi^2$',r'$4\pi^2$',r'$2\pi^2$']),
8:(r'A particle moves along a circular path. Its angular velocity, linear velocity, angular acceleration and centripetal acceleration are $\vec\omega,\vec v,\vec\alpha,\vec a_c$ respectively. Which relations are correct? (a) $\vec\omega\perp\vec v$; (b) $\vec\omega\perp\vec\alpha$; (c) $\vec v\perp\vec a_c$; (d) $\vec\omega\perp\vec a_c$.',
   ['a,b,d','b,c,d','a,b,c','a,c,d']),
10:(r'The angular displacement of a particle on a circle is $\theta=2t^3+0.5$ radians, with $t$ in seconds. What is its angular velocity 2 s after it starts?',None),
11:(r'A sphere of mass $m$ is attached to a string of length $\ell$ and rotated horizontally about the other end at speed $v$. What work is done over one full circle?',
    ['0',r'$\left(\frac{mv^2}{\ell}\right)2\pi\ell$',r'$mg\,2\pi\ell$',r'$\left(\frac{mv^2}{\ell}\right)\ell$']),
12:(None,[r'$\omega^2r$','Constant','Zero','None of the above']),
13:(r'A particle of mass $m$ travels at uniform speed $v$ around a horizontal circle of radius $R$. After it travels from one end of a diameter to the other, what happens?',
    [r'Kinetic energy changes by $\frac12mv^2$',r'Kinetic energy changes by $mv^2$','No change in momentum',r'Change in momentum is $2mv$']),
14:(None,['493 cm/s²','720 cm/s²','860 cm/s²','990 cm/s²']),
17:(r'Two particles of masses $M$ and $m$ move on circles of radii $R$ and $r$. If they have the same period, what is the ratio of their angular speeds?',
    [r'$\frac rR$',r'$\frac Rr$','1',r'$\sqrt{\frac Rr}$']),
18:(None,[r'$\frac\pi{30}$ rad/s',r'$8\pi$ rad/s',r'$\frac{2\pi}{1800}$ rad/s',r'$\frac\pi{1800}$ rad/s']),
19:(None,['9.8 m/s²','1.8 m/s²','2 m/s²','2.7 m/s²']),
21:(None,['1.88 m/s, 35.5 m/s², 35.5 N','2.88 m/s, 45.5 m/s², 45.5 N','3.88 m/s, 55.5 m/s², 55.5 N','None of these']),
22:(r'A particle moves around a circle of radius $20/\pi$ m with constant tangential acceleration. Its speed is 80 m/s at the end of its second revolution after motion starts. What is its tangential acceleration?',
    ['40 m/s²',r'$640\pi$ m/s²',r'$160\pi$ m/s²',r'$40\pi$ m/s²']),
24:(r'A stone attached to a 1 m string moves at constant speed around a horizontal circle. It completes 22 revolutions in 44 seconds. What are the magnitude and direction of its acceleration?',
    [r'$\pi^2$ m/s² along the tangent',r'$\pi^2$ m/s² radially towards the centre',
     r'$\frac{\pi^2}{4}$ m/s² radially towards the centre',r'$\pi^2$ m/s² radially away from the centre']),
25:(None,[r'$\frac\pi6$ rad/s²',r'$10\pi$ rad/s²',r'$\frac1{12}$ rad/s²','300 rad/s²']),
26:(r'A particle has tangential acceleration 10 m/s² and angular acceleration 5 rad/s². How far is it from the rotation axis?',
    ['50 m','m','1 m','2 m']),
27:(r'What is the angular acceleration of a particle moving uniformly around a circle?',None),
31:(r'A boy standing at the edge of a circular platform of radius $r$ rotating with angular speed $\omega$ holds a pendulum. Neglecting the length of the pendulum, it hangs at angle $\theta$ with the vertical such that:',
    [r'$\tan\theta=0$',r'$\tan\theta=\frac{\omega^2r^2}{g}$',r'$\tan\theta=\frac{r\omega^2}{g}$',r'$\tan\theta=\frac{g}{\omega^2r}$']),
33:(None,['F',r'$\frac F2$','4F','2F']),
35:(r'A body moves at constant speed around a circle. Its direction of motion is reversed but its speed stays the same. Which statements are true? (a) Centripetal force magnitude does not change; (b) centripetal force direction reverses; (c) centripetal force direction does not change; (d) centripetal force doubles.',
    ['a,b','b,c','c,d','a,c']),
36:(r'Let $a_r$ and $a_t$ be radial and tangential acceleration. Which condition describes uniform circular motion?',
    [r'$a_r=0,\ a_t=0$',r'$a_r=0,\ a_t\ne0$',r'$a_r\ne0,\ a_t=0$',r'$a_r\ne0,\ a_t\ne0$']),
39:(r'Earth, of mass $M_e=6\times10^{24}$ kg, orbits the Sun at radius $1.5\times10^8$ km with angular speed $2\times10^{-7}$ rad/s. What is the force exerted on Earth by the Sun in newtons?',
    [r'$36\times10^{21}$',r'$16\times10^{24}$',r'$25\times10^{16}$','Zero']),
40:(r'A 500 kg car takes a circular turn of radius 50 m at 36 km/h. What is its centripetal force?',
    ['250 N','1000 N','750 N','1200 N']),
41:(None,['double','half','4 times',r'$\frac14$ times']),
43:(r'Why might a car taking a turn on a horizontal road be thrown off the road?',None),
45:(r'A car of mass $m$ moves around a level circular track of radius $R$. If $\mu_s$ is the coefficient of static friction between road and tyres, what is the maximum speed?',
    [r'$\sqrt{\frac{mRg}{\mu_s}}$',r'$\sqrt{\mu_sRg}$',r'$\sqrt{\mu_smRg}$',r'$\sqrt{\frac{Rg}{\mu_s}}$']),
46:(r'A road curve has radius $R$ and width $b$. Its outer edge is raised by $h$ so a car of speed $v$ may safely pass. What is $h$?',
    [r'$\frac{v^2b}{Rg}$',r'$\frac{v}{Rgb}$',r'$\frac{v^2R}{bg}$',r'$\frac{v^2b}{R}$']),
47:(r'A simple pendulum oscillates through angular displacement $\theta$ in a vertical plane. At which position is string tension equal to $mg\cos\theta$?',None),
48:(r'A 0.5 m pendulum has speed 3 m/s at its lowest position. What is its speed at $60^\circ$ to the vertical? Take $g=10$ m/s².',None),
49:(r'A pendulum bob of mass $m$ is released from a horizontal position on a string of length $L$. What are its speed and string tension at its lowest point?',
    [r'$\sqrt{2gL}$ and $3mg$',r'$\sqrt{3gL}$ and $2mg$',r'$\sqrt{5gL}$ and $2mg$',r'$\sqrt{gL}$ and $3mg$']),
52:(r'A stone on a string is whirled around a vertical circle. When is the string tension maximum?',None),
53:(r'A string can withstand at most 30 N. A 0.5 kg stone attached to it moves in a vertical circle of radius 2 m. With $g=10$ m/s², what is the maximum possible angular speed?',
    ['5 rad/s',r'$\sqrt{30}$ rad/s',r'$\sqrt{60}$ rad/s','10 rad/s']),
54:(r'A body attached to a string of length $L$ makes a vertical circle at the minimum speed needed to complete it. At the top the string breaks, and it follows the parabola shown. What is the horizontal range $AC=x$?',
    [r'$x=L$',r'$x=2L$',r'$x=2\sqrt2L$',r'$x=\sqrt2L$']),
55:(r'A particle moves on a vertical circle. At angles $30^\circ$ and $60^\circ$ from the vertical measured from its lowest position, the string tensions are $T_1$ and $T_2$ respectively. Which relation holds?',
    [r'$T_1=T_2$',r'$T_1>T_2$',r'$T_1<T_2$',r'$T_1\geq T_2$']),
56:(r'A body crosses the top of a vertical circle at critical speed. When its string is horizontal, what is the centripetal acceleration?',
    ['$g$','$2g$','$3g$','$6g$']),
57:(r'A light string carries a stone around a vertical circle. If its maximum and minimum tensions differ by 2 kg weight, what is the stone’s mass?',
    ['1 kg','6 kg',r'$\frac13$ kg','2 kg']),
58:(r'A mass on a string moves at a uniform speed of 5 m/s around the vertical circle shown. If its string breaks at $P$, how high above $P$ does it rise? Take $g=10$ m/s².',None),
59:(r'For a concave rather than convex overbridge, what is the reaction on the road at the lowest point?',
    [r'$mg+\frac{mv^2}{r}$',r'$mg-\frac{mv^2}{r}$',r'$\frac{m^2v^2g}{r}$',r'$\frac{v^2g}{r}$']),
60:(r'A body slides from height $h=5$ cm down the frictionless track $ABCDE$ into a vertical loop of radius $R$. What is the maximum $R$ that permits it to complete the loop?',
    ['5 cm','2 cm',r'$\frac{10}{3}$ cm',r'$\frac{15}{4}$ cm']),
61:(r'A mass on a string moves in the vertical circle shown. If its average speed increases, at which marked point is its string most likely to break?',None),
62:(r'A stone on a string makes a vertical circle of radius $r$. What is its minimum speed at the highest point?',
    [r'$\sqrt{3gr}$',r'$\sqrt{2gr}$',r'$\sqrt{gr}$',r'$\sqrt{\frac{gr}{2}}$']),
63:(r'A 0.2 kg stone is tied to a 0.1 m string and whirled vertically. The tension is 52 N at the lowest point. What is its speed there?',
    ['4 m/s','5 m/s','6 m/s','7 m/s']),
64:(r'A pendulum of length $\ell$ is released from angle $\theta$ to the vertical. What is its speed at the lowest point?',
    [r'$\sqrt{2g\ell(1+\cos\theta)}$',r'$\sqrt{2g\ell\sin\theta}$',r'$\sqrt{2g\ell(1-\cos\theta)}$',r'$\sqrt{2g\ell}$']),
}
# Complete the source-page transcription: no text-layer stem or choice drafts
# are eligible to enter the preview. The original REPAIRS table above is kept
# for a trace of the hard formula cases; these entries finish the easy cases.
REPAIRS.update({
 2:(r'A particle travels around a circle of radius $r$ with uniform angular speed $\omega$. What is the magnitude of its acceleration?',
    [r'$\frac{\omega^2}{r}$',r'$\frac{\omega}{r}$',r'$v\omega$','$vr$']),
 3:('A car travels on a circular road, describing equal angles about the centre in equal time intervals. Which statement about its velocity is true?',
    ['Its velocity is constant','Its speed is constant but its velocity changes direction',
     'Both magnitude and direction of its velocity change','Its velocity points towards the centre']),
 4:('An insect moves steadily around a circular groove of radius 12 cm, completing 7 revolutions in 100 s. What is its linear speed?',
    ['2.3 cm/s','5.3 cm/s','0.44 cm/s','None of these']),
 5:('A particle makes two revolutions per second around a circle of radius 25 cm. What is its acceleration in m/s²?',
    [r'$\pi^2$',r'$8\pi^2$',r'$4\pi^2$',r'$2\pi^2$']),
 6:('A particle moves around a circle, describing equal angles in equal times. What happens to its velocity vector?',
    ['It remains constant','Its magnitude changes','Its direction changes','Both its magnitude and direction change']),
 7:('A 2 kg mass is whirled in a horizontal circle on a string at an initial rate of 5 rpm. If the radius stays fixed and tension doubles, what is its approximate new rate?',
    ['7 rpm','14 rpm','10 rpm','20 rpm']),
 9:('A force of constant magnitude acts on a particle, always perpendicular to its velocity, and the motion is planar. What follows?',
    ['Its velocity is constant','Its kinetic energy is constant','Its acceleration is constant','It moves in a straight line']),
 10:(r'For motion along a circle, angular displacement is $\theta=2t^3+0.5$ radians, with $t$ in seconds. What is the angular velocity after 2 s?',
     ['8 rad/s','12 rad/s','24 rad/s','36 rad/s']),
 12:(r'A body moves around a circle with constant angular velocity. What is the magnitude of its angular acceleration?',
     [r'$r\omega^2$','Constant','Zero','None of the above']),
 14:('A stone is tied to a 50 cm string and whirled in a horizontal circle at constant speed. It makes 10 revolutions in 20 s. What is the magnitude of its acceleration?',
     ['493 cm/s²','720 cm/s²','860 cm/s²','990 cm/s²']),
 15:('In non-uniform accelerated circular motion, which velocity and acceleration directions are correct?',
     ['Velocity is radial and acceleration only tangential','Velocity is tangential and acceleration only radial',
      'Velocity is radial and acceleration has radial and tangential components',
      'Velocity is tangential and acceleration has radial and tangential components']),
 16:('What is the angular speed of a particle completing 100 circular orbits per minute?',
     ['1.66 rad/s','10.47 rad/s','10.47 degree/s','60 degree/s']),
 18:('What is the angular velocity of a clock’s minute hand?',
     [r'$\frac\pi{30}$ rad/s',r'$8\pi$ rad/s',r'$\frac{2\pi}{1800}$ rad/s',r'$\frac\pi{1800}$ rad/s']),
 19:('A car travels at 30 m/s on a circular path of radius 500 m while its speed increases at 2 m/s². What is its total acceleration?',
     ['9.8 m/s²','1.8 m/s²','2 m/s²','2.7 m/s²']),
 20:('A particle rotates uniformly in a horizontal circle. Which statement is true?',
     ['No force acts on the particle','Its velocity is constant','It has no acceleration','No work is done']),
 21:('A 1 kg body tied to a string revolves horizontally at 3 revolutions per second around a circle of radius 0.1 m; ignore gravity. What are its linear speed, acceleration and string tension?',
     ['1.88 m/s, 35.5 m/s², 35.5 N','2.88 m/s, 45.5 m/s², 45.5 N','3.88 m/s, 55.5 m/s², 55.5 N','None of these']),
 23:('A wheel rotates at 70 rad/s and has radius 0.5 m. What is the linear speed at its rim?',
     ['70 m/s','35 m/s','30 m/s','20 m/s']),
 25:('A flywheel at 600 rev/min is uniformly decelerated to rest over 2 minutes. What is the magnitude of its angular deceleration?',
     [r'$\frac\pi6$ rad/s²',r'$10\pi$ rad/s²',r'$\frac1{12}$ rad/s²','300 rad/s²']),
 27:('What is the angular acceleration of a particle travelling at uniform speed along a circle?',
     ['Uniform but non-zero','Zero','Variable','Cannot be predicted from the information given']),
 28:('If both the speed and radius of a body in circular motion are tripled, how does the centripetal force change?',
     ['Doubles','Remains equal to its previous value','Triples','Falls to one third']),
 29:('A body moves at constant speed around a circle. Which statement is true?',
     ['It has no acceleration','No force acts on it','Its velocity stays constant','No work is done on it']),
 30:('A pendulum hangs from the roof of a railroad car travelling around a circular track. Which way does it incline?',
     ['Forward','Backward','Towards the centre of the track','Away from the centre of the track']),
 32:('A 0.1 m string supports a 100 g body rotating in a horizontal circle and breaks above 100 N. What is the maximum angular speed?',
     ['100 rad/s','1000 rad/s','10000 rad/s','0.1 rad/s']),
 33:('A particle’s circular-path radius doubles while its rotation frequency stays the same. If its initial centripetal force is $F$, what is the final force?',
     ['$F$',r'$\frac F2$','$4F$','$2F$']),
 34:('A 0.5 kg ball travels at 4 m/s on a circle of radius 0.4 m. What is the centripetal force?',
     ['10 N','20 N','40 N','80 N']),
 37:('In uniform circular motion, how are the velocity and acceleration vectors related?',
     ['Perpendicular','Same direction','Opposite directions','Not related']),
 38:('A 10 cm string breaks above 10 N. A 250 g stone rotates on it in a horizontal circle. What is the maximum angular speed?',
     ['20 rad/s','40 rad/s','100 rad/s','200 rad/s']),
 41:('A motorcycle driver doubles speed while taking the same turn. By what factor does the inward force change?',
     ['Double','Half','4 times',r'$\frac14$ times']),
 42:('What force is required to keep a body in uniform circular motion?',
     ['Centripetal force','Centrifugal force','Resistance','None of the above']),
 43:('Why may a car taking a turn on a horizontal road be thrown off the road?',
     ['Gravitational force','Lack of adequate centripetal force',
      'Rolling friction between tyres and road','Reaction of the road']),
 44:('A 1000 kg car negotiates a banked curve of radius 90 m on a frictionless road. At a bank angle of 45°, what is its speed?',
     ['5 m/s','10 m/s','20 m/s','30 m/s']),
 47:(r'A simple pendulum oscillates through angular displacement $\theta$ in a vertical plane. At which position is its string tension equal to $mg\cos\theta$?',
     ['Always','Never','At the extreme positions','At the mean position']),
 48:(r'A pendulum bob has speed 3 m/s at its lowest position. What is its speed at $60^\circ$ to the vertical if its length is 0.5 m and $g=10$ m/s²?',
     ['2 m/s','1 m/s','4 m/s','3 m/s']),
 50:('A 1 kg stone on a 1 m string is whirled in a vertical circle. If its speed at the highest point is 4 m/s, what is the tension there?',
     ['6 N','16 N','5 N','10 N']),
 51:('At what point can the tension in the string vanish for a particle moving in a vertical circle?',
     ['Highest point','Lowest point','At any point','At a point level with the centre']),
 52:('A stone attached to a string is whirled in a vertical circle. When is string tension greatest?',
     ['When horizontal','When vertical with the stone at its highest point',
      'When vertical with the stone at its lowest point','When at 45° to the vertical']),
 58:(r'A mass on a string moves at a uniform speed of 5 m/s around the vertical circle shown. If its string breaks at $P$, how high above $P$ does it rise? Take $g=10$ m/s².',
     ['1 m','0.5 m','1.75 m','1.25 m']),
 61:('A mass on a string moves around the vertical circle shown. If its average speed increases, at which marked point is its string most likely to break?',
     ['A','B','C','D']),
})
# Diagram-only crops in source PDF page, x0, y0, x1, y1 (PDF points).
FIGURES={
 49:(7,195,612,284,715),54:(8,155,178,285,251),
 58:(8,149,674,238,735),60:(8,397,298,530,389),61:(8,435,512,531,590),
}
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
    src=next(s for s in json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())['sources'] if s['source_pdf']==NAME)
    raw=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(raw)==src['sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==13
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if r['source_pdf']==NAME and r['exercise']=='ex1']
    # Independently read from the printed answer grid on PDF p.9. The text
    # layer's candidate cells may only serve as a cross-check, never the key.
    keys=[2,3,2,2,3,3,1,4,2,3,1,3,4,1,4,
          2,3,4,4,4,1,1,2,2,1,4,2,3,4,4,
          3,1,4,2,4,3,1,1,1,2,3,1,2,4,2,
          1,3,1,1,1,1,3,1,2,2,3,3,4,1,2,
          2,3,2,3]
    assert len(rows)==64 and len(REPAIRS)==64 and len(keys)==64
    assert src['sections'][0]['text_layer_key_candidate']==keys
    (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figs={}
    for n,(page,x0,y0,x1,y1) in FIGURES.items():
        ref=f'pdf-figures/physics-circular-ex1-q{n:03}.png';file=OUT/'images'/ref
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(x0,y0,x1,y1),alpha=False).save(file)
        figs[n]={'ref':ref,'sha256':sha(file.read_bytes()),'pdf_page':page,'clip_points':[x0,y0,x1,y1]}
    audit=[];entries=[]
    for n,row in enumerate(rows,1):
        assert row['printed_number_candidate']==n,(n,'number mismatch')
        assert n in row['number_markers_in_fragment'],(n,'missing marker')
        stem,opts=REPAIRS[n]
        assert stem is not None and opts is not None,(n,'text-layer fallback forbidden')
        assert stem and opts and len(opts)==4 and all(opts),(n,'no ordered alternatives')
        stem=' '.join(stem.split());opts=[' '.join(x.split()) for x in opts]
        assert all(ord(c)>=32 for c in stem+' '.join(opts)),(n,'control char')
        assert not any(bad in stem for bad in ('$//','EXERCISE','PHYSICS :','DYNAMICS OF','BANKING OF','VERTICAL CIRCULAR')),(n,'header leak')
        assert not any(bad in stem+' '.join(opts) for bad in ('\uf06c','\uf072','\uf020','\uf8eb','\uf8f6','\uf8ed','\uf8f8','\uf041')),(n,'symbol leak')
        ident=f'physics-circular-pdf-ex1-q{n:03}';key=keys[n-1]
        figure=figs.get(n);refs=[figure['ref']] if figure else []
        entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':opts,'a':key,
             'acceptedCorrect':[key-1],'c':'Motion in a Plane','source':'allen-pdf-circular-motion',
             'section':'ex1','sourcePdf':NAME,'sourcePage':row['code_pdf_page'],
             'lockOrder':True,'img':refs,'optionImages':[[],[],[],[]],
             'note':(f'Exercise 1 · Q{n} · PDF p.{row["code_pdf_page"]} · {row["publisher_code_candidate"]}'
                     + (' · Source option 2 prints only “m” (no number)' if n==26 else '')),
             'pdfReviewComplete':False})
        audit.append({'id':ident,'exercise':'ex1','printed_number':n,'pdf_page':row['code_pdf_page'],
           'publisher_code':row['publisher_code_candidate'],'printed_key':key,
           'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),
           'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(s.encode()) for s in opts],
           'transcribed_from_print':True,'figure':figure,
           'source_problem':('Option 2 is only “m” on the printed page' if n==26 else None)})
    name='physics-motion-in-a-plane-allen-pdf-circular-ex1.json'
    bank={'sourceId':'allen-pdf-circular-motion','sourceLabel':'ALLEN PDF · Circular Motion',
          'exercise':'ex1','exerciseLabel':'Exercise 1','chapter':'Motion in a Plane',
          'subject':'Physics','sourcePdf':NAME,'questions':entries}
    (OUT/'data'/name).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
    review={'status':'UNPUBLISHED SOURCE-PAGE PREVIEW; do not copy to data until visual review passes',
       'source_pdf':NAME,'source_sha256':src['sha256'],'source_pages':[2,3,4,5,6,7,8,9],
       'exercise':'ex1','section_count':64,'printed_key_transcription':keys,
       'banks':[name],'questions':audit,'figures':list(figs.values()),
       'hold_questions':[],
       'independent_scientific_answer_verification':False,'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    idx=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert idx['chapterCounts']['Physics|Motion in a Plane']==25
    assert name not in idx['files'] and not (ROOT/'data'/name).exists()
    idx['files']=sorted(idx['files']+[name]);idx['chapterCounts']['Physics|Motion in a Plane']=89
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(idx,indent=2)+'\n')
    print(f'UNPUBLISHED Circular Motion Exercise I: {len(entries)} candidates, {len(REPAIRS)} reconstructed rows, {len(figs)} proposed crops')
if __name__=='__main__':main()
