/* Public NEET Pulse catalog snapshot used for instant/offline navigation.
 * Live catalogs are refreshed through /api/neetpulse when the network is available. */
(function () {
  'use strict';

  const batches = [
    { id: 'leader-2026', name: 'Leader 2026', testCount: 27 },
    { id: 'mazf-2026-hindi', name: 'MAZF - 2026 (Hindi)', testCount: 64 },
    { id: 'mazl-2026', name: 'MAZL - 2026', testCount: 38 },
    { id: 'mazn-2026', name: 'MAZN - 2026', testCount: 36 },
    { id: 'mea-2026', name: 'MEA - 2026', testCount: 11 },
    { id: 'meb-2026', name: 'MEB - 2026', testCount: 41 },
    { id: 'meu-2026', name: 'MEU - 2026', testCount: 29 },
    { id: 'mnb-2026', name: 'MNB - 2026', testCount: 22 },
    { id: 'neet-11-online-course-target-2027', name: 'NEET 11 Online Course Target 2027', testCount: 10 },
    { id: 'neet-powerplus-2026', name: 'NEET PowerPlus - 2026', testCount: 30 },
    { id: 're-neet-major', name: 'RE - NEET Major', testCount: 10 }
  ];

  const subjects = [
    { id: 'subject-18340737267a31d6', name: 'Botany', chapterCount: 18 },
    { id: 'subject-ab2cc833ed40c8b3', name: 'Chemistry', chapterCount: 25 },
    { id: 'subject-349096910d3c474b', name: 'Physics', chapterCount: 26 },
    { id: 'subject-be09eb9b2b823fee', name: 'Zoology', chapterCount: 13 }
  ];

  // [id, title, order, durationMinutes, materialCount]
  const chapterRows = {
    'subject-18340737267a31d6': [
      ['chapter-0ff9f7d7b34c7bc3', 'Sexual Reproduction In Flowering Plants', 1, 41, 13],
      ['chapter-6b34b98d30eaddc9', 'Organisms And Populations', 2, 26, 6],
      ['chapter-49b1f41556f8598b', 'Principles Of Inheritance And Variation', 3, 67, 17],
      ['chapter-2c0d6c76657e3bf1', 'Biodiversity And Conservation', 4, 15, 7],
      ['chapter-4299b473c706075d', 'Biotechnology: Principles And Processes', 5, 27, 10],
      ['chapter-d760610bfc726023', 'Ecosystem', 6, 13, 6],
      ['chapter-306c3d50487d6c54', 'Molecular Basis Of Inheritance', 7, 63, 13],
      ['chapter-bddcaebadc19c06d', 'Anatomy Of Flowering Plants', 8, 10, 6],
      ['chapter-a221e86d48705922', 'Biological Classification', 9, 28, 8],
      ['chapter-b65a7924b692ef8c', 'Biomolecules', 10, 67, 13],
      ['chapter-8664f51ed90ce1cf', 'Cell Cycle And Cell Division', 11, 18, 6],
      ['chapter-d62d97ab6c8e2136', 'Cell: The Unit Of Life', 12, 25, 7],
      ['chapter-4a4b6afb70e2f4ef', 'Morphology Of Flowering Plants', 13, 64, 12],
      ['chapter-6a23ba4c3c7f1785', 'Photosynthesis In Higher Plants', 14, 22, 10],
      ['chapter-50c5f29f99f97bd5', 'Plant Growth And Development', 15, 14, 7],
      ['chapter-78f9bef23fc079f8', 'Plant Kingdom', 16, 26, 6],
      ['chapter-f98fb574924dc141', 'Respiration In Plants', 17, 17, 7],
      ['chapter-7512c5b7f8873f13', 'The Living World', 18, 6, 3]
    ],
    'subject-ab2cc833ed40c8b3': [
      ['chapter-62b02de3001d79f1', 'Electrochemistry', 1, 49, 15],
      ['chapter-18f1666336d25bf8', 'Solutions', 2, 21, 10],
      ['chapter-3370f2ecf91c7bd3', 'Alcohols, Phenols And Ethers', 3, 19, 11],
      ['chapter-e28ad80b39c12d9d', 'Aldehydes, Ketones And Carboxylic Acids', 4, 23, 11],
      ['chapter-3db276c5d9b40e2a', 'Amines', 5, 13, 6],
      ['chapter-97a6f204625d4228', 'Biomolecules', 6, 23, 11],
      ['chapter-4ff6f58567cc8cd7', 'Chemical Kinetics', 7, 33, 13],
      ['chapter-1af03bd96126ff16', 'Coordination Compounds', 8, 24, 12],
      ['chapter-7da3f16e87c18b66', 'D And F Block Elements', 9, 41, 16],
      ['chapter-234d312af2826654', 'Haloalkanes And Haloarenes', 10, 20, 9],
      ['chapter-8219dc43c4755dba', 'Optical Isomerism', 11, 21, 13],
      ['chapter-4348e8d7f0949bd8', 'p-Block Elements - Group 13 To 18', 12, 21, 9],
      ['chapter-5fe758b306fef013', 'Atomic Structure', 13, 44, 13],
      ['chapter-616a46d6af117ed6', 'Chemical Bonding And Molecular Structure – Chemical Bonding', 14, 39, 12],
      ['chapter-f6c0c1eb632ad349', 'Chemical Equilibrium', 15, 34, 10],
      ['chapter-4b1a99e849ed1494', 'Classification And Nomenclature', 16, 20, 13],
      ['chapter-cba6183fc5afee43', 'Classification Of Elements And Periodicity In Properties - Periodic Table', 17, 17, 11],
      ['chapter-bd5cbce6c9e56f32', 'General Organic Chemistry', 18, 22, 12],
      ['chapter-f25a5e59735516d7', 'Hydrocarbons', 19, 37, 16],
      ['chapter-2e8f7d77fbd3fb3f', 'Ionic Equilibrium', 20, 39, 12],
      ['chapter-a6286b08ede42204', 'Isomerism', 21, 21, 5],
      ['chapter-c160e29e22851a8c', 'Purification, Quantitative And Qualitative Analysis', 22, 19, 9],
      ['chapter-b995fa76e05e8b93', 'Redox Reactions', 23, 12, 8],
      ['chapter-e94eee86a161e7e6', 'Some Basic Concepts Of Chemistry - Mole Concept', 24, 19, 10],
      ['chapter-f864d8ec756c3a10', 'Thermodynamics', 25, 28, 11]
    ],
    'subject-349096910d3c474b': [
      ['chapter-a5c6cb361f1c76f8', 'Electrostatics', 1, 97, 18],
      ['chapter-cb47a43d7748ce0d', 'Current Electricity', 2, 92, 13],
      ['chapter-e3e6865aed8d6a4e', 'Alternating Current', 3, 36, 7],
      ['chapter-49baf4c326357fa5', 'Capacitor', 4, 53, 11],
      ['chapter-24767d61b8ff1e0b', 'Electromagnetic Induction', 5, 73, 14],
      ['chapter-e0f631dfd7f7ba46', 'Electromagnetic Waves', 6, 28, 7],
      ['chapter-b43e70709b99159f', 'Experimental Skills Xii', 7, 68, 12],
      ['chapter-c2c56acc7a68174d', 'Magnetic Effect Of Current And Magnetism', 8, 139, 18],
      ['chapter-797507c86894d419', 'Modern Physics', 9, 76, 12],
      ['chapter-5d85c249a770dfe5', 'Ray Optics And Optical Instruments', 10, 134, 23],
      ['chapter-7cb2b56cf54211c8', 'Semiconductor Electronics', 11, 83, 8],
      ['chapter-eb72dc223cbe0dee', 'Wave Optics', 12, 56, 11],
      ['chapter-f9ed40bd4939b859', 'Basic Mathematics Used In Physics', 13, 57, 17],
      ['chapter-a68a85b4d6442972', 'Circular Motion', 14, 46, 11],
      ['chapter-babedcc1f5a3ac0b', 'Collisions And Centre Of Mass', 15, 34, 9],
      ['chapter-df46ef11e61772f4', 'Gravitation', 16, 63, 12],
      ['chapter-5721b57fd839e569', 'Kinematics', 17, 85, 15],
      ['chapter-56eed7d6a7a9e024', 'Laws Of Motion And Friction', 18, 39, 9],
      ['chapter-6bd3816a7e2bc796', 'Oscillations', 19, 64, 14],
      ['chapter-f0008b5a615eff4d', 'Properties Of Matter And Fluid Mechanics', 20, 81, 13],
      ['chapter-e842b5a2c2a89498', 'Rotational Motion', 21, 57, 13],
      ['chapter-4b3bb5c3f81d082e', 'Thermal Physics', 22, 82, 16],
      ['chapter-7e8e4122b1583bbb', 'Units Dimensions And Measurement', 23, 26, 9],
      ['chapter-3ded3132cdbb759d', 'Vectors', 24, 57, 17],
      ['chapter-43cafff76061d58f', 'Wave Motion', 25, 56, 15],
      ['chapter-4713906ee92a87b6', 'Work, Energy And Power', 26, 36, 12]
    ],
    'subject-be09eb9b2b823fee': [
      ['chapter-b3f944548296d69a', 'Reproductive Health', 1, 22, 8],
      ['chapter-1d8917912b9a92c7', 'Human Reproduction', 2, 42, 9],
      ['chapter-9d5365c1f71960fd', 'Biotechnology: Principles And Processes', 3, 27, 10],
      ['chapter-68fa31285aabdc31', 'Human Health And Disease', 4, 52, 11],
      ['chapter-96e2758738b5b635', 'Animal Kingdom', 5, 89, 17],
      ['chapter-3ac5944d9ea1d8ed', 'Biomolecules', 6, 67, 13],
      ['chapter-1296a009a0249271', 'Body Fluids And Circulation', 7, 39, 11],
      ['chapter-5517d2374a79c75a', 'Breathing And Exchange Of Gases', 8, 14, 9],
      ['chapter-9fa820d28fc0f9e1', 'Chemical Coordination And Integration', 9, 28, 13],
      ['chapter-c2a04364392d5991', 'Excretory Products And Their Elimination', 10, 15, 9],
      ['chapter-011ce77dcc30de5a', 'Locomotion And Movement', 11, 12, 9],
      ['chapter-a8feca0a61a172fb', 'Neural Control And Coordination', 12, 36, 11],
      ['chapter-22a5cec41936c7bf', 'Structural Organisation In Animals', 13, 38, 14]
    ]
  };

  const chapters = {};
  Object.keys(chapterRows).forEach((subjectId) => {
    chapters[subjectId] = chapterRows[subjectId].map((row) => ({
      id: row[0], title: row[1], order: row[2], durationMinutes: row[3], materialCount: row[4], subjectId
    }));
  });

  // The first batch is also available offline. Other batches use the live API;
  // no display-name or invented test IDs are substituted for missing data.
  const leaderSlugs = [
    ['aiot-test-1', 'AIOT TEST - 1', '0'], ['aiot-test-2', 'AIOT TEST - 2', '0'],
    ['major-test-1', 'MAJOR TEST - 1', '0'], ['major-test-2', 'MAJOR TEST - 2', '0'],
    ['major-test-3', 'MAJOR TEST - 3', '1'], ['major-test-4', 'MAJOR TEST - 4', '1'],
    ['major-test-5', 'MAJOR TEST - 5', '0'], ['major-test-6', 'MAJOR TEST - 6', '1'],
    ['major-test-7', 'MAJOR TEST - 7', '1'], ['major-test-8', 'MAJOR TEST - 8', '1'],
    ['major-test-1-1', 'MAJOR TEST 1 - 1', '0'], ['major-test-1-2', 'MAJOR TEST 1 - 2', '0'],
    ['major-test-2', 'MAJOR TEST 2', '1'], ['review-test-1', 'REVIEW TEST 1', '0'],
    ['review-test-2', 'REVIEW TEST 2', '1'], ['review-test-3', 'REVIEW TEST 3', '1'],
    ['review-test-4', 'REVIEW TEST 4', '0'], ['unit-test-1', 'UNIT TEST 1', '0'],
    ['unit-test-2', 'UNIT TEST 2', '0'], ['unit-test-3', 'UNIT TEST 3', '0'],
    ['unit-test-4', 'UNIT TEST 4', '1'], ['unit-test-5', 'UNIT TEST 5', '1'],
    ['unit-test-6', 'UNIT TEST 6', '0'], ['unit-test-7', 'UNIT TEST 7', '1'],
    ['unit-test-8', 'UNIT TEST 8', '0'], ['unit-test-9', 'UNIT TEST 9', '0'],
    ['unit-test-10', 'UNIT TEST 10', '1']
  ];
  const fallbackTests = { 'leader-2026': leaderSlugs.map((row, index) => ({
    id: `leader-2026--${row[0]}`, batchId: 'leader-2026', batchName: 'Leader 2026', slug: row[0],
    name: row[1], attempt: row[2], pageCount: 10, questionCount: 180,
    subjects: { PHYSICS: 45, CHEMISTRY: 45, BIOLOGY: 90 }, syllabusAvailable: true, snapshotIndex: index
  })) };

  window.EduPulseCatalog = { batches, subjects, chapters, fallbackTests };
})();
