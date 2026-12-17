#!/usr/bin/env python3
"""Prepare UNPUBLISHED Modern Physics II / Nuclei overlay, source review required.

Printed answer-grid rows are transcribed from the rendered PDF pp.5,7,9.
Formula/diagram layouts are repaired from page renders, not blindly flattened.
"""
import hashlib
import json
import re
from pathlib import Path
import pymupdf

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.cache/new-physics-review/nuclei-preview'
NAME='MODERN PHYSICS 2 EX (1).pdf'
COUNTS=[53,11,18]
KEYS=[
 [4,3,3,1,1,4,2,3,4,1,4,3,2,2,2,4,1,3,4,1,1,3,2,2,2,3,2,2,3,1,2,2,1,1,1,3,1,3,4,3,2,3,4,4,1,4,3,4,4,1,3,2,3],
 [4,1,2,1,2,3,2,4,3,2,2],
 [2,4,4,2,4,3,2,1,2,4,2,1,3,1,4,3,1,3],
]
# (stem or None, four ordered choices or None). All rewritten values use the
# rendered printed sheet, not inferred correct answers. Keep raw strings for TeX.
REPAIRS={
 (1,1):(None,[r'$10^1$',r'$10^5$',r'$10^{10}$',r'$10^{15}$']),
 (1,3):(None,[r'$10^{13}$ kg/m³',r'$10^{15}$ kg/m³',r'$10^{17}$ kg/m³',r'$10^{19}$ kg/m³']),
 (1,4):(r'A nucleus represented by $^A_ZX$ has:',None),
 (1,5):(None,[r'$^{74}_{34}\mathrm{Se}$, $^{71}_{31}\mathrm{Ga}$',r'$^{84}_{38}\mathrm{Sr}$, $^{86}_{38}\mathrm{Sr}$',
                 r'$^{92}_{42}\mathrm{Mo}$, $^{92}_{40}\mathrm{Zr}$',r'$^{40}_{20}\mathrm{Ca}$, $^{32}_{16}\mathrm{S}$']),
 (1,6):(r'The radius of a $^9_4\mathrm{Be}$ nucleus is half the radius of a Ge nucleus. How many nucleons does Ge have?',None),
 (1,7):(r'If the radius of $^{27}_{13}\mathrm{Al}$ is about 3.6 fm, what is the approximate radius of $^{125}_{52}\mathrm{Te}$?',
          ['4.8 fm','6.0 fm','9.6 fm','12.0 fm']),
 (1,8):(r'How much energy is released if 10 kg of $^{235}\mathrm{U}$ is completely converted into energy?',
          [r'$5\times10^{27}$ MeV',r'$5\times10^{24}$ MeV',r'$9\times10^{17}$ J','All of these']),
 (1,10):(r'$M_n$ and $M_p$ represent the neutron and proton masses. A nucleus of mass $M$ has $N$ neutrons and $Z$ protons. Which relation is correct?',
           [r'$M<NM_n+ZM_p$',r'$M>NM_n+ZM_p$',r'$M=NM_n+ZM_p$',r'$M=N(M_n+M_p)$']),
 (1,11):(r'1 a.m.u. ($1.66\times10^{-27}$ kg) is equal to:',
          [r'$139$ MeV/$c^2$',r'$39$ MeV/$c^2$',r'$93$ MeV/$c^2$',r'$931$ MeV/$c^2$']),
 (1,12):(r'The proton and neutron masses are 1.0073 u and 1.0087 u. Given the $^4_2\mathrm{He}$ nucleus mass is 4.0015 u, what is its binding energy?',
           ['0.0305 J','0.0305 erg','28.4 MeV','0.061 u']),
 (1,13):(None,[r'$m_3=|m_1-m_2|$',r'$m_3<(m_1+m_2)$',r'$m_3>(m_1+m_2)$',r'$m_3=m_1+m_2$']),
 (1,14):(r'A nucleus with $N$ neutrons, $Z$ protons and binding energy $B$ has mass $M(N,Z)$. Which equation gives the nuclear mass?',
           [r'$M=NM_n+ZM_p+Bc^2$',r'$M=NM_n+ZM_p-B/c^2$',
            r'$M=NM_n+ZM_p+B/c^2$',r'$M=NM_n+ZM_p-Bc^2$']),
 (1,15):(None,[r'$6.02\times10^{-27}$ kg',r'$1.66\times10^{-27}$ kg',r'$16.66\times10^{-26}$ kg',r'$6.02\times10^{-26}$ kg']),
 (1,16):(None,['9 J',r'$9\times10^{13}$ J',r'$9\times10^5$ J',r'$9\times10^{10}$ J']),
 (1,17):(r'Which of the four numbered graphs below represents binding energy per nucleon $B_N$ versus mass number $A$?',
           ['Graph (1)','Graph (2)','Graph (3)','Graph (4)']),
 (1,18):(None,[r'$F_{pp}<F_{pn}=F_{nn}$',r'$F_{pp}>F_{pn}=F_{nn}$',
                  r'$F_{pp}=F_{pn}=F_{nn}$',r'$F_{pp}<F_{pn}<F_{nn}$']),
 (1,22):(r'For $A^{240}\to B^{100}+C^{140}+Q$, the binding energies per nucleon of A, B and C are 7.6, 8.1 and 8.1 MeV respectively. Approximately how large is $Q$?',None),
 (1,23):(r'How much energy is released when 2 moles of $^{235}\mathrm{U}$ undergo fission?',
           [r'$10^{24}$ MeV',r'$24\times10^{25}$ MeV',r'$10^{24}$ J',r'$10^{24}$ kWh']),
 (1,26):(None,[r'$^{238}_{92}\mathrm{U}$',r'$^{239}_{93}\mathrm{Np}$',r'$^{235}_{92}\mathrm{U}$',r'$^4_2\mathrm{He}$']),
 (1,28):(r'Complete the nuclear reaction $^{235}_{92}\mathrm{U}+^1_0n\to{}^{144}_{56}\mathrm{Ba}+\cdots+3\,{}^1_0n$. Which nuclide is missing?',
           [r'$^{89}_{26}\mathrm{Kr}$',r'$^{89}_{36}\mathrm{Kr}$',r'$^{90}_{26}\mathrm{Sr}$',r'$^{89}_{38}\mathrm{Sr}$']),
 (1,29):(r'For $^{11}_{6}\mathrm{C}\to{}^{11}_{5}\mathrm{B}+\beta^++X$, what particle is $X$?',None),
 (1,30):(r'In the reaction $X(n,\alpha)\,{}^7_3\mathrm{Li}$, what is $X$?',
           [r'$^{10}_5\mathrm{B}$',r'$^9_5\mathrm{B}$',r'$^{11}_4\mathrm{Be}$',r'$^4_2\mathrm{He}$']),
 (1,31):(r'Why is energy released in nuclear fission? Consider: (a) a small amount of mass is converted to energy; (b) total fragment binding energy exceeds that of the parent; (c) total fragment binding energy is less than the parent; (d) total fragment binding energy equals the parent.',
           ['(a) and (c)','(a) and (b)','(a) and (d)','All']),
 (1,33):(r'If each fission of $^{235}_{92}\mathrm{U}$ releases 200 MeV, how many fissions per second produce 1 kW of power?',
           [r'$3.125\times10^{13}$',r'$3.125\times10^{14}$',r'$3.125\times10^{15}$',r'$3.125\times10^{16}$']),
 (1,36):(r'In $^{40}_{20}\mathrm{Ca}+X\to{}^{43}_{21}\mathrm{Sc}+{}^1_1\mathrm{H}$, what is $X$?',None),
 (1,38):(r'For $^2_1\mathrm{H}+{}^3_1\mathrm{H}\to{}^4_2\mathrm{He}+{}^1_0n$, the binding energies of the three nuclei are $a,b,c$ respectively. What energy is released?',None),
 (1,39):(r'In fission, what is the ratio $\frac{\text{mass of products}}{\text{mass of parent nucleus}}$?',None),
 (1,41):(r'A deuteron has binding energy 2.2 MeV and $^4_2\mathrm{He}$ has binding energy 28 MeV. What energy is released by fusion of two deuterons into one helium nucleus?',None),
 (1,42):(r'A radioactive source emits $\alpha$, $\beta$, and $\gamma$ particles in the electric field shown below. Which paths are followed by $\alpha,\beta,\gamma$ respectively?',None),
 (1,43):(r'$^{238}_{90}X$ decays to $^{222}_{83}Y$. How many $\beta^-$ particles are emitted?',None),
 (1,44):(r'In $^{238}_{92}\mathrm{U}\to{}^{206}_{82}\mathrm{Pb}$, how many $\alpha$ and $\beta$ particles are emitted?',None),
 (1,46):(r'When $^{238}_{90}\mathrm{Th}$ changes to $^{222}_{83}\mathrm{Bi}$, how many $\alpha$ and $\beta$ particles are emitted?',None),
 (1,47):(r'$X\xrightarrow{\alpha}X_1\xrightarrow{\beta}X_2\xrightarrow{\alpha}X_3\xrightarrow{\gamma}X_4$. If $X$ has atomic number 72 and mass number 180, what are the mass and atomic numbers of $X_4$?',None),
 (1,50):(r'The reaction $^A_ZX\to{}^A_{Z+1}Y+{}^0_{-1}e+\bar\nu$ represents which process?',
           ['$\\beta$-decay','$\\gamma$-decay','fusion','fission']),
 (1,52):(r'In $^A_ZX\to{}^A_{Z+1}Y\to{}^{A-4}_{Z-1}B^*\to{}^{A-4}_{Z-1}B$, which particles are emitted in sequence?',None),
 (1,53):(r'A nucleus $^m_nX$ emits one $\alpha$ and two $\beta^-$ particles. Which resulting nuclide is correct?',
           [r'$^{m-6}_{n-4}Z$',r'$^{m-6}_{n}Z$',r'$^{m-4}_{n}X$',r'$^{m-4}_{n-2}Y$']),
 (2,1):(r'For $^7_3\mathrm{Li}$ and $^4_2\mathrm{He}$, binding energies per nucleon are 5.60 and 7.06 MeV. In $^7_3\mathrm{Li}+{}^1_1\mathrm{H}\to2\,{}^4_2\mathrm{He}+Q$, what is $Q$?',None),
 (2,2):(r'If the radius of $^{27}_{13}\mathrm{Al}$ is $R_{\mathrm{Al}}$, what is the approximate radius of $^{125}_{53}\mathrm{Te}$?',
          [r'$\frac53R_{\mathrm{Al}}$',r'$\frac35R_{\mathrm{Al}}$',
           r'$\left(\frac{13}{53}\right)^{1/3}R_{\mathrm{Al}}$',r'$\left(\frac{53}{13}\right)^{1/3}R_{\mathrm{Al}}$']),
 (2,5):(r'Bombarding $^{235}_{92}\mathrm{U}$ with a neutron gives $^{89}_{36}\mathrm{Kr}$, three neutrons and what other nuclide?',
          [r'$^{103}_{36}\mathrm{Kr}$',r'$^{144}_{56}\mathrm{Ba}$',r'$^{91}_{40}\mathrm{Zr}$',r'$^{101}_{36}\mathrm{Kr}$']),
 (2,6):(None,[r'$0.5\times10^{13}$ J',r'$4.5\times10^{16}$ J',r'$4.5\times10^{13}$ J',r'$1.5\times10^{13}$ J']),
 (2,9):(r'A radioactive nucleus $^A_ZX$ decays through $B$ (atomic number $Z-1$), $C$ ($Z-3$), and $D$ ($Z-2$). Which particles are emitted in sequence?',None),
 (2,10):(r'In $^{22}_{11}\mathrm{Na}\to X+e^++\nu$, what is $X$?',
           [r'$^{23}_{10}\mathrm{Ne}$',r'$^{22}_{10}\mathrm{Ne}$',r'$^{22}_{12}\mathrm{Mg}$',r'$^{23}_{11}\mathrm{Na}$']),
 (3,1):(r'Approximately how many grams of $^{235}\mathrm{U}$ must be fissioned per second to operate a 10 kW reactor?',
          [r'$1.2\times10^{-5}$ g/s',r'$1.2\times10^{-7}$ g/s',r'$1.2\times10^{-9}$ g/s',r'$1.2\times10^{-13}$ g/s']),
 (3,2):(r'For $^2_1\mathrm{H}+{}^2_1\mathrm{H}\to{}^3_2\mathrm{He}+n+3.2$ MeV, how much energy is generated by fusing 2 kg of deuterons (approximately)?',
          [r'$10^{30}$ eV',r'$5\times10^{23}$ MeV',r'$10^{22}$ MeV',r'$10^{33}$ eV']),
 (3,3):(r'Approximately how much energy is released by fission of 1 kg of $^{235}\mathrm{U}$?',
          [r'$8\times10^{10}$ kWh',r'$5\times10^{30}$ eV',r'$10^{10}$ J',r'$5\times10^{26}$ MeV']),
 (3,6):(None,['1000',r'$2\times10^8$',r'$3.125\times10^{16}$','931']),
 (3,8):(r'The nuclear radius is $R=R_0A^{1/3}$ with $R_0=1.3$ fm. What is the approximate volume of $^8_4\mathrm{Be}$?',
          [r'$7\times10^{-38}$ cc',r'$7\times10^{-29}$ cc',r'$7\times10^{-45}$ cc','none of the above']),
 (3,9):(r'Atomic masses are $^{238}\mathrm{U}=238.05079$ u, $^{234}\mathrm{Th}=234.04363$ u, and $^4\mathrm{He}=4.00260$ u. What energy is released in the alpha decay of $^{238}\mathrm{U}$?',None),
 (3,10):(r'Fission of one $^{235}_{92}\mathrm{U}$ nucleus releases 250 MeV. How many fissions per second produce 1 MW of power?',
           [r'$9.2\times10^{17}$',r'$6.3\times10^{23}$',r'$1.6\times10^{19}$',r'$2.5\times10^{16}$']),
 (3,11):(r'A $^{12}_{6}\mathrm{C}$ nucleus is split into three alpha particles. What energy is required if the mass of an He atom is 4.00388 u and the mass of a $^{12}_{6}\mathrm{C}$ atom is 12.0000 u?',
           ['3.405 MeV','10.837 MeV','8.133 MeV','12.573 MeV']),
 (3,13):(r'A deuteron ($^2_1\mathrm{H}$) has binding energy 1.15 MeV per nucleon, and an alpha particle has 7.1 MeV per nucleon. For $^2_1\mathrm{H}+{}^2_1\mathrm{H}\to{}^4_2\mathrm{He}+Q$, what is $Q$?',
           ['33.0 MeV','28.4 MeV','23.8 MeV','4.6 MeV']),
 (3,14):(r'For $^1_1\mathrm{H}+{}^3_1\mathrm{H}\to{}^2_1\mathrm{H}+{}^2_1\mathrm{H}$, atomic masses are 1.007825 u, 3.016049 u and 2.014102 u respectively. What is the reaction Q-value?',None),
 (3,15):(r'A nucleus $^A_ZX$ emits three $\alpha$ particles and five $\beta^-$ particles. What is the ratio of neutrons to protons in the daughter nucleus?',
           [r'$\frac{A-Z-12}{Z-6}$',r'$\frac{A-Z}{Z-1}$',r'$\frac{A-Z-11}{Z-6}$',r'$\frac{A-Z-11}{Z-1}$']),
 (3,16):(r'$^{238}_{92}\mathrm{U}$ emits 8 alpha and 6 beta-minus particles. What is the daughter neutron/proton ratio?',None),
 (3,18):(r'A $^7_3\mathrm{Li}$ nucleus has mass 0.042 u less than its separate nucleons. What is its approximate binding energy per nucleon?',None),
}
# (exercise, number) -> (PDF page, x0,y0,x1,y1) source coordinates.
FIGURES={
 (1,17):(3,45,425,295,550),
 (1,42):(5,217,132,295,199),
}

