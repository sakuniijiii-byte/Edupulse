#!/usr/bin/env python3
"""Prepare an UNPUBLISHED, PARTIAL Circular Motion preview: Exercises II/III only.

Exercise I (64 questions) is deliberately held. These 25 records are manually
reconstructed from printed PDF pp.10–13; no text-layer fragment is published.
"""
import hashlib,json,re
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/circular-partial-preview'
NAME='Circular Motion - Exercise (1).pdf'
KEYS={2:[2,4,1,4,2,1,3,4,4,3,3,4,3,1,3,3,3],3:[1,3,4,1,4,1,3,4]}
# Exercise, number: printed-page bounds for diagram ONLY, in PDF points.
FIGURES={(2,6):(10,385,439,478,519),(2,9):(11,119,405,230,474),
         (2,16):(12,115,174,224,297),(3,3):(13,161,373,270,423)}
# The first element of each entry is a source-page rephrasing that preserves the
# scientific conditions; the next four elements are ordered printed alternatives.
CARDS={
 (2,1):('Two stones of masses $m$ and $2m$ are whirled in horizontal circles of radii $r$ and $r/2$ respectively. If they experience equal centripetal forces, the lighter stone’s tangential speed is $n$ times the heavier stone’s speed. Find $n$.',['1','2','3','4']),
 (2,2):(r'The position vector is $\vec R=4\sin(2\pi t)\hat i+4\cos(2\pi t)\hat j$, with $R$ in metres and $t$ in seconds. Which statement about its motion is wrong?',
         ['The path is a circle of radius 4 m',r'The acceleration vector points along $-\vec R$',r'The magnitude of acceleration is $v^2/R$, where $v$ is the speed','The magnitude of velocity is 8 m/s']),
 (2,3):(r'A 10 g particle moves in a circle of radius 6.4 cm with constant tangential acceleration. Its kinetic energy reaches $8\times10^{-4}$ J at the end of the second revolution after motion begins. Find its tangential acceleration.',
         [r'$0.1\,\mathrm{m/s^2}$',r'$0.15\,\mathrm{m/s^2}$',r'$0.18\,\mathrm{m/s^2}$',r'$0.2\,\mathrm{m/s^2}$']),
 (2,4):(r'What is the minimum speed at the lowest point with which a body of mass $m$ must enter a vertical loop of radius $R$ to complete it?',
         [r'$\sqrt{gR}$',r'$\sqrt{2gR}$',r'$\sqrt{3gR}$',r'$\sqrt{5gR}$']),
 (2,5):(r'A car negotiates a curve of radius $R$ banked at angle $\theta$. The coefficient of friction between its tyres and the road is $\mu_s$. What is its maximum safe speed?',
         [r'$\sqrt{\frac{gR^2(\mu_s+\tan\theta)}{1-\mu_s\tan\theta}}$',
          r'$\sqrt{\frac{gR(\mu_s+\tan\theta)}{1-\mu_s\tan\theta}}$',
          r'$\sqrt{\frac{g(\mu_s+\tan\theta)}{R(1-\mu_s\tan\theta)}}$',
          r'$\sqrt{\frac{g(\mu_s+\tan\theta)}{R^2(1-\mu_s\tan\theta)}}$']),
 (2,6):(r'In the diagram, a particle moves clockwise in a circle of radius $R=2.5$ m. Its total acceleration has magnitude $a=15\,\mathrm{m/s^2}$ and makes the angle shown with the radius. What is its speed?',
         ['5.7 m/s','6.2 m/s','4.5 m/s','5.0 m/s']),
 (2,7):(r'A particle’s position vector is $\vec r=\cos(\omega t)\hat x+\sin(\omega t)\hat y$, where $\omega$ is constant. Which statement is true?',
         [r'Velocity and acceleration are both perpendicular to $\vec r$',r'Velocity and acceleration are both parallel to $\vec r$',
          r'Velocity is perpendicular to $\vec r$ and acceleration points towards the origin',
          r'Velocity is perpendicular to $\vec r$ and acceleration points away from the origin']),
 (2,8):(r'A string of length $\ell$ connects a mass $m$ to a peg on a smooth horizontal table. It moves in a circle with speed $v$. If $T$ is the string tension, what is the net force directed towards the centre?',
         [r'$T+\frac{mv^2}{\ell}$',r'$T-\frac{mv^2}{\ell}$','Zero','$T$']),
 (2,9):(r'A body starts from rest and slides down a frictionless track from height $h$, as drawn. It just completes a vertical circle of diameter $AB=D$. Find $h$.',
         [r'$\frac32D$','$D$',r'$\frac75D$',r'$\frac54D$']),
 (2,10):(r'A 10 kg block rests against the inside wall of a vertical cylindrical drum of radius 1 m. The coefficient of friction is 0.1. With $g=10\,\mathrm{m/s^2}$, what minimum angular speed of the drum keeps the block stationary?',
          [r'$\sqrt{10}$ rad/s',r'$\frac{10}{2\pi}$ rad/s','10 rad/s',r'$10\pi$ rad/s']),
 (2,11):('A mass $m$ is whirled on a thin wire in a vertical circle. When is the wire most likely to break?',
          ['At the highest point','When horizontal','At the lowest point','At 60° from the vertical']),
 (2,12):(r'Two particles $A$ and $B$ move uniformly in concentric circles of radii $r_A$ and $r_B$ with speeds $v_A$ and $v_B$. They have the same period. What is the ratio of the angular speeds of $A$ to $B$?',
          [r'$r_A:r_B$',r'$v_A:v_B$',r'$r_B:r_A$','1 : 1']),
 (2,13):(r'A particle starts from rest and moves around a circle of radius $r$. It reaches speed $V_0$ during the $n$th round. What is its angular acceleration?',
          [r'$\frac{V_0}{n}$ rad/s²',r'$\frac{V_0^2}{2\pi nr^2}$ rad/s²',r'$\frac{V_0^2}{4\pi nr^2}$ rad/s²',r'$\frac{V_0^2}{4\pi nr}$ rad/s²']),
 (2,14):(r'A wheel speeds up from 360 rpm to 1200 rpm in 14 seconds. What is its angular acceleration?',
          [r'$2\pi$ rad/s²',r'$28\pi$ rad/s²',r'$120\pi$ rad/s²','1 rad/s²']),
 (2,15):(r'A mass $m$ moves on a string in a vertical circle of radius $r$. Its speed at the lowest point is $\sqrt{7gr}$. What is the string tension there?',
          ['$6mg$','$7mg$','$8mg$','$mg$']),
 (2,16):(r'A ball of mass $m$ on a string of length $L$ has horizontal speed $\sqrt{10gL}$ at its lowest point. In the diagram it rises to an angle of $60^\circ$. What is the ratio of tensions $T_2/T_1$ at the raised and initial positions?',
          [r'$\frac{17}{21}$',r'$\frac{19}{21}$',r'$\frac{19}{22}$',r'$\frac{17}{23}$']),
 (2,17):('In what direction is the angular acceleration of a body moving around the circumference of a circle?',
          ['Along the radius towards the centre','Along the tangent to its position','Along the axis of rotation','Along the radius away from the centre']),
 (3,1):(r'A wheel has constant angular acceleration $3.0\,\mathrm{rad/s^2}$ and angular speed $\omega_0=3$ rad/s at $t=0$. It turns through 120 rad during a certain 4.0-second interval. When does that interval begin?',
         ['7 s','9 s','4 s','10 s']),
 (3,2):('If the maximum safe speed on a banked road is raised by 10% at the same banking angle, from what value must its 20 m curve radius change?',
         ['16 m','18 m','24.20 m','30.5 m']),
 (3,3):(r'Three identical particles are joined by three equal lengths of thread as drawn, rotating in a horizontal plane. If the outermost particle has speed $v_0$, what is the ratio of tensions from the outermost section to the innermost section ($BC:AB:OA$)?',
         ['3 : 5 : 7','3 : 4 : 5','7 : 11 : 6','3 : 5 : 6']),
 (3,4):(r'A mass $m$ is attached to a rod of length $\ell$ pivoted at its other end. What minimum speed at the bottom lets it complete a vertical circle?',
         [r'$\sqrt{4g\ell}$',r'$\sqrt{3g\ell}$',r'$\sqrt{5g\ell}$',r'$\sqrt{g\ell}$']),
 (3,5):(r'A stone on a string of length $\ell$ is whirled in a vertical circle. Its speed is $u$ at the lowest point. What is the magnitude of its change in velocity when the string becomes horizontal? Take $g$ as gravitational acceleration.',
         [r'$\sqrt{u^2-g\ell}$',r'$u-\sqrt{u^2-2g\ell}$',r'$\sqrt{2g\ell}$',r'$\sqrt{2(u^2-g\ell)}$']),
 (3,6):(r'A tube of length $L$ is full of incompressible liquid of mass $M$ and closed at both ends. It rotates horizontally about one end with angular speed $\omega$. What force does the liquid exert at the other end?',
         [r'$\frac{ML\omega^2}{2}$',r'$\frac{ML^2\omega}{2}$',r'$ML\omega^2$',r'$\frac{ML^2\omega^2}{2}$']),
 (3,7):(r'A roller coaster is designed for weightlessness at the top of a hill of curvature radius 20 m. If $g=10\,\mathrm{m/s^2}$, between which speeds should the car travel at the top?',
         ['16 and 17 m/s','13 and 14 m/s','14 and 15 m/s','15 and 16 m/s']),
 (3,8):(r'A record turns at angular speed $\omega$. A coin lies at radius $r$ from its centre, with coefficient of static friction $\mu$. Under which condition does the coin turn with the record?',
         [r'$r\geq\frac{\mu g}{\omega^2}$',r'$r=\mu g\omega^2$',r'$r<\frac{\omega^2}{\mu g}$',r'$r\leq\frac{\mu g}{\omega^2}$']),
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    intake=json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text());src=next(s for s in intake['sources'] if s['source_pdf']==NAME)
    pdf=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(pdf)==src['sha256']
    doc=pymupdf.open(stream=pdf,filetype='pdf');assert len(doc)==13
    assert [s['text_layer_key_candidate'] for s in src['sections'][1:]]==[KEYS[2],KEYS[3]]
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if r['source_pdf']==NAME and r['exercise'] in ('ex2','ex3')]
    assert len(rows)==25 and len(CARDS)==25
    (OUT/'data').mkdir(parents=True,exist_ok=True);(OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figures={}
    for (ex,n),(page,x0,y0,x1,y1) in FIGURES.items():
        ref=f'pdf-figures/physics-circular-partial-ex{ex}-q{n:03}.png';target=OUT/'images'/ref
        doc[page-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(x0,y0,x1,y1),alpha=False).save(target)
        figures[(ex,n)]={'ref':ref,'sha256':sha(target.read_bytes()),'pdf_page':page,'clip_points':[x0,y0,x1,y1]}
    audit=[];names=[]
    for ex in (2,3):
        entries=[];part=[r for r in rows if r['exercise']==f'ex{ex}'];assert len(part)==len(KEYS[ex])
        for n,row in enumerate(part,1):
            assert row['printed_number_candidate']==n,(ex,n)
            assert n in row['number_markers_in_fragment'] or (ex,n)==(3,1),(ex,n)
            stem,options=CARDS[(ex,n)];assert stem and len(options)==4 and all(options)
            assert not any(ord(c)<32 and c not in '\r\n' for c in stem+' '.join(options)),(ex,n)
            ident=f'physics-circular-pdf-ex{ex}-q{n:03}';key=KEYS[ex][n-1]
            fig=figures.get((ex,n));refs=[fig['ref']] if fig else []
            entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':options,'a':key,
                 'acceptedCorrect':[key-1],'c':'Motion in a Plane','source':'allen-pdf-circular-motion',
                 'section':f'ex{ex}','sourcePdf':NAME,'sourcePage':row['code_pdf_page'],
                 'lockOrder':True,'img':refs,'optionImages':[[],[],[],[]],
                 'note':f'Exercise {ex} · Q{n} · PDF p.{row["code_pdf_page"]} · {row["publisher_code_candidate"]}',
                 'pdfReviewComplete':False})
            audit.append({'id':ident,'exercise':f'ex{ex}','printed_number':n,'pdf_page':row['code_pdf_page'],
                'publisher_code':row['publisher_code_candidate'],'printed_key':key,
                'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),
                'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(s.encode()) for s in options],
                'figure':fig})
        name=f'physics-motion-in-a-plane-allen-pdf-circular-ex{ex}.json';names.append(name)
        bank={'sourceId':'allen-pdf-circular-motion','sourceLabel':'ALLEN PDF · Circular Motion (Exercises II/III; Exercise I held)',
              'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
              'chapter':'Motion in a Plane','subject':'Physics','sourcePdf':NAME,'questions':entries}
        (OUT/'data'/name).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n')
    glyph_pages=[]
    for i,page in enumerate(doc,1):
        text=page.get_text();glyph=''.join(c['c'] for b in page.get_text('rawdict')['blocks'] if b['type']==0
                     for l in b['lines'] for s in l['spans'] for c in s['chars'])
        assert ''.join(glyph.split())==''.join(text.split()),i
        glyph_pages.append({'pdf_page':i,'glyph_sha256':sha(glyph.encode()),'text_sha256':sha(text.encode())})
    record={'status':'UNPUBLISHED PARTIAL SOURCE-PAGE PREVIEW','source_pdf':NAME,'source_sha256':src['sha256'],
        'section_counts':{'ex1_held':64,'ex2_preview':17,'ex3_preview':8},'printed_keys':KEYS,
        'independently_read_printed_key_cells':89,'held_exercise':'ex1','held_count':64,
        'page_glyphs':glyph_pages,'banks':names,'questions':audit,'figures':list(figures.values()),
        'all_scientific_answers_independently_verified':False,'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text());assert index['chapterCounts']['Physics|Motion in a Plane']==0
    index['files']=sorted(index['files']+names);index['chapterCounts']['Physics|Motion in a Plane']=25
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print('UNPUBLISHED Circular Motion: 25 manually reconstructed Exercises II/III cards, 4 source crops; Exercise I 64 held')
if __name__=='__main__':main()
