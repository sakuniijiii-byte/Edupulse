// Generates ncert/ncert-catalogue.json — the full NCERT chapter catalogue
// (Biology / Chemistry / Physics, Classes XI & XII) used by the NCERT Library.
//
// Counts are DERIVED from data/practice-bank-index.json at generation time
// (never copied from reports). Reader extracts are linked only for chapters
// that really exist in ncert/ncert-index.json; every other chapter is a
// "hub" (syllabus topic map + linked practice + official NCERT link).
// Run: node scripts/generate-ncert-catalogue.mjs
import { readFile, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

// [id, subject, classLevel, chapterNo|null, title, practiceChapters[], weightage, topics[], legacy?]
const CHAPTERS = [
  // ---- Biology Class XI (rationalised NCERT) ----
  ["the-living-world","Biology",11,1,"The Living World",["Diversity in the Living World"],"Lower",["What is living?","Biodiversity & taxonomy basics","Taxonomic categories: species to kingdom"],0],
  ["biological-classification","Biology",11,2,"Biological Classification",["Biological Classification"],"Medium",["Five-kingdom classification","Kingdom Monera & Protista","Kingdom Fungi","Viruses, viroids, prions & lichens"],0],
  ["plant-kingdom","Biology",11,3,"Plant Kingdom",["Plant Kingdom"],"Medium",["Algae: Chloro-, Phaeo- & Rhodophyceae","Bryophytes","Pteridophytes","Gymnosperms & angiosperms"],0],
  ["animal-kingdom","Biology",11,4,"Animal Kingdom",["Animal Kingdom"],"High",["Basis of classification","Non-chordates: porifera to echinoderms","Chordates & vertebrate classes"],0],
  ["morphology-flowering-plants","Biology",11,5,"Morphology of Flowering Plants",["Morphology and Anatomy of Flowering Plants"],"Medium",["Root, stem & leaf modification","Flower & inflorescence","Fruit, seed and family features"],0],
  ["anatomy-flowering-plants","Biology",11,6,"Anatomy of Flowering Plants",["Morphology and Anatomy of Flowering Plants"],"Medium",["Tissues & tissue systems","Anatomy of root, stem & leaf","Secondary growth"],0],
  ["structural-organisation-animals","Biology",11,7,"Structural Organisation in Animals",["Structural Organisation in Animals"],"Medium",["Animal tissues","Earthworm, cockroach & frog (organ systems)"],0],
  ["cell-unit-of-life","Biology",11,8,"Cell: The Unit of Life",["Cell: The Unit of Life"],"High",["Cell theory & prokaryotic cell","Organelles & membrane system","Cytoskeleton, cilia & flagella"],0],
  ["biomolecules","Biology",11,9,"Biomolecules",["Biomolecules"],"Medium",["Carbohydrates, amino acids & proteins","Lipids & nucleic acids","Enzymes"],0],
  ["cell-cycle-cell-division","Biology",11,10,"Cell Cycle and Cell Division",["Cell Cycle and Cell Division"],"High",["Cell cycle & mitosis","Meiosis & significance"],0],
  ["photosynthesis","Biology",11,11,"Photosynthesis in Higher Plants",["Photosynthesis in Plants"],"High",["Photosynthetic pigments & reactions","C3, C4 & CAM pathways","Photorespiration & factors"],0],
  ["respiration-in-plants","Biology",11,12,"Respiration in Plants",["Respiration in Plants"],"Medium",["Glycolysis, Krebs cycle & ETS","Fermentation","Respiratory quotient"],0],
  ["plant-growth-development","Biology",11,13,"Plant Growth and Development",["Plant Growth and Development"],"Medium",["Growth phases & differentiation","Plant hormones (auxin to ABA)","Photoperiodism & vernalisation"],0],
  ["breathing-exchange-gases","Biology",11,14,"Breathing and Exchange of Gases",["Breathing and Exchange of Gases"],"High",["Respiratory system & mechanism","Gas exchange & transport","Neural & chemical regulation, disorders"],0],
  ["body-fluids-circulation","Biology",11,15,"Body Fluids and Circulation",["Body Fluids and Circulation"],"High",["Blood & lymph","Human heart & cardiac cycle","Circulatory pathways, BP & ECG"],0],
  ["excretory-products","Biology",11,16,"Excretory Products and their Elimination",["Excretory Products and their Elimination"],"High",["Modes of excretion","Human excretory system & urine formation","Counter-current mechanism & disorders"],0],
  ["locomotion-movement","Biology",11,17,"Locomotion and Movement",["Locomotion and Movement"],"Medium",["Muscle contraction","Skeletal system & joints","Disorders of muscular & skeletal systems"],0],
  ["neural-control","Biology",11,18,"Neural Control and Coordination",["Neural Control and Coordination"],"High",["Neuron & nerve impulse","Human brain & reflex arc","Sense organs: eye & ear"],0],
  ["chemical-coordination","Biology",11,19,"Chemical Coordination and Integration",["Chemical Coordination and Integration"],"High",["Endocrine glands & hormones","Hypothalamus & pituitary","Thyroid, parathyroid, adrenal & pancreatic hormones"],0],
  // ---- Biology Class XI legacy (dropped in rationalised book, still in bank) ----
  ["transport-in-plants","Biology",11,null,"Transport in Plants",["Transport in Plants"],"Medium",["Membrane transport & osmosis","Water & mineral uptake","Transpiration & translocation"],1],
  ["mineral-nutrition","Biology",11,null,"Mineral Nutrition",["Mineral Nutrition"],"Lower",["Essential elements & criteria","Role of macro/micro nutrients","Deficiency symptoms"],1],
  ["digestion-absorption","Biology",11,null,"Digestion and Absorption",["Digestion and Absorption"],"High",["Alimentary canal & glands","Digestion of food components","Absorption & assimilation"],1],
  // ---- Biology Class XII (rationalised NCERT) ----
  ["sexual-reproduction-flowering-plants","Biology",12,1,"Sexual Reproduction in Flowering Plants",["Sexual Reproduction in Flowering Plants"],"High",["Flower structure & microsporogenesis","Pollination & agents","Double fertilisation & seed"],0],
  ["human-reproduction","Biology",12,2,"Human Reproduction",["Human Reproduction"],"High",["Male & female reproductive systems","Spermatogenesis & oogenesis","Fertilisation, implantation & pregnancy"],0],
  ["reproductive-health","Biology",12,3,"Reproductive Health",["Reproductive Health"],"Medium",["Reproductive health & rights","Contraception methods","Infertility & ART (IVF, ZIFT)"],0],
  ["principles-inheritance-variation","Biology",12,4,"Principles of Inheritance and Variation",["Principles of Inheritance and Variation"],"High",["Mendel's laws & crosses","Linkage, crossing over & sex determination","Mutation & Mendelian disorders"],0],
  ["molecular-basis-inheritance","Biology",12,5,"Molecular Basis of Inheritance",["Molecular Basis of Inheritance"],"High",["DNA structure & packaging","Replication, transcription & translation","Genetic code & lac operon"],0],
  ["evolution","Biology",12,6,"Evolution",["Evolution"],"Medium",["Origin of life & evidences","Natural selection & speciation","Hardy-Weinberg & human evolution"],0],
  ["human-health-disease","Biology",12,7,"Human Health and Disease",["Human Health and Disease"],"High",["Common diseases: bacterial, viral, protozoan","Immunity: innate & acquired","AIDS, cancer & drugs/alcohol abuse"],0],
  ["microbes-human-welfare","Biology",12,8,"Microbes in Human Welfare",["Microbes in Human Welfare"],"Medium",["Microbes in households & industry","Antibiotics & enzymes","Biogas & biocontrol agents"],0],
  ["biotechnology-principles","Biology",12,9,"Biotechnology: Principles and Processes",["Biotechnology: Principles and Processes"],"High",["Restriction enzymes & vectors","PCR & gel electrophoresis","Recombinant DNA steps"],0],
  ["biotechnology-applications","Biology",12,10,"Biotechnology and Its Applications",["Biotechnology and its Applications"],"Medium",["Bt cotton & pest-resistant plants","Transgenic animals","Gene therapy & molecular diagnostics"],0],
  ["organisms-populations","Biology",12,11,"Organisms and Populations",["Organisms and Populations"],"Medium",["Population attributes & growth","Interspecific interactions","Adaptations"],0],
  ["ecosystem","Biology",12,12,"Ecosystem",["Ecosystem"],"Medium",["Ecosystem structure & functions","Energy flow & ecological pyramids","Nutrient cycling & succession"],0],
  ["biodiversity-conservation","Biology",12,13,"Biodiversity and Conservation",["Biodiversity and Conservation"],"Medium",["Levels & patterns of biodiversity","Losses & invasive species","In-situ & ex-situ conservation"],0],
  // ---- Biology Class XII legacy ----
  ["reproduction-organisms","Biology",12,null,"Reproduction in Organisms",["Reproduction in Organisms"],"Lower",["Asexual reproduction modes","Sexual reproduction events","Fertilisation types"],1],
  ["strategies-food-production","Biology",12,null,"Strategies for Enhancement in Food Production",["Strategies for Enhancement in Food Production"],"Lower",["Animal husbandry: poultry & fisheries","Apiary & dairy management","Plant breeding basics"],1],
  ["environmental-issues","Biology",12,null,"Environmental Issues",["Environmental Issues"],"Lower",["Air & water pollution","Greenhouse effect & global warming","Solid waste & ozone depletion"],1],
  // ---- Chemistry Class XI (rationalised NCERT) ----
  ["chem-basic-concepts","Chemistry",11,1,"Some Basic Concepts of Chemistry",["Some Basic Concepts of Chemistry"],"Medium",["Mole concept & molar mass","Empirical & molecular formulae","Stoichiometry"],0],
  ["chem-structure-atom","Chemistry",11,2,"Structure of Atom",["Structure of Atom"],"High",["Subatomic particles & atomic models","Quantum numbers & orbitals","Electronic configuration"],0],
  ["chem-classification-periodicity","Chemistry",11,3,"Classification of Elements and Periodicity in Properties",["Classification of Elements and Periodicity"],"Medium",["Modern periodic table","Periodic trends: radius, IE, EA, EN","Diagonal relationship"],0],
  ["chem-chemical-bonding","Chemistry",11,4,"Chemical Bonding and Molecular Structure",["Chemical Bonding"],"High",["Ionic & covalent bonding","VSEPR, hybridisation & MO theory","Hydrogen & coordinate bonding"],0],
  ["chem-thermodynamics","Chemistry",11,5,"Thermodynamics",["Chemical Thermodynamics"],"High",["First law, enthalpy & Hess's law","Entropy & Gibbs energy","Spontaneity criteria"],0],
  ["chem-equilibrium","Chemistry",11,6,"Equilibrium",["Chemical and Ionic Equilibrium"],"High",["Chemical equilibrium & Le Chatelier","Ionic equilibrium, pH & buffers","Solubility product"],0],
  ["chem-redox","Chemistry",11,7,"Redox Reactions",["Electrochemistry and Redox Reactions"],"Medium",["Oxidation numbers","Balancing redox reactions","Types of redox processes"],0],
  ["chem-organic-basic-principles","Chemistry",11,8,"Organic Chemistry – Basic Principles and Techniques",["General Organic Chemistry"],"High",["IUPAC nomenclature & isomerism","Electronic effects & intermediates","Purification & qualitative analysis"],0],
  ["chem-hydrocarbons","Chemistry",11,9,"Hydrocarbons",["Hydrocarbons"],"Medium",["Alkanes & cycloalkanes","Alkenes, alkynes & dienes","Aromatic hydrocarbons"],0],
  // ---- Chemistry Class XII (rationalised NCERT) ----
  ["chem-solutions","Chemistry",12,1,"Solutions",["Solutions"],"High",["Concentration units & types of solutions","Colligative properties","Abnormal molar mass & van't Hoff factor"],0],
  ["chem-electrochemical-cells","Chemistry",12,2,"Electrochemical Cells",["Electrochemistry and Redox Reactions"],"High",["Galvanic & electrolytic cells","Nernst equation & conductance","Electrolysis & Faraday's laws"],0],
  ["chem-chemical-kinetics","Chemistry",12,3,"Chemical Kinetics",["Chemical Kinetics"],"High",["Rate laws & order","Integrated rate equations","Arrhenius equation & catalysis"],0],
  ["chem-p-block","Chemistry",12,4,"The p-Block Elements",["p-Block Elements"],"Medium",["Group 15–18 trends & compounds","Oxides & oxoacids","Interhalogen & noble gases"],0],
  ["chem-d-f-block","Chemistry",12,5,"The d- and f-Block Elements",["d- and f-Block Elements"],"Medium",["Transition metal trends & colour","Important compounds (K2Cr2O7, KMnO4)","Lanthanoids & actinoids"],0],
  ["chem-coordination-compounds","Chemistry",12,6,"Coordination Compounds",["Coordination Compounds"],"High",["Werner theory & nomenclature","Isomerism in coordination compounds","Bonding (VBT/CFT) & stability"],0],
  ["chem-haloalkanes-haloarenes","Chemistry",12,7,"Haloalkanes and Haloarenes",["Haloalkanes and Haloarenes"],"Medium",["Nucleophilic substitution (SN1/SN2)","Elimination reactions","Organometallic compounds"],0],
  ["chem-alcohols-phenols-ethers","Chemistry",12,8,"Alcohols, Phenols and Ethers",["Oxygen-Containing Compounds"],"Medium",["Preparation & properties of alcohols","Phenol: acidity & reactions","Ethers: cleavage & Williamson synthesis"],0],
  ["chem-aldehydes-ketones-acids","Chemistry",12,9,"Aldehydes, Ketones and Carboxylic Acids",["Oxygen-Containing Compounds"],"High",["Nucleophilic addition reactions","Oxidation/reduction & aldol/Claisen","Carboxylic acids & derivatives"],0],
  ["chem-amines","Chemistry",12,10,"Amines",["Nitrogen-Containing Compounds"],"Medium",["Classification, structure & basicity","Preparation & reactions","Diazonium salts & coupling"],0],
  ["chem-biomolecules","Chemistry",12,11,"Biomolecules",["Biomolecules"],"Medium",["Carbohydrates & disaccharides","Proteins, enzymes & vitamins","Nucleic acids"],0],
  ["chem-practical-chemistry","Chemistry",12,12,"Principles Related to Practical Chemistry",["Principles Related to Practical Chemistry","Purification and Characterisation"],"Medium",["Salt analysis basics","Detection of functional groups","Thermochemistry & kinetics experiments"],0],
  // ---- Physics Class XI (rationalised NCERT) ----
  ["phy-units-measurement","Physics",11,1,"Units and Measurement",["Units and Measurements"],"Lower",["SI units & dimensions","Errors & significant figures","Vectors basics for physics"],0],
  ["phy-motion-straight-line","Physics",11,2,"Motion in a Straight Line",["Motion in a Straight Line"],"Medium",["Position, velocity & acceleration","Kinematic equations","Graphs of motion"],0],
  ["phy-motion-plane","Physics",11,3,"Motion in a Plane",["Motion in a Plane"],"Medium",["Scalars, vectors & dot/cross products","Projectile motion","Relative velocity"],0],
  ["phy-laws-motion","Physics",11,4,"Laws of Motion",["Laws of Motion"],"High",["Newton's laws & momentum","Friction & circular motion","Statics of extended bodies"],0],
  ["phy-work-energy-power","Physics",11,5,"Work, Energy and Power",["Work, Energy and Power"],"High",["Work-energy theorem","Conservation of energy","Power & collisions"],0],
  ["phy-rotational-motion","Physics",11,6,"System of Particles and Rotational Motion",["Rotational Motion"],"High",["Centre of mass","Torque & angular momentum","Moment of inertia"],0],
  ["phy-gravitation","Physics",11,7,"Gravitation",["Gravitation"],"Medium",["Kepler's laws","Acceleration due to gravity","Escape velocity & satellites"],0],
  ["phy-mechanical-properties-solids","Physics",11,8,"Mechanical Properties of Solids",["Mechanical Properties of Solids"],"Lower",["Stress, strain & Hooke's law","Elastic moduli","Behaviour of materials"],0],
  ["phy-mechanical-properties-fluids","Physics",11,9,"Mechanical Properties of Fluids",["Mechanical Properties of Fluids"],"Medium",["Pressure, Pascal's law","Bernoulli's theorem & viscosity","Surface tension"],0],
  ["phy-thermal-properties-matter","Physics",11,10,"Thermal Properties of Matter",["Thermal Properties of Matter"],"Medium",["Temperature & expansion","Heat capacity & calorimetry","Conduction, convection, radiation"],0],
  ["phy-thermodynamics","Physics",11,11,"Thermodynamics",["Thermodynamics"],"High",["Zeroth & first laws","Thermodynamic processes","Second law & Carnot cycle"],0],
  ["phy-kinetic-theory","Physics",11,12,"Kinetic Theory",["Kinetic Theory of Gases"],"Lower",["Kinetic theory postulates","Law of equipartition","Mean free path"],0],
  ["phy-oscillations","Physics",11,13,"Oscillations",["Oscillations"],"Medium",["SHM basics & equations","SHM systems: spring & pendulum","Energy in SHM"],0],
  ["phy-waves","Physics",11,14,"Waves",["Waves"],"Medium",["Propagation of waves","Superposition & standing waves","Doppler effect"],0],
  // ---- Physics Class XII (rationalised NCERT) ----
  ["phy-electric-charges-fields","Physics",12,1,"Electric Charges and Fields",["Electric Charges and Fields"],"High",["Coulomb's law & superposition","Electric field & dipole","Gauss's law"],0],
  ["phy-electrostatic-potential-capacitance","Physics",12,2,"Electrostatic Potential and Capacitance",["Electrostatic Potential and Capacitance"],"Medium",["Electric potential & potential energy","Conductors & dielectrics","Capacitors & combinations"],0],
  ["phy-current-electricity","Physics",12,3,"Current Electricity",["Current Electricity"],"High",["Drift velocity & Ohm's law","Kirchhoff's laws","Wheatstone bridge & potentiometer"],0],
  ["phy-moving-charges-magnetism","Physics",12,4,"Moving Charges and Magnetism",["Moving Charges and Magnetism"],"High",["Magnetic force on charge/current","Biot-Savart & Ampere's law","Cyclotron & galvanometer"],0],
  ["phy-magnetism-matter","Physics",12,5,"Magnetism and Matter",["Magnetism and Matter"],"Lower",["Magnetic dipole & torque","Para, dia & ferromagnetism","Electromagnets"],0],
  ["phy-electromagnetic-induction","Physics",12,6,"Electromagnetic Induction",["Electromagnetic Induction"],"High",["Faraday's law & Lenz's law","Motional EMF","Inductance"],0],
  ["phy-alternating-current","Physics",12,7,"Alternating Current",["Alternating Current"],"Medium",["AC through R, L, C & resonance","RMS values & phasors","AC generator & transformer"],0],
  ["phy-electromagnetic-waves","Physics",12,8,"Electromagnetic Waves",["Electromagnetic Waves"],"Lower",["EM spectrum","Displacement current","Properties & uses"],0],
  ["phy-ray-optics","Physics",12,9,"Ray Optics and Optical Instruments",["Ray Optics and Optical Instruments"],"High",["Reflection & refraction","Lenses, mirrors & TIR","Optical instruments"],0],
  ["phy-wave-optics","Physics",12,10,"Wave Optics",["Wave Optics"],"Medium",["Huygens principle","Interference: YDSE","Diffraction & polarisation"],0],
  ["phy-dual-nature","Physics",12,11,"Dual Nature of Radiation and Matter",["Dual Nature of Radiation and Matter"],"High",["Photoelectric effect","De Broglie waves","Davisson-Germer experiment"],0],
  ["phy-atoms","Physics",12,12,"Atoms",["Atoms"],"Medium",["Alpha scattering & Rutherford model","Bohr model & spectra","Hydrogen spectrum series"],0],
  ["phy-nuclei","Physics",12,13,"Nuclei",["Nuclei"],"Medium",["Binding energy & nuclear forces","Radioactivity & decay law","Fission & fusion"],0],
  ["phy-semiconductor-electronics","Physics",12,14,"Semiconductor Electronics: Materials, Devices and Simple Circuits",["Semiconductor Electronics"],"Medium",["Energy bands & intrinsic/extrinsic types","P-N junction, diode & LED","Logic gates & zener diode"],0],
  // ---- Physics legacy/support (in bank, not a standalone rationalised chapter) ----
  ["phy-basic-maths-vectors","Physics",11,null,"Basic Mathematics and Vectors (Maths Toolkit)",["Basic Mathematics and Vectors"],"Lower",["Trigonometry & calculus refreshers","Vectors, dot & cross products","Graphs & approximation"],1],
];

const BOOKS = [
  { subject: "Biology", classLevel: 11, label: "Biology · Class XI", code: "kebo1" },
  { subject: "Biology", classLevel: 12, label: "Biology · Class XII", code: "kebo2" },
  { subject: "Chemistry", classLevel: 11, label: "Chemistry · Class XI", code: "kech1" },
  { subject: "Chemistry", classLevel: 12, label: "Chemistry · Class XII", code: "kech2" },
  { subject: "Physics", classLevel: 11, label: "Physics · Class XI", code: "keph1" },
  { subject: "Physics", classLevel: 12, label: "Physics · Class XII", code: "keph2" },
];
const NCERT_OFFICIAL = "https://ncert.nic.in/textbook.php";

const bank = JSON.parse(await readFile(path.join(root, "data/practice-bank-index.json"), "utf8"));
const counts = bank.chapterCounts || {};
const readerIndex = JSON.parse(await readFile(path.join(root, "ncert/ncert-index.json"), "utf8"));
const readerIds = new Set((readerIndex.chapters || []).map((c) => c.id));

// Real sections for reader-backed chapters come from their extract files.
const readerSections = {};
for (const item of readerIndex.chapters || []) {
  const book = JSON.parse(await readFile(path.join(root, "ncert", item.file), "utf8"));
  readerSections[item.id] = {
    sections: book.sections || [],
    legend: book.legend || null,
    pageRange: (book.pages || []).length ? [book.pages[0].pg, book.pages[book.pages.length - 1].pg] : null,
    bookLabel: book.book || null,
  };
}

// Practice chapters shared by >1 catalogue chapter (shared-mapping note).
const sharedUse = {};
for (const c of CHAPTERS) for (const pc of c[5]) sharedUse[`${c[1]}|${pc}`] = (sharedUse[`${c[1]}|${pc}`] || 0) + 1;

const codeByBook = Object.fromEntries(BOOKS.map((b) => [`${b.subject}|${b.classLevel}`, b.code]));

// Direct official chapter-PDF deep link, e.g. kebo104.pdf =
// https://ncert.nic.in/ncerts/l/kebo104.pdf (linking only — NCERT texts are
// never copied into this repo; see NCERT-EXTRACTION.md). Legacy chapters
// removed from the rationalised books have no file: they fall back to the
// textbook index page.
function officialChapter(subject, classLevel, chapterNo, legacy) {
  if (legacy || chapterNo == null) return { pdfFile: null, officialChapterUrl: null };
  const code = codeByBook[`${subject}|${classLevel}`];
  const pdfFile = `${code}${String(chapterNo).padStart(2, "0")}.pdf`;
  return { pdfFile, officialChapterUrl: `https://ncert.nic.in/ncerts/l/${pdfFile}` };
}


const VISUALS = {
  "cell-unit-of-life": { image: "images/ncert-visuals/cell-3d.jpg", alt: "3D cross-section of a plant cell with organelles", caption: "Inside a plant cell: vacuole, chloroplasts, mitochondria and nucleus.", model: "models/cell.obj", modelTitle: "Plant cell \u2014 3D model" },
  "photosynthesis": { image: "images/ncert-visuals/photosynthesis-3d.jpg", alt: "3D illustration of photosynthesis in a leaf", caption: "A leaf in sunlight: carbon dioxide in, oxygen out, chloroplasts at work." },
  "body-fluids-circulation": { image: "images/ncert-visuals/heart-3d.jpg", alt: "3D human heart with four chambers", caption: "The human heart: four chambers, one-way valves, red = oxygen-rich blood." },
  "molecular-basis-inheritance": { image: "images/ncert-visuals/dna-3d.jpg", alt: "3D DNA double helix unwinding at a replication fork", caption: "DNA replication: the double helix unwinds and each strand templates a new one.", model: "models/dna-helix.obj", modelTitle: "DNA double helix \u2014 3D model" },
  "chem-chemical-bonding": { image: "images/ncert-visuals/molecule-bonding-3d.jpg", alt: "3D ball-and-stick molecules showing chemical bonding", caption: "Ball-and-stick models: covalent bonds share electrons; ionic bonds transfer them.", model: "models/water-molecule.obj", modelTitle: "Water molecule \u2014 3D model" },
  "phy-ray-optics": { image: "images/ncert-visuals/ray-optics-3d.jpg", alt: "3D convex lens converging parallel light rays", caption: "A convex lens bends parallel rays together at the focal point." },
  "ecosystem": { image: "images/ncert-visuals/ecosystem-3d.jpg", alt: "3D diorama of a forest ecosystem", caption: "An ecosystem diorama: producers, consumers, decomposers and soil layers working as one system." },
  "cell-cycle-cell-division": { image: "images/ncert-visuals/cell-division-3d.jpg", alt: "3D cell pinching into two daughter cells", caption: "Cell division: one cell pinches in two and becomes two identical daughter cells." },
  "neural-control": { image: "images/ncert-visuals/neural-3d.jpg", alt: "3D brain with glowing neural pathways and a neuron", caption: "Neural control: billions of neurons firing signals through networks like this one." },
  "breathing-exchange-gases": { image: "images/ncert-visuals/breathing-3d.jpg", alt: "3D lungs with trachea and branching bronchi", caption: "Breathing: air travels down the trachea and branches through the bronchi into the lungs." },
  "chem-electrochemical-cells": { image: "images/ncert-visuals/electrochemical-3d.jpg", alt: "3D galvanic cell with electrodes, salt bridge and glowing bulb", caption: "A galvanic cell turns a spontaneous redox reaction into electric current." },
  "phy-oscillations": { image: "images/ncert-visuals/oscillations-3d.jpg", alt: "3D pendulum and spring showing oscillation", caption: "Oscillations: pendulum and spring-mass systems repeat motion back and forth through equilibrium." },
  "principles-inheritance-variation": { image: "images/ncert-visuals/inheritance-3d.jpg", alt: "3D paired chromosomes with a highlighted DNA helix", caption: "Inheritance: chromosome pairs carry the genes that pass traits from parents to offspring." },
  "human-health-disease": { image: "images/ncert-visuals/immunity-3d.jpg", alt: "3D antibodies and white blood cells attacking a virus", caption: "Immunity: antibodies tag and neutralise pathogens before they can make you ill." },
  "chem-classification-periodicity": { image: "images/ncert-visuals/periodicity-3d.jpg", alt: "3D stepped rows of colourful blocks showing periodic trends", caption: "Periodicity: properties repeat in a recognisable pattern across the table." },
  "phy-semiconductor-electronics": { image: "images/ncert-visuals/semiconductor-3d.jpg", alt: "3D microchip with glowing circuits and a transistor", caption: "Semiconductors: engineered silicon devices switch and amplify electronic signals." },
};

const flagshipIds = new Set(Object.keys(VISUALS));
let MODEL_MANIFEST = {};
try { MODEL_MANIFEST = JSON.parse(await readFile(path.join(root, "models/manifest.json"), "utf8")); } catch {}

const warnings = [];
const chapters = CHAPTERS.map((c) => {
  const [id, subject, classLevel, chapterNo, title, practice, weightage, topics, legacy] = c;
  const practiceChapters = practice.map((pc) => {
    const key = `${subject}|${pc}`;
    const n = counts[key];
    if (n === undefined) warnings.push(`No bank count for ${key} (catalogue: ${id})`);
    return {
      subject,
      chapter: pc,
      questions: n ?? 0,
      shared: (sharedUse[key] || 0) > 1,
    };
  });
  const reader = readerIds.has(id) ? readerSections[id] : null;
  const manifestModel = MODEL_MANIFEST[id] || null;
  const visual = flagshipIds.has(id)
    ? { ...VISUALS[id], flagship: true, ...(VISUALS[id].model || !manifestModel ? {} : { model: manifestModel.model, modelTitle: manifestModel.modelTitle }) }
    : manifestModel
      ? { image: `images/chapter-maps/${id}.svg`, alt: `Chapter map for ${title}`, caption: "Chapter map — every topic in this chapter at a glance.", flagship: false, model: manifestModel.model, modelTitle: manifestModel.modelTitle }
      : null;
  return {
    id,
    subject,
    classLevel,
    chapterNo,
    title,
    practiceChapters,
    practiceQuestions: practiceChapters.reduce((s, p) => s + p.questions, 0),
    weightage,
    topics,
    legacy: !!legacy,
    reader: reader
      ? { available: true, sections: reader.sections, legend: reader.legend, pageRange: reader.pageRange, bookLabel: reader.bookLabel }
      : { available: false },
    officialUrl: NCERT_OFFICIAL,
    ...officialChapter(subject, classLevel, chapterNo, legacy),
    visual,
  };
});

const catalogue = {
  schema: 1,
  generatedFrom: "data/practice-bank-index.json + ncert/ncert-index.json (scripts/generate-ncert-catalogue.mjs)",
  books: BOOKS.map((b) => ({ ...b, officialUrl: NCERT_OFFICIAL })),
  chapters,
};

await writeFile(
  path.join(root, "ncert/ncert-catalogue.json"),
  JSON.stringify(catalogue, null, 1) + "\n"
);

const readerCount = chapters.filter((c) => c.reader.available).length;
console.log(`Wrote ncert/ncert-catalogue.json — ${chapters.length} chapters, ${readerCount} with reader extracts.`);
for (const w of warnings) console.log("WARN:", w);
if (warnings.length) console.log(`${warnings.length} warning(s) above — fix mappings before publishing.`);