def sha(b):return hashlib.sha256(b).hexdigest()
def clean(text,n):
    matches=list(re.finditer(r'(?<!\d)'+str(n)+r'\.\s',text))
    if not matches:raise ValueError((n,text[:120]))
    return text[matches[-1].end():].strip()

def main():
    intake=json.loads((ROOT/'data/pdf-new-physics-intake.json').read_text())
    src=next(s for s in intake['sources'] if s['source_pdf']==NAME)
    raw=(ROOT/'source-pdfs'/NAME).read_bytes();assert sha(raw)==src['sha256']
    doc=pymupdf.open(stream=raw,filetype='pdf');assert len(doc)==9
    rows=[r for r in json.loads((ROOT/'.cache/new-physics-review/candidates.json').read_text())['rows'] if r['source_pdf']==NAME]
    assert len(rows)==82 and list(map(len,KEYS))==COUNTS
    assert [s['text_layer_key_candidate'] for s in src['sections']]==KEYS
    glyph_pages=[]
    for i,page in enumerate(doc,1):
        text=page.get_text();glyph=''.join(c['c'] for b in page.get_text('rawdict')['blocks'] if b['type']==0
              for line in b['lines'] for span in line['spans'] for c in span['chars'])
        assert ''.join(glyph.split())==''.join(text.split()),i
        glyph_pages.append({'pdf_page':i,'glyph_sha256':sha(glyph.encode()),'text_sha256':sha(text.encode())})
    (OUT/'data').mkdir(parents=True,exist_ok=True)
    (OUT/'images/pdf-figures').mkdir(parents=True,exist_ok=True)
    figures={}
    for (ex,n),(pg,x0,y0,x1,y1) in FIGURES.items():
        file=f'physics-nuclei-modern2-ex{ex}-q{n:03}.png'
        target=OUT/'images/pdf-figures'/file
        doc[pg-1].get_pixmap(matrix=pymupdf.Matrix(4,4),clip=pymupdf.Rect(x0,y0,x1,y1),alpha=False).save(target)
        figures[(ex,n)]={'ref':'pdf-figures/'+file,'sha256':sha(target.read_bytes()),'pdf_page':pg,
                         'clip_points':[x0,y0,x1,y1]}
    audit_rows=[];files=[]
    for ex,count in enumerate(COUNTS,1):
        entries=[];part=[r for r in rows if r['exercise']==f'ex{ex}'];assert len(part)==count
        for n,row in enumerate(part,1):
            assert row['printed_number_candidate']==n and n in row['number_markers_in_fragment'],(ex,n)
            stem,choices=row['stem_draft'],row['choices_draft']
            override=REPAIRS.get((ex,n))
            if override:
                stem=override[0] if override[0] is not None else clean(stem or row['raw_text_layer_candidate'],n)
                choices=override[1] if override[1] is not None else choices
            else: stem=clean(stem,n)
            assert stem and choices and len(choices)==4 and all(choices),(ex,n)
            assert all(ord(c)>=32 or c in '\n\r' for c in stem+' '.join(choices)),(ex,n,'control char')
            stem=' '.join(stem.split());choices=[' '.join(x.split()) for x in choices]
            assert not re.search(r'\(1\).*\(2\)',stem),(ex,n,'choice leak into stem')
            assert not any(x in stem+' '.join(choices) for x in ('$//','ANSWER KEY','www.allen','')),(ex,n)
            ident=f'physics-nuclei-pdf-modern2-ex{ex}-q{n:03}'
            fig=figures.get((ex,n));refs=[fig['ref']] if fig else []
            key=KEYS[ex-1][n-1]
            entries.append({'id':ident,'qKey':ident,'no':n,'q':stem,'o':choices,'a':key,
              'acceptedCorrect':[key-1],'c':'Nuclei','source':'allen-pdf-modern-physics-ii',
              'section':f'ex{ex}','sourcePdf':NAME,'sourcePage':row['code_pdf_page'],
              'lockOrder':True,'img':refs,'optionImages':[[],[],[],[]],
              'note':f'Exercise {ex} · Q{n} · PDF p.{row["code_pdf_page"]} · {row["publisher_code_candidate"]}',
              'pdfReviewComplete':False})
            audit_rows.append({'id':ident,'publisher_code':row['publisher_code_candidate'],
              'exercise':f'ex{ex}','printed_number':n,'pdf_page':row['code_pdf_page'],'printed_key':key,
              'source_fragment_sha256':sha(row['raw_text_layer_candidate'].encode()),
              'stem_sha256':sha(stem.encode()),'ordered_choice_sha256':[sha(x.encode()) for x in choices],
              'figure':fig,'layout_repaired':(ex,n) in REPAIRS})
        filename=f'physics-nuclei-allen-pdf-modern2-ex{ex}.json'
        bank={'sourceId':'allen-pdf-modern-physics-ii','sourceLabel':'ALLEN PDF · Modern Physics II (Nuclei)',
              'exercise':f'ex{ex}','exerciseLabel':f'Exercise {ex}',
              'chapter':'Nuclei','subject':'Physics','sourcePdf':NAME,'questions':entries}
        (OUT/'data'/filename).write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n');files.append(filename)
    audit={'status':'SOURCE-PAGE AND PRINTED-KEY AUDIT; UNPUBLISHED PREVIEW',
      'source_pdf':NAME,'source_sha256':src['sha256'],'section_counts':COUNTS,
      'printed_key_transcription':KEYS,'independently_read_printed_key_cells':82,
      'page_rendered_review_scope':'PDF pp.2–9 inspected with printed grids and structured equations; not independent retyping of every stem or scientific proof of each answer.',
      'page_glyphs':glyph_pages,'banks':files,'questions':audit_rows,
      'figures':list(figures.values()),'all_scientific_answers_independently_verified':False,
      'production_verified':False}
    (OUT/'source-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
    index=json.loads((ROOT/'data/practice-bank-index.json').read_text())
    assert index['chapterCounts']['Physics|Nuclei']==0
    index['files']=sorted(index['files']+files);index['chapterCounts']['Physics|Nuclei']=82
    (OUT/'data/practice-bank-index.json').write_text(json.dumps(index,indent=2)+'\n')
    print(f'UNPUBLISHED Physics Nuclei: 82 cards, {len(REPAIRS)} formula/inline repairs, {len(figures)} source crops')
if __name__=='__main__':main()
