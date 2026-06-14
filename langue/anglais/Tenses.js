// ============================================================
// ENGLISH MASTERY PROGRAM — Module 1: Tenses
// Architecture unifiee : toutes les cellules passent par tc()
// via des objets simples {t, bg, bold, color, center, italic}
// ============================================================

const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  AlignmentType, BorderStyle, WidthType, ShadingType, VerticalAlign, PageBreak,
} = require('docx');
const fs = require('fs');

// ─── PALETTE ────────────────────────────────────────────────
const C = {
  darkBlue:    "1A3A6B",
  midBlue:     "2563EB",
  lightBlue:   "D6E4F7",
  steel:       "E8EEF7",
  teal:        "0F766E",
  tealLight:   "D0F0EB",
  green:       "166534",
  greenLight:  "D9F0DE",
  amber:       "92400E",
  amberLight:  "FEF3C7",
  purple:      "5B21B6",
  purpleLight: "EDE9FE",
  red:         "991B1B",
  redLight:    "FEE2E2",
  gray:        "1F2937",
  grayMid:     "9CA3AF",
  grayLight:   "F1F5F9",
  white:       "FFFFFF",
  border:      "C5CDD9",
};

// A4 usable width (11906 - 2*1080 margins) in DXA
const TW = 9026;

// ─── BORDER HELPERS ─────────────────────────────────────────
const bdr  = (color = C.border, size = 4) =>
  ({ style: BorderStyle.SINGLE, size, color });
const noBdr = () =>
  ({ style: BorderStyle.NIL,    size: 0, color: C.white });

const allBorders = (color = C.border) => ({
  top: bdr(color), bottom: bdr(color),
  left: bdr(color), right: bdr(color),
});

// ─── CELL SPEC OBJECT ───────────────────────────────────────
// Every cell is described by a plain object:
// { t, bg, bold, color, center, italic, size }
// OR a plain string (white bg, default style)
// tbl() handles both cases via mkCell()

const mkCell = (spec, width) => {
  const isStr = typeof spec === 'string';
  const t      = isStr ? spec : (spec.t ?? '');
  const bg     = isStr ? C.white : (spec.bg    ?? C.white);
  const bold   = isStr ? false   : (spec.bold  ?? false);
  const color  = isStr ? C.gray  : (spec.color ?? C.gray);
  const center = isStr ? false   : (spec.center?? false);
  const italic = isStr ? false   : (spec.italic?? false);
  const size   = isStr ? 19      : (spec.size  ?? 19);
  const colSpan= isStr ? null    : (spec.colSpan?? null);

  const props = {
    shading: { fill: bg, type: ShadingType.CLEAR },
    margins: { top: 100, bottom: 100, left: 160, right: 160 },
    verticalAlign: VerticalAlign.CENTER,
    borders: allBorders(),
    children: [new Paragraph({
      alignment: center ? AlignmentType.CENTER : AlignmentType.LEFT,
      children: [new TextRun({ text: String(t), bold, italics: italic,
                               color, font: "Calibri", size })]
    })]
  };
  if (width)   props.width    = { size: width, type: WidthType.DXA };
  if (colSpan) props.columnSpan = colSpan;
  return new TableCell(props);
};

// ─── TABLE BUILDER ──────────────────────────────────────────
// rows   : array of arrays of (string | spec-object)
// widths : array of DXA widths matching column count
const tbl = (rows, widths) => new Table({
  width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA },
  columnWidths: widths,
  borders: allBorders(),
  rows: rows.map(rowCells =>
    new TableRow({
      children: rowCells.map((c, i) => mkCell(c, widths[i]))
    })
  )
});

// ─── SHORTHAND SPEC FACTORIES ───────────────────────────────
// Header cells
const H = (t, bg = C.darkBlue) =>
  ({ t, bg, bold: true, color: C.white, center: true });

// Pro example cell (teal bg)
const PRO = (t) => ({ t, bg: C.tealLight, color: C.gray });

// Daily life cell (green bg)
const DAY = (t) => ({ t, bg: C.greenLight, color: C.gray });

// Colored label cells
const LABEL = (t, color, bg) => ({ t, bg, bold: true, color, center: true });

// Purple (C1/C2) cell
const ADV = (t) => ({ t, bg: C.purpleLight, color: C.gray });

// Red/wrong cell
const WRONG = (t) => ({ t, bg: C.redLight, color: C.red });

// Green/correct cell
const OK = (t) => ({ t, bg: C.greenLight, color: C.green });

// Gray/neutral cell
const GRAY = (t) => ({ t, bg: C.grayLight, color: C.gray });

// ─── TYPOGRAPHY ─────────────────────────────────────────────
const H1 = (text) => new Paragraph({
  spacing: { before: 500, after: 140 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: C.midBlue, space: 8 } },
  children: [new TextRun({ text, bold: true, color: C.darkBlue, font: "Calibri",
                            size: 40, allCaps: true })]
});

const H2 = (text) => new Paragraph({
  spacing: { before: 360, after: 100 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 3, color: C.border, space: 5 } },
  children: [new TextRun({ text, bold: true, color: C.darkBlue, font: "Calibri", size: 27 })]
});

const H3 = (text, color = C.darkBlue) => new Paragraph({
  spacing: { before: 280, after: 70 },
  children: [new TextRun({ text, bold: true, color, font: "Calibri", size: 22 })]
});

// Body paragraph — plain string
const P = (text, italic = false) => new Paragraph({
  spacing: { before: 40, after: 80 },
  children: [new TextRun({ text, font: "Calibri", size: 19, color: C.gray, italics: italic })]
});

// Spacer
const SP = (h = 80) => new Paragraph({
  spacing: { before: h, after: 0 },
  children: [new TextRun({ text: "" })]
});

// Page break
const PB = () => new Paragraph({ children: [new PageBreak()] });

// ─── CALLOUT BOX ─────────────────────────────────────────────
// Rendered as a 1-cell table with thick left border (no emoji)
const CALLOUT_STYLES = {
  note:  { bg: C.lightBlue,   accent: C.midBlue,  label: "NOTE",                 lc: C.darkBlue },
  fr:    { bg: C.amberLight,  accent: C.amber,    label: "PIEGE FRANCOPHONE",    lc: C.amber    },
  pro:   { bg: C.tealLight,   accent: C.teal,     label: "CONTEXTE PRO",         lc: C.teal     },
  c2:    { bg: C.purpleLight, accent: C.purple,   label: "NIVEAU C1 / C2",       lc: C.purple   },
  wrong: { bg: C.redLight,    accent: C.red,      label: "ERREUR FREQUENTE",     lc: C.red      },
};

const callout = (text, type = 'note') => {
  const s = CALLOUT_STYLES[type] || CALLOUT_STYLES.note;
  return new Table({
    width: { size: TW, type: WidthType.DXA },
    columnWidths: [TW],
    rows: [new TableRow({
      children: [new TableCell({
        shading: { fill: s.bg, type: ShadingType.CLEAR },
        margins: { top: 110, bottom: 110, left: 220, right: 200 },
        borders: {
          left:   { style: BorderStyle.THICK, size: 20, color: s.accent },
          top:    noBdr(), bottom: noBdr(), right: noBdr(),
        },
        children: [new Paragraph({
          spacing: { before: 0, after: 0 },
          children: [
            new TextRun({ text: s.label + "   ", bold: true, color: s.lc,
                          font: "Calibri", size: 18 }),
            new TextRun({ text, font: "Calibri", size: 18, color: C.gray }),
          ]
        })]
      })]
    })]
  });
};

// ─── PRO/DAY HEADER HELPERS (spec objects) ──────────────────
const hPro = () => H("EXEMPLE PRO — GRC Cyber",   C.teal);
const hDay = () => H("EXEMPLE QUOTIDIEN",          C.green);

// ============================================================
// COVER
// ============================================================
const cover = [
  SP(1800),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 0, after: 200 },
    children: [new TextRun({ text: "ENGLISH MASTERY PROGRAM",
      bold: true, font: "Calibri", size: 60, color: C.darkBlue, allCaps: true })]
  }),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 0, after: 80 },
    children: [new TextRun({ text: "De B2 a C2  |  Anglais professionnel & quotidien",
      font: "Calibri", size: 26, color: C.midBlue })]
  }),
  SP(60),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: C.midBlue, space: 12 } },
    spacing: { before: 0, after: 0 },
    children: [new TextRun({ text: "" })]
  }),
  SP(80),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 200, after: 80 },
    children: [new TextRun({ text: "MODULE 1 — GRAMMAIRE DES TEMPS (TENSES)",
      bold: true, font: "Calibri", size: 34, color: C.darkBlue })]
  }),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 0, after: 400 },
    children: [new TextRun({ text: "Present  ·  Past  ·  Future  ·  Perfect  ·  Continuous",
      font: "Calibri", size: 22, color: C.grayMid, italics: true })]
  }),
  SP(300),
  tbl([
    [
      { t: "PRO — Consultant GRC Cyber",     bg: C.tealLight,  bold: true, color: C.teal,  center: true },
      { t: "QUOTIDIEN — Adulte francophone", bg: C.greenLight, bold: true, color: C.green, center: true },
    ]
  ], [TW/2, TW/2]),
  SP(300),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 0, after: 0 },
    children: [new TextRun({ text: "Objectif : C1 > C2  |  IELTS 7+  |  Aisance professionnelle",
      font: "Calibri", size: 19, color: C.grayMid, italics: true })]
  }),
  PB(),
];

// ============================================================
// HOW TO USE
// ============================================================
const howToUse = [
  H1("Comment utiliser ce guide"),
  P("Chaque temps est presente selon la meme structure systematique pour un apprentissage progressif et efficace :"),
  SP(40),
  tbl([
    [ H("ELEMENT", C.darkBlue), H("CONTENU", C.darkBlue) ],
    [ { t: "Structure & Forme",        bg: C.steel,        bold: true, color: C.darkBlue },
      "Construction grammaticale — formes affirmative, negative, interrogative" ],
    [ { t: "Usages & Nuances",         bg: C.steel,        bold: true, color: C.darkBlue },
      "Quand l'utiliser, du niveau A1 au C2, avec toutes les subtilites natives" ],
    [ { t: "Exemples PRO (GRC Cyber)", bg: C.tealLight,    bold: true, color: C.teal    },
      "Rapports, reunions, emails, audits, presentations securite" ],
    [ { t: "Exemples Quotidiens",      bg: C.greenLight,   bold: true, color: C.green   },
      "Conversations entre amis, descriptions, recits, situations courantes" ],
    [ { t: "Pieges Francophones",      bg: C.amberLight,   bold: true, color: C.amber   },
      "Erreurs structurelles des francophones, faux-amis grammaticaux, comparaisons fr/en" ],
    [ { t: "Niveaux C1 / C2",          bg: C.purpleLight,  bold: true, color: C.purple  },
      "Usages avances que les natifs utilisent mais qui ne s'enseignent jamais en cours standard" ],
  ], [2400, 6626]),
  SP(100),
  callout("Chaque section est autonome. Tu peux travailler un temps specifique sans lire le guide en entier. Les tableaux PRO et QUOTIDIEN sont systematiquement presents pour que tu aies toujours un exemple ancre dans ton contexte reel.", "note"),
  PB(),
];

// ============================================================
// SECTION 1 — PRESENT SIMPLE
// ============================================================
const s1 = [
  H1("Section 1 — Le Present Simple"),
  P("Temps fondamental mais bien plus riche que ce qu'on enseigne au lycee. Le present simple couvre huit usages distincts, du plus basique (A1) au plus raffine (C2)."),
  SP(60),

  // 1.1 Formation
  H2("1.1 — Formation"),
  tbl([
    [ H("SUJET"), H("AFFIRMATIF"), H("NEGATIF"), H("QUESTION") ],
    [ "I / You / We / They", GRAY("work"), GRAY("do not work  /  don't work"), GRAY("Do I / you / we / they work?") ],
    [ { t: "He / She / It  (+s/es/ies)", bg: C.amberLight, bold: true, color: C.amber },
      { t: "works",                      bg: C.amberLight, color: C.amber },
      { t: "does not work  /  doesn't",  bg: C.amberLight, color: C.amber },
      { t: "Does he / she / it work?",   bg: C.amberLight, color: C.amber } ],
    [ { t: "TO BE — pas de DO",          bg: C.purpleLight, bold: true, color: C.purple },
      { t: "am / is / are",              bg: C.purpleLight, color: C.purple },
      { t: "am not / isn't / aren't",    bg: C.purpleLight, color: C.purple },
      { t: "Am I? / Is he? / Are they?", bg: C.purpleLight, color: C.purple } ],
  ], [2000, 2200, 2526, 2300]),
  SP(80),
  callout("TO BE est son propre auxiliaire. On ne forme JAMAIS le negatif ou la question avec DO/DOES avec TO BE. 'Does she be tired?' est incorrect. La forme juste est 'Is she tired?'", "wrong"),
  callout("He/She/It : on ajoute -s (work > works), -es pour les terminaisons sibilantes (watch > watches, go > goes), ou -ies quand le verbe se termine par consonne + y (try > tries). C'est le son final qui compte, pas l'orthographe.", "fr"),
  SP(120),

  // 1.2 Usages
  H2("1.2 — Les 8 usages du Present Simple (A1 a C2)"),
  SP(40),

  // Usage 1
  H3("Usage 1 — Verites generales, faits scientifiques, lois naturelles"),
  P("Tout ce qui est toujours vrai : lois de la physique, definitions, principes invariables."),
  SP(40),
  tbl([
    [ H("USAGE"), hPro(), hDay() ],
    [ "Faits toujours vrais / lois",
      PRO("Ransomware encrypts files and demands a ransom."),
      DAY("Water boils at 100 degrees Celsius at sea level.") ],
    [ "Definitions et descriptions stables",
      PRO("A DPO oversees an organisation's data protection compliance."),
      DAY("My brother works as a structural engineer in Bordeaux.") ],
    [ "Descriptions d'une organisation",
      PRO("Our SOC monitors network traffic 24 hours a day, 7 days a week."),
      DAY("This cafe opens every day at 7 in the morning.") ],
  ], [2200, 3400, 3426]),
  SP(80),
  callout("En francais, on utilise souvent 'ca fait que', 'du coup' ou le present de narration. En anglais, le present simple est direct, factuel, sans fioritures. Pas de mot de liaison superflu.", "fr"),
  SP(100),

  // Usage 2
  H3("Usage 2 — Habitudes, routines et frequence"),
  P("Le present simple decrit ce que l'on fait regulierement. Les adverbes de frequence precisent le rythme."),
  SP(40),
  tbl([
    [ H("ADVERBE DE FREQUENCE"), hPro(), hDay() ],
    [ "always  (toujours)",
      PRO("I always document risk findings immediately after discovery."),
      DAY("I always have coffee before checking my emails.") ],
    [ "usually / generally  (generalement)",
      PRO("We usually run penetration tests on a quarterly basis."),
      DAY("We usually meet on Fridays after work for a drink.") ],
    [ "often / frequently  (souvent)",
      PRO("Attackers often exploit unpatched systems within days of disclosure."),
      DAY("She often forgets her keys — it's become a running joke.") ],
    [ "sometimes  (parfois)",
      PRO("I sometimes work from home on Fridays when there are no client calls."),
      DAY("Sometimes I just need a long walk to clear my head.") ],
    [ "rarely / seldom  (rarement)",
      PRO("We rarely encounter zero-day exploits in SMB environments."),
      DAY("He rarely shows up on time, to be perfectly honest.") ],
    [ "never  (jamais)",
      PRO("Never click on unverified attachments or links — ever."),
      DAY("I never go to bed before midnight. Terrible habit.") ],
  ], [2200, 3400, 3426]),
  SP(80),
  callout("Position de l'adverbe : AVANT le verbe principal, mais APRES le verbe TO BE. 'She is always late' (correct) | 'She always arrives late' (correct) | 'She arrives always late' (incorrect). Regle systematique.", "fr"),
  SP(100),

  // Usage 3
  H3("Usage 3 — Conditions habituelles et relations cause-effet"),
  P("Le present simple exprime ce qui se passe systematiquement dans certaines circonstances. Tres utile pour decrire des processus et des comportements previsibles."),
  SP(40),
  tbl([
    [ H("STRUCTURE"), hPro(), hDay() ],
    [ "When + present simple",
      PRO("When an incident occurs, the team activates the IR playbook immediately."),
      DAY("When I'm stressed, I tend to overeat. Not proud of it.") ],
    [ "If + present simple",
      PRO("If a vendor fails the third-party risk assessment, we suspend the contract."),
      DAY("If she texts me, I usually reply within a minute.") ],
    [ "Whenever + present simple",
      PRO("The system generates an alert whenever it detects anomalous traffic patterns."),
      DAY("He gets grumpy whenever he hasn't had enough sleep.") ],
  ], [2200, 3400, 3426]),
  SP(80),
  callout("Regle critique : apres WHEN, IF, AS SOON AS dans une proposition conditionnelle, on utilise TOUJOURS le present simple, jamais WILL. 'When it will rain...' est incorrect. La forme juste est 'When it rains...'", "fr"),
  SP(100),

  // Usage 4
  H3("Usage 4 — Descriptions personnelles, possession et circonstances actuelles"),
  SP(40),
  tbl([
    [ H("CATEGORIE"), hPro(), hDay() ],
    [ "Possession  (have)",
      PRO("I have eight years of experience in information security."),
      DAY("I have a small flat near the city centre.") ],
    [ "Caracteristiques permanentes",
      PRO("She speaks fluent English, French, and intermediate German."),
      DAY("She has dark hair and always wears vintage clothes.") ],
    [ "Circonstances professionnelles",
      PRO("I work as a GRC consultant for a Big Four advisory firm."),
      DAY("I'm right-handed and completely useless at drawing.") ],
  ], [2200, 3400, 3426]),
  SP(100),

  // Usage 5
  H3("Usage 5 — Futur programme / agenda officiel  (B2+)"),
  P("Quand un evenement futur est inscrit dans un horaire officiel ou un calendrier fixe, le present simple peut s'utiliser a la place de WILL ou GOING TO."),
  SP(40),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("The audit review meeting starts at 9 AM tomorrow."),
      DAY("The train to Amsterdam leaves at 18:42.") ],
    [ PRO("The ISO 27001 certification expires in March of next year."),
      DAY("The match kicks off at 8 PM tonight. Don't be late.") ],
    [ PRO("The new GDPR amendment comes into force on 1 January."),
      DAY("The film starts in 20 minutes. We should hurry.") ],
  ], [4513, 4513]),
  SP(80),
  callout("La difference avec WILL ou GOING TO : ici l'evenement est un fait programme, publie, imprime quelque part. Ce n'est pas une decision personnelle — c'est une contrainte calendaire externe.", "note"),
  SP(100),

  // Usage 6
  H3("Usage 6 — Correspondance formelle et discours officiel  (C1)"),
  P("Dans un registre tres formel, le present simple remplace le present continu pour marquer la solennite du propos : lettre a un regulateur, prise de parole officielle, email de consultant senior."),
  SP(40),
  tbl([
    [ H("REGISTRE FORMEL — Present Simple", C.teal), H("REGISTRE COURANT — Present Continuous", C.green) ],
    [ PRO("I write to inform you that the risk assessment is complete."),
      DAY("I'm writing to let you know the assessment is done.") ],
    [ PRO("I speak on behalf of the information security committee."),
      DAY("I'm speaking on behalf of my team.") ],
    [ PRO("We share the full incident timeline and remediation report below."),
      DAY("We're sharing the report in this email.") ],
  ], [4513, 4513]),
  SP(80),
  callout("Emails vers la CNIL, l'ANSSI, un client C-suite, une lettre a un conseil d'administration : le present simple sonne plus autoritaire, plus delibere. C'est un marqueur de seniority linguistique. A retenir pour tous vos livrables GRC.", "pro"),
  SP(100),

  // Usage 7
  H3("Usage 7 — DO emphatique : insister sur le verbe  (C1)"),
  P("DO ou DOES peut s'inserer dans une phrase affirmative pour souligner le verbe avec insistance. Tres utile pour convaincre, corriger ou rassurer."),
  SP(40),
  tbl([
    [ H("STRUCTURE"), hPro(), hDay() ],
    [ "Subject + do/does + (adverb) + infinitive",
      PRO("We do conduct quarterly security audits, despite what the report implies."),
      DAY("He does listen to you — you just need to give him time.") ],
    [ "Pour corriger une supposition incorrecte",
      PRO("I know you think we cut corners, but we do follow the NIST framework rigorously."),
      DAY("I do enjoy cooking — I'm just too exhausted after work most days.") ],
    [ "Pour exprimer une conviction sincere",
      PRO("This vulnerability does pose a critical risk to the entire infrastructure."),
      DAY("She does care about her friends — she's just not great at showing it.") ],
  ], [2200, 3400, 3426]),
  SP(80),
  callout("Equivalent francais approximatif : 'Si, je le fais !', 'Je t'assure que c'est le cas', 'C'est bel et bien vrai'. Il n'existe pas de construction directement equivalente en francais — grande valeur ajoutee a maitriser pour sonner natif.", "fr"),
  SP(100),

  // Usage 8
  H3("Usage 8 — Present historique : raconter le passe comme si c'etait maintenant  (C2)"),
  P("Dans une narration orale ou un recit informel, on peut passer du passe simple au present simple pour immerger l'auditeur dans la scene. Outil de storytelling tres naturel chez les anglophones."),
  SP(40),
  tbl([
    [ H("VERSION NEUTRE — Past Simple", C.darkBlue), H("VERSION IMMERSIVE — Present Historique", C.purple) ],
    [ GRAY("The attacker breached the perimeter and exfiltrated 2 TB of data — nobody noticed."),
      ADV("So the attacker breaches the perimeter, right? He then exfiltrates 2 TB of data — and nobody notices for three days.") ],
    [ GRAY("She walked in, saw the mess, and immediately called the police."),
      ADV("So she walks in, sees the absolute mess... and she just calls the police right there. Classic.") ],
  ], [4513, 4513]),
  SP(80),
  callout("Ne pas utiliser pour des faits historiques dates. 'In 1969, Neil Armstrong walks on the moon' est incorrect. Le present historique est reserve au storytelling conversationnel, pas aux enonces factuels historiques.", "wrong"),
  SP(120),

  // 1.3 Recap
  H2("1.3 — Tableau recapitulatif : les 8 usages en un coup d'oeil"),
  tbl([
    [ H("USAGE"), H("NIVEAU"), H("MOT-CLE / SIGNAL"), H("EXEMPLE COURT") ],
    [ "Verites / faits permanents",    { t: "A1", center: true }, "always, every, generally",      "Ransomware encrypts data." ],
    [ "Habitudes & routines",          { t: "A2", center: true }, "often, never, every day",       "I review logs every morning." ],
    [ "Conditions habituelles",        { t: "B1", center: true }, "when, if, whenever",            "When an alert fires, we escalate." ],
    [ "Descriptions & possession",     { t: "A2", center: true }, "have, be, work as",             "She has five years of experience." ],
    [ "Futur agenda / timetable",      { t: "B2", center: true }, "tomorrow, at X PM, on Monday",  "The audit starts at 9 AM." ],
    [ { t: "Correspondance formelle",  bg: C.tealLight,   color: C.teal },
      { t: "C1", center: true,         bg: C.tealLight,   color: C.teal },
      { t: "I write, I speak, we share",bg: C.tealLight,  color: C.teal },
      { t: "I write to inform you...", bg: C.tealLight,   color: C.teal } ],
    [ { t: "DO emphatique",            bg: C.purpleLight, color: C.purple },
      { t: "C1", center: true,         bg: C.purpleLight, color: C.purple },
      { t: "do/does + inf. (affirmatif)",bg:C.purpleLight, color: C.purple },
      { t: "We do follow the protocol.",bg: C.purpleLight, color: C.purple } ],
    [ { t: "Present historique",       bg: C.purpleLight, color: C.purple },
      { t: "C2", center: true,         bg: C.purpleLight, color: C.purple },
      { t: "so, and then, right (oral)",bg:C.purpleLight, color: C.purple },
      { t: "So he walks in and...",    bg: C.purpleLight, color: C.purple } ],
  ], [2700, 800, 2400, 3126]),
  SP(120),

  // 1.4 Pieges
  H2("1.4 — Pieges specifiques pour les francophones"),
  tbl([
    [ H("ERREUR COURANTE", C.red), H("FORME CORRECTE", C.green), H("EXPLICATION", C.darkBlue) ],
    [ WRONG("When I will arrive, I will call you."),
      OK("When I arrive, I will call you."),
      "Apres when/if/as soon as conditionnel : present simple, jamais will." ],
    [ WRONG("He is knowing the answer."),
      OK("He knows the answer."),
      "Les verbes d'etat (know, believe, want, love...) ne se mettent pas au continuous." ],
    [ WRONG("I am working here since 3 years."),
      OK("I have been working here for 3 years."),
      "Duree jusqu'au present = present perfect + for, jamais present simple + since." ],
    [ WRONG("Does she be tired?"),
      OK("Is she tired?"),
      "TO BE est son propre auxiliaire — DO ne s'utilise jamais avec BE." ],
    [ WRONG("I am agree."),
      OK("I agree. / I am in agreement."),
      "Agree est un verbe, pas un adjectif. 'I am agree' n'existe pas en anglais." ],
    [ WRONG("She doesn't has a car."),
      OK("She doesn't have a car."),
      "Apres don't/doesn't : toujours l'infinitif sans -s." ],
  ], [2700, 2700, 3626]),
  PB(),
];

// ============================================================
// SECTION 2 — PRESENT CONTINUOUS
// ============================================================
const s2 = [
  H1("Section 2 — Le Present Continu (Present Continuous)"),
  P("Souvent sur-utilise par les francophones qui le calquent sur le present francais. Il a des regles strictes et des usages natifs que peu d'apprenants maitrisent reellement."),
  SP(60),

  H2("2.1 — Formation"),
  tbl([
    [ H("SUJET"), H("AFFIRMATIF"), H("NEGATIF"), H("QUESTION") ],
    [ "I",              GRAY("am working  (I'm working)"),   GRAY("am not working  (I'm not)"), GRAY("Am I working?") ],
    [ "He / She / It",  GRAY("is working  (she's working)"), GRAY("isn't working"),             GRAY("Is she working?") ],
    [ "You / We / They",GRAY("are working  (they're)"),      GRAY("aren't working"),            GRAY("Are they working?") ],
  ], [2000, 2400, 2526, 2100]),
  SP(80),
  callout("Les formes contractees (I'm / She's / They're + V-ing) sont la norme a l'oral et dans les emails informels. Les formes longues (I am / She is) sonnent formelles ou insistantes.", "note"),
  SP(120),

  H2("2.2 — Les 6 usages du Present Continuous"),
  SP(40),

  H3("Usage 1 — Action en cours au moment ou l'on parle  (A1)"),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("The security team is currently investigating the breach."),
      DAY("I'm cooking dinner right now — can I call you back in 10 minutes?") ],
    [ PRO("We are reviewing the vendor's security controls as we speak."),
      DAY("She's talking to someone at the moment — don't interrupt.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 2 — Situation temporaire vs situation permanente  (B1)"),
  P("La distinction cle : une situation temporaire (avec une fin previsible) prend le continuous. Une situation permanente ou stable prend le simple."),
  SP(40),
  tbl([
    [ H("TEMPORAIRE — Continuous", C.teal), H("PERMANENT — Simple", C.green) ],
    [ PRO("I'm covering for my colleague this week — she's on leave."),
      DAY("I work in the GRC department.") ],
    [ PRO("He's handling crisis communications temporarily during the transition."),
      DAY("She manages the compliance team.") ],
    [ PRO("We're using a backup SIEM while the main platform is being upgraded."),
      DAY("We use ServiceNow for incident ticketing.") ],
  ], [4513, 4513]),
  SP(80),
  callout("La regle mentale : imagines-tu une fin prochaine ? -> continuous. Est-ce une realite durable sans fin visible ? -> simple.", "note"),
  SP(100),

  H3("Usage 3 — Arrangement futur concret et confirme  (B2)"),
  P("Le present continuous exprime un futur quand un arrangement a deja ete organise : reservation, RDV confirme, agenda bloque. Tres naturel a l'oral."),
  SP(40),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("I'm presenting the risk findings to the board on Thursday."),
      DAY("We're having dinner with Sarah tonight — it's already booked.") ],
    [ PRO("She's flying to London next week for the on-site audit."),
      DAY("I'm getting a haircut tomorrow morning at 10.") ],
    [ PRO("We're onboarding the new SIEM vendor on Monday morning."),
      DAY("They're moving to a new flat at the end of the month.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 4 — Tendance en train de changer : difference passe / present  (C1)"),
  P("Quand une situation evolue par rapport au passe, le present continuous signale ce changement en cours. Cle pour les analyses et rapports de tendance."),
  SP(40),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("Attackers are increasingly targeting OT and ICS infrastructure."),
      DAY("People are spending more and more time on their phones nowadays.") ],
    [ PRO("Organisations are rapidly adopting Zero Trust security models."),
      DAY("Young people aren't buying cars anymore — they use ride-sharing apps.") ],
    [ PRO("Ransomware groups are diversifying their extortion tactics significantly."),
      DAY("She's becoming noticeably more confident since she started therapy.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 5 — Agacement face a une mauvaise habitude repetee  (C1)"),
  P("Present continuous + always / forever / constantly = exasperation face a une mauvaise habitude. Cette structure n'a pas d'equivalent direct en francais."),
  SP(40),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("The dev team is always deploying to production without going through change management."),
      DAY("He's always interrupting people in meetings. It's incredibly rude.") ],
    [ PRO("They're constantly bypassing the VPN policy — it's a serious security liability."),
      DAY("She's forever losing her keys. I've genuinely lost count.") ],
    [ PRO("This vendor is always missing its SLA response times. Unacceptable."),
      DAY("My flatmate is constantly leaving dishes in the sink.") ],
  ], [4513, 4513]),
  SP(80),
  callout("En francais : 'Il n'arrete pas de...', 'Il est toujours en train de...'. La structure 'He is ALWAYS + -ing' porte cette nuance d'agacement de facon tres naturelle et tres native.", "fr"),
  SP(100),

  H3("Usage 6 — Narration du passe au present continu  (C2)"),
  P("Le present continuous peut etre utilise en narration orale pour rendre une histoire passee plus vivante. L'accent est sur l'action en progression dans la scene."),
  SP(40),
  tbl([
    [ H("VERSION CLASSIQUE — Past Continuous", C.darkBlue), H("VERSION IMMERSIVE — Narration au Present", C.purple) ],
    [ GRAY("I was walking down the street when I saw him."),
      ADV("So I'm walking down the street, right, and I just see him there.") ],
    [ GRAY("She was presenting when the fire alarm went off."),
      ADV("She's right in the middle of her presentation — and the alarm just goes off.") ],
  ], [4513, 4513]),
  SP(120),

  H2("2.3 — Verbes d'etat (Stative Verbs) : jamais au Continuous"),
  P("C'est le piege numero un des francophones. Ces verbes expriment un etat mental, emotionnel ou physique — pas une action. Ils ne prennent pas la forme -ing en temps normal."),
  SP(40),
  tbl([
    [ H("CATEGORIE"), H("VERBES"), H("INCORRECT", C.red), H("CORRECT", C.green) ],
    [ "Opinion / pensee",   "think (croire), believe, know, understand, mean, realise",
      WRONG("I am knowing the answer."),   OK("I know the answer.") ],
    [ "Sentiment / emotion","love, hate, like, prefer, want, wish",
      WRONG("She is loving this project."),  OK("She loves this project.") ],
    [ "Perception passive", "see, hear, smell, taste, feel (subir)",
      WRONG("I am seeing a problem here."), OK("I see a problem here.") ],
    [ "Possession",         "have (posseder), own, belong, contain",
      WRONG("This system is having bugs."), OK("This system has bugs.") ],
    [ "Apparence / etat",   "seem, appear, look (sembler), sound",
      WRONG("The fix is seeming efficient."),OK("The fix seems efficient.") ],
  ], [1800, 3000, 2100, 2126]),
  SP(80),
  callout("Exception C2 — THINK et HAVE peuvent aller au continuous quand ils ont un sens ACTIF. 'I'm thinking about the proposal' (je reflechis activement = action). 'I think it's wrong' (mon opinion = etat). 'I'm having a meeting' (j'assiste a une reunion maintenant). 'I have a car' (je possede = etat).", "c2"),
  SP(120),

  H2("2.4 — Present Simple vs Present Continuous : tableau comparatif"),
  tbl([
    [ H("CRITERE"), H("PRESENT SIMPLE", C.darkBlue), H("PRESENT CONTINUOUS", C.teal) ],
    [ "Duree",         "Permanent, stable, toujours vrai",          "Temporaire, en cours, avec une fin visible" ],
    [ "Changement",    "Situation fixe et etablie",                 "Situation en train d'evoluer" ],
    [ "Futur",         "Horaire / agenda officiel fixe",            "Arrangement deja confirme" ],
    [ "Emotion",       "Neutre / descriptif / factuel",             "Insistance, agacement (avec always)" ],
    [ { t: "Exemple PRO", bg: C.steel, bold: true },
      { t: "She manages the security team.", bg: C.tealLight },
      { t: "She's managing the team while the director is on sick leave.", bg: C.tealLight } ],
    [ { t: "Exemple Quotidien", bg: C.steel, bold: true },
      { t: "I live in Rotterdam.", bg: C.greenLight },
      { t: "I'm living in Rotterdam temporarily — just for this project.", bg: C.greenLight } ],
  ], [2200, 3400, 3426]),
  PB(),
];

// ============================================================
// SECTION 3 — PAST SIMPLE
// ============================================================
const s3 = [
  H1("Section 3 — Le Passe Simple (Past Simple)"),
  P("Equivalent du passe compose ET de l'imparfait en francais — mais pas exactement. La distinction entre past simple, past continuous et past perfect est cruciale pour atteindre C1/C2."),
  SP(60),

  H2("3.1 — Formation"),
  tbl([
    [ H("TYPE"), H("AFFIRMATIF"), H("NEGATIF"), H("QUESTION") ],
    [ "Verbes reguliers  (+ed)", GRAY("worked, visited, called"), GRAY("didn't work"), GRAY("Did you work?") ],
    [ { t: "Verbes irreguliers", bg: C.amberLight, bold: true, color: C.amber },
      { t: "go > went  |  have > had  |  see > saw", bg: C.amberLight, color: C.amber },
      { t: "didn't go", bg: C.amberLight, color: C.amber },
      { t: "Did you go?", bg: C.amberLight, color: C.amber } ],
    [ { t: "TO BE (exception)", bg: C.purpleLight, bold: true, color: C.purple },
      { t: "was (I/he/she/it)  |  were (you/we/they)", bg: C.purpleLight, color: C.purple },
      { t: "wasn't  /  weren't", bg: C.purpleLight, color: C.purple },
      { t: "Was he?  /  Were they?", bg: C.purpleLight, color: C.purple } ],
  ], [2400, 2600, 2000, 2026]),
  SP(80),
  callout("Jamais de DO/DOES avec TO BE au passe. 'Did it was correct?' est incorrect. La forme juste est 'Was it correct?'", "wrong"),
  SP(120),

  H2("3.2 — Verbes irreguliers les plus courants"),
  tbl([
    [ H("INFINITIF"), H("PAST SIMPLE"), H("PAST PARTICIPLE"), H("INFINITIF"), H("PAST SIMPLE"), H("PAST PARTICIPLE") ],
    [ "be",    "was / were","been",     "know",  "knew",   "known"   ],
    [ "break", "broke",     "broken",   "leave", "left",   "left"    ],
    [ "bring", "brought",   "brought",  "make",  "made",   "made"    ],
    [ "buy",   "bought",    "bought",   "meet",  "met",    "met"     ],
    [ "come",  "came",      "come",     "say",   "said",   "said"    ],
    [ "do",    "did",       "done",     "see",   "saw",    "seen"    ],
    [ "drink", "drank",     "drunk",    "send",  "sent",   "sent"    ],
    [ "find",  "found",     "found",    "take",  "took",   "taken"   ],
    [ "give",  "gave",      "given",    "think", "thought","thought" ],
    [ "go",    "went",      "gone/been","write", "wrote",  "written" ],
    [ "have",  "had",       "had",      "get",   "got",    "got"     ],
    [ "hear",  "heard",     "heard",    "tell",  "told",   "told"    ],
  ], [1504, 1504, 1604, 1504, 1504, 1406]),
  SP(80),
  callout("GO : 'gone' = la personne est toujours la-bas. 'been' = la personne est allee et revenue. 'She has gone to London' (elle y est encore). 'She has been to London' (elle y est allee, elle est de retour).", "c2"),
  SP(120),

  H2("3.3 — Les 5 usages du Past Simple"),
  SP(40),

  H3("Usage 1 — Action terminee dans le passe (temps precis)"),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("The attacker breached the perimeter at 3:47 AM on Tuesday."),
      DAY("I met him at a conference last year in Paris.") ],
    [ PRO("We detected the intrusion during the Q3 internal audit."),
      DAY("She told me about it yesterday morning over coffee.") ],
    [ PRO("The CISO informed the board about the incident in March."),
      DAY("We went to Barcelona for a long weekend. Absolutely loved it.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 2 — Habitudes passees avec used to / would  (B1)"),
  P("Trois facons d'exprimer les habitudes passees, avec des nuances importantes :"),
  SP(40),
  tbl([
    [ H("STRUCTURE"), H("NUANCE"), hPro(), hDay() ],
    [ "Past simple + time phrase", "Neutre, factuel",
      PRO("We ran manual audits every quarter."), DAY("She called every Sunday without fail.") ],
    [ "used to + infinitif", "Habitude revolue — contraste avec maintenant",
      PRO("We used to rely on antivirus alone. Unthinkable now."), DAY("I used to eat meat. Now I'm vegan.") ],
    [ "would + infinitif", "Action repetee (PAS pour les etats)",
      PRO("The team would review logs every single morning."), DAY("We would all meet at the same cafe on Fridays.") ],
  ], [1900, 2000, 2613, 2513]),
  SP(80),
  callout("WOULD ne peut pas remplacer USED TO pour les etats (be, have, live...). 'I would be shy when I was young' est incorrect. La forme juste est 'I used to be shy'. Used to = etats ET actions. Would = uniquement les actions.", "wrong"),
  callout("'Used to' n'a pas de present. 'I use to go' est incorrect. Pour le present, on utilise le present simple : 'I usually go'. Pour le negatif : 'I didn't use to' ou 'I used not to' (tres formel).", "fr"),
  SP(100),

  H3("Usage 3 — Description ou fait passe (plus vrai maintenant)"),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("The old security policy was far too vague and lacked measurable controls."),
      DAY("The city was much smaller back then — hard to believe now.") ],
    [ PRO("Our previous SIEM only monitored on-premise assets."),
      DAY("He was incredibly shy when I first met him. Complete transformation.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 4 — Distance et politesse  (B2+)"),
  P("Le passe simple cree une distance temporelle qui adoucit une demande. C'est un marqueur de politesse tres naturel en anglais professionnel."),
  SP(40),
  tbl([
    [ H("DIRECT — Present", C.red), H("POLI — Passe", C.green) ],
    [ WRONG("Do you want coffee?"),            OK("Did you want coffee?  (nettement plus poli)") ],
    [ WRONG("Can I ask you something?"),       OK("I wanted to ask you something... (plus doux)") ],
    [ WRONG("Is now a good time?"),            OK("I was wondering if now was a good time.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 5 — Hypothetiques et irreel : I wish / If + past simple  (B2+)"),
  P("Le past simple s'utilise dans des structures hypothetiques pour parler de l'irreel au present. C'est la base du 2nd conditional."),
  SP(40),
  tbl([
    [ H("STRUCTURE"), hPro(), hDay() ],
    [ "I wish + past simple",
      PRO("I wish we had a more mature incident response plan."),
      DAY("I wish I spoke better Mandarin.") ],
    [ "If + past simple — 2nd conditional",
      PRO("If we had more budget, we'd implement a full SASE architecture."),
      DAY("If I had a car, I'd drive to work instead.") ],
    [ "It's time + past simple",
      PRO("It's time the board took cybersecurity seriously."),
      DAY("It's time you told him the truth.") ],
  ], [2400, 3313, 3313]),
  SP(80),
  callout("'I wish I was' vs 'I wish I were' : les deux sont utilises, mais 'were' est plus formel (subjonctif). 'I wish I were a manager' (ecrit formel) vs 'I wish I was there' (oral). Les deux sont acceptes en C1/C2.", "c2"),
  PB(),
];

// ============================================================
// SECTION 4 — PAST CONTINUOUS
// ============================================================
const s4 = [
  H1("Section 4 — Le Passe Continu (Past Continuous)"),
  P("Essentiel pour decrire des scenes, creer du contraste temporel et raconter des histoires avec nuance. Il est systematiquement en opposition avec le past simple."),
  SP(60),

  H2("4.1 — Formation"),
  tbl([
    [ H("SUJET"), H("AFFIRMATIF"), H("NEGATIF"), H("QUESTION") ],
    [ "I / He / She / It",  GRAY("was working"),  GRAY("wasn't working"),  GRAY("Was he working?") ],
    [ "You / We / They",    GRAY("were working"), GRAY("weren't working"), GRAY("Were they working?") ],
  ], [2400, 2200, 2200, 2226]),
  SP(120),

  H2("4.2 — Les 4 usages cles du Past Continuous"),
  SP(40),

  H3("Usage 1 — Action longue interrompue par une action courte"),
  P("Structure classique : past continuous (action longue) + when/while + past simple (interruption ponctuelle)."),
  SP(40),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("The analyst was reviewing the logs when the critical alert fired."),
      DAY("I was cooking dinner when she called me.") ],
    [ PRO("We were drafting the risk report when the CEO requested an emergency briefing."),
      DAY("He was sleeping when the earthquake hit.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 2 — Description de scene et ambiance (background)"),
  P("En storytelling, le past continuous peint le decor. Actions de fond => continuous. Action principale => past simple."),
  SP(40),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("Alarms were sounding, teams were scrambling, and the IR lead walked in calmly."),
      DAY("The sun was setting, birds were singing — it was a perfect summer evening.") ],
    [ PRO("While analysts were monitoring the SIEM, the attacker was pivoting laterally."),
      DAY("People were laughing, music was playing — and then the lights went out.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 3 — Deux actions simultanees dans le passe (while)"),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("While the red team was attacking, the blue team was monitoring the traffic."),
      DAY("While she was studying for her exams, he was playing video games.") ],
    [ PRO("The attacker was exfiltrating data while the backup system was still running."),
      DAY("I was listening to a podcast while I was doing the dishes.") ],
  ], [4513, 4513]),
  SP(100),

  H3("Usage 4 — Mauvaise habitude irritante dans le passe  (C1)"),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("He was always skipping the mandatory security awareness training."),
      DAY("She was always arriving late to every single meeting. Every. Single. One.") ],
    [ PRO("The dev team was constantly pushing untested code directly to production."),
      DAY("My old flatmate was forever leaving the front door unlocked.") ],
  ], [4513, 4513]),
  SP(120),

  H2("4.3 — Past Simple vs Past Continuous : le comparatif decisif"),
  tbl([
    [ H("CRITERE"), H("PAST SIMPLE", C.darkBlue), H("PAST CONTINUOUS", C.teal) ],
    [ "Role dans la phrase",          "Action principale, fait ponctuel",       "Contexte / decor / action interrompue" ],
    [ "Progression temporelle",       "Fait avancer la narration dans le temps", "Ne fait pas avancer le temps — simultaneite" ],
    [ "Connexion entre evenements",   "Cree un lien logique ou chronologique",  "Pas de connexion automatique entre events" ],
    [ "Duree relative",               "Court, ponctuel, termine",               "Long, en progression, non termine au moment" ],
    [ { t: "Exemple PRO", bg: C.steel, bold: true },
      { t: "The CISO called an emergency meeting.", bg: C.tealLight },
      { t: "The team was still analysing the data when he called.", bg: C.tealLight } ],
    [ { t: "Exemple Quotidien", bg: C.steel, bold: true },
      { t: "I dropped my phone.", bg: C.greenLight },
      { t: "I was running when I dropped my phone.", bg: C.greenLight } ],
  ], [2400, 3313, 3313]),
  PB(),
];

// ============================================================
// SECTION 5 — PRESENT PERFECT
// ============================================================
const s5 = [
  H1("Section 5 — Le Present Perfect"),
  P("LE temps qui n'existe pas en francais et qui cause le plus d'erreurs. Comprendre le present perfect, c'est franchir un cap decisif vers C1."),
  SP(60),

  H2("5.1 — Formation"),
  tbl([
    [ H("SUJET"), H("AFFIRMATIF"), H("NEGATIF"), H("QUESTION") ],
    [ "I / You / We / They", GRAY("have worked  (I've worked)"), GRAY("haven't worked"), GRAY("Have you worked?") ],
    [ "He / She / It",       GRAY("has worked  (she's worked)"), GRAY("hasn't worked"),  GRAY("Has she worked?") ],
  ], [2000, 2600, 2200, 2226]),
  SP(80),
  callout("Le participe passe (past participle) est DIFFERENT du past simple pour les verbes irreguliers. go > went > gone | write > wrote > written | see > saw > seen | break > broke > broken. Voir tableau Section 3.", "fr"),
  SP(120),

  H2("5.2 — Principe fondamental : la passerelle passe > present"),
  P("Le present perfect parle d'un evenement passe dont les EFFETS ou l'IMPORTANCE existent encore maintenant. C'est le lien entre le passe et le present."),
  SP(40),
  tbl([
    [ H("PAST SIMPLE — evenement coupe du present", C.red), H("PRESENT PERFECT — lien avec le present", C.green) ],
    [ WRONG("I lost my badge. (fait passe, sans consequence directe maintenant)"),
      OK("I've lost my badge. (je n'ai toujours pas de badge — impact present)") ],
    [ WRONG("She gave me the report. (a un moment precis du passe)"),
      OK("She has given me the report. (je l'ai maintenant — resultat present)") ],
    [ WRONG("The attacker breached the system yesterday at 3 AM."),
      OK("The attacker has breached the system. (la breche est active et ouverte maintenant)") ],
  ], [4513, 4513]),
  SP(120),

  H2("5.3 — Les mots cles du Present Perfect"),
  tbl([
    [ H("MOT-CLE"), H("SENS"), hPro(), hDay() ],
    [ { t: "YET",     bg: C.steel, bold: true }, "Non accompli jusqu'a maintenant (neg. ou question)",
      PRO("Have you patched the server yet?"), DAY("I haven't eaten yet. I'm starving.") ],
    [ { t: "ALREADY", bg: C.steel, bold: true }, "Accompli plus tot que prevu (surprise)",
      PRO("The vendor has already submitted the DPIA."), DAY("She's already watched that film three times!") ],
    [ { t: "JUST",    bg: C.steel, bold: true }, "Accompli tres recemment",
      PRO("We've just received the full audit findings."), DAY("I've just got off the phone with him.") ],
    [ { t: "FOR",     bg: C.steel, bold: true }, "Duree encore active (for + duree)",
      PRO("I've worked in GRC for eight years."), DAY("She's lived in Paris for five years.") ],
    [ { t: "SINCE",   bg: C.steel, bold: true }, "Point de depart (since + date/moment)",
      PRO("We've used this SIEM since 2019."), DAY("I've known him since we were at school.") ],
    [ { t: "EVER",    bg: C.steel, bold: true }, "Dans toute ta vie (question d'experience)",
      PRO("Have you ever handled a live ransomware incident?"), DAY("Have you ever been to Japan?") ],
    [ { t: "NEVER",   bg: C.steel, bold: true }, "Jamais dans toute ta vie",
      PRO("I've never seen a breach this sophisticated."), DAY("I've never been to Japan — it's on my list.") ],
  ], [1200, 2400, 2813, 2613]),
  SP(80),
  callout("YET se place en fin de phrase. ALREADY et JUST se placent entre have/has et le participe passe. FOR + duree ('for 3 years'). SINCE + point de depart dans le temps ('since 2020', 'since Monday', 'since I was a child').", "note"),
  SP(120),

  H2("5.4 — Present Perfect Simple vs Continuous  (B2+)"),
  tbl([
    [ H("CRITERE"), H("PP SIMPLE"), H("PP CONTINUOUS") ],
    [ "Focus principal",   "Resultat accompli, fait acheve",                        "Activite en cours ou recemment arretee" ],
    [ "Question implicite","Est-ce fait ? Oui.",                                    "Depuis combien de temps ? Quelle activite ?" ],
    [ "Duree / temporalite","Souvent permanent ou definitif",                       "Souvent temporaire, encore en cours possible" ],
    [ { t: "Exemple PRO", bg: C.steel, bold: true },
      { t: "I have completed the risk assessment. (c'est fait, fini)", bg: C.tealLight },
      { t: "I have been working on the risk assessment all week. (toujours en cours)", bg: C.tealLight } ],
    [ { t: "Exemple Quotidien", bg: C.steel, bold: true },
      { t: "She has learned English. (elle parle anglais, c'est acquis)", bg: C.greenLight },
      { t: "She has been learning English since last year. (elle apprend encore)", bg: C.greenLight } ],
  ], [2400, 3313, 3313]),
  SP(120),

  H2("5.5 — Present Perfect vs Past Simple : la confusion fatale"),
  tbl([
    [ H("UTILISE PAST SIMPLE quand...", C.red), H("UTILISE PRESENT PERFECT quand...", C.green) ],
    [ WRONG("Tu donnes un temps precis : yesterday, in 2020, at 3 PM, last week"),
      OK("Le temps n'est pas precise ou n'est pas important") ],
    [ WRONG("L'evenement n'a plus de lien avec le present"),
      OK("L'evenement a des effets ou une pertinence dans le present") ],
    [ WRONG("We detected the breach last Tuesday at 2 AM. (heure precise)"),
      OK("We have detected a critical breach in the system. (resultat present)") ],
    [ WRONG("Did you go to the conference? (evenement specifique passe)"),
      OK("Have you ever been to a cybersecurity conference? (experience de vie)") ],
  ], [4513, 4513]),
  SP(80),
  callout("EN FRANCAIS, les deux se traduisent souvent par le passe compose. 'J'ai perdu mes cles' peut etre les deux en anglais selon le contexte : 'I lost my keys earlier' (past simple, c'est passe) vs 'I've lost my keys!' (present perfect, je les cherche encore). Le contexte et la presence d'un marqueur temporel font toute la difference.", "fr"),
  PB(),
];

// ============================================================
// SECTION 6 — PAST PERFECT & FUTURE PERFECT
// ============================================================
const s6 = [
  H1("Section 6 — Past Perfect & Future Perfect"),
  SP(60),

  H2("6.1 — Le Past Perfect  (had + past participle)"),
  P("Permet d'exprimer qu'une action dans le passe s'est produite AVANT une autre action dans le passe. C'est le 'passe du passe'."),
  SP(60),
  tbl([
    [ H("SUJET"), H("AFFIRMATIF"), H("NEGATIF"), H("QUESTION") ],
    [ "All subjects", GRAY("had worked  /  had gone"), GRAY("hadn't worked  /  hadn't gone"), GRAY("Had she worked?") ],
  ], [2000, 2800, 2600, 1626]),
  SP(80),
  tbl([
    [ H("USAGE"), hPro(), hDay() ],
    [ "Evenement AVANT un autre event passe",
      PRO("By the time we contained the breach, the attacker had already exfiltrated the data."),
      DAY("When I arrived at the cinema, the film had already started.") ],
    [ "Expliquer la cause d'une situation passee",
      PRO("The system crashed because we hadn't tested the patch in a staging environment."),
      DAY("She was exhausted because she hadn't slept properly all week.") ],
    [ "Espoirs ou plans passes non realises",
      PRO("We had hoped to launch the new security policy in Q1, but delays pushed it to Q3."),
      DAY("I had always wanted to visit Morocco, but I never had the money.") ],
    [ { t: "3rd Conditional  (C1)", bg: C.purpleLight, bold: true, color: C.purple },
      ADV("If we had patched the vulnerability in time, we would have avoided the breach entirely."),
      ADV("If I had studied harder, I would have passed the exam first time.") ],
  ], [2400, 3313, 3313]),
  SP(80),
  callout("En francais c'est le plus-que-parfait ('j'avais deja fini quand il est arrive'). La logique est similaire, mais l'anglais utilise le past perfect de facon plus systematique en narration, surtout pour indiquer la causalite.", "fr"),
  SP(120),

  H2("6.2 — Le Future Perfect  (will have + past participle)"),
  P("Projette une action comme accomplie a un moment futur specifique. On se place mentalement dans le futur et on regarde en arriere."),
  SP(40),
  tbl([
    [ hPro(), hDay() ],
    [ PRO("By end of Q2, we will have completed all critical vulnerability remediations."),
      DAY("By the time you arrive, I will have cooked dinner — don't worry.") ],
    [ PRO("By next year, the team will have fully migrated to the new SIEM platform."),
      DAY("She will have finished her degree by June.") ],
    [ PRO("Don't schedule the meeting at 6 PM — the team will have left by then."),
      DAY("Don't call after 10 — I'll have gone to bed by then.") ],
  ], [4513, 4513]),
  SP(80),
  callout("Signal cle : 'By + point futur dans le temps'. 'By Friday', 'by the time you...', 'by 2027'. Si tu vois ce pattern, le future perfect est souvent la forme correcte.", "note"),
  PB(),
];

// ============================================================
// SECTION 7 — FUTURE
// ============================================================
const s7 = [
  H1("Section 7 — Exprimer le Futur"),
  P("Il n'existe pas de futur simple en anglais comme en francais. Il y a quatre structures principales, chacune avec une nuance distincte qu'il faut maitriser pour sonner natif."),
  SP(60),

  H2("7.1 — Vue d'ensemble : les 4 structures"),
  tbl([
    [ H("STRUCTURE"), H("USAGE PRINCIPAL"), hPro(), hDay() ],
    [ "will + infinitif", "Decision spontanee, prediction, promesse, offre",
      PRO("I'll send you the report by EOD."), DAY("I'll get it — don't move.") ],
    [ "going to + infinitif", "Plan deja decide, prediction avec preuve visible",
      PRO("We're going to migrate to Azure next quarter."), DAY("Look at those clouds — it's going to rain.") ],
    [ "Present Continuous", "Arrangement futur concret et confirme",
      PRO("I'm presenting the findings on Thursday."), DAY("We're having dinner with them tonight.") ],
    [ "Present Simple", "Horaire / agenda fixe et officiel (timetable)",
      PRO("The compliance deadline falls on Friday."), DAY("The flight boards at 6:15.") ],
  ], [1900, 2500, 2313, 2313]),
  SP(120),

  H2("7.2 — WILL vs GOING TO : la distinction essentielle"),
  tbl([
    [ H("CRITERE"), H("WILL", C.darkBlue), H("GOING TO", C.teal) ],
    [ "Moment de la decision",      "Decide AU MOMENT ou l'on parle",         "Decide AVANT de parler — plan etabli" ],
    [ "Preuve physique visible",    "Aucune — pure prediction ou opinion",     "Oui — preuve visible, evidente" ],
    [ "Niveau de certitude",        "Moins certain, plus hypothetique",        "Plus certain, intention claire" ],
    [ { t: "Exemple PRO", bg: C.steel, bold: true },
      { t: "— We need help on this.  — I'll review it this afternoon. (decide la, maintenant)", bg: C.tealLight },
      { t: "We're going to implement MFA across all systems next month. (plan deja etabli)", bg: C.tealLight } ],
    [ { t: "Exemple Quotidien", bg: C.steel, bold: true },
      { t: "I'll have the pasta. (je viens juste de decider au restaurant)", bg: C.greenLight },
      { t: "I'm going to have the pasta — I decided on the way here.", bg: C.greenLight } ],
  ], [2400, 3313, 3313]),
  SP(80),
  callout("En francais, on utilise souvent le meme futur simple ou 'je vais + infinitif' pour les deux cas. L'anglais distingue precisement le processus decisionnel. Etre attentif a cette nuance fait toute la difference en C1/C2.", "fr"),
  SP(120),

  H2("7.3 — WILL : usages avances  (C1/C2)"),
  tbl([
    [ H("USAGE"), hPro(), hDay() ],
    [ "Volonte / willingness",
      PRO("The vendor says they'll fix the critical issue by Friday."),
      DAY("I'll help you move the furniture — just say when.") ],
    [ { t: "Habitude irritante au PRESENT (avec always)", bg: C.purpleLight, bold: true, color: C.purple },
      ADV("He will keep ignoring the password policy — it's a real security liability."),
      ADV("She will leave her things everywhere. It drives me absolutely mad.") ],
    [ { t: "Certitude sur le PRESENT (speculation sur ailleurs)", bg: C.purpleLight, bold: true, color: C.purple },
      ADV("Don't worry — she'll be stuck in traffic. That's why she's late."),
      ADV("He'll be asleep by now. Don't call him.") ],
  ], [2800, 3113, 3113]),
  SP(80),
  callout("WILL + habitude irritante au present : 'He WILL keep doing that' = 'Il n'arrete vraiment pas de faire ca'. C'est le meme usage que ALWAYS + present continuous mais avec une saveur plus froide, plus las. Tres C2.", "c2"),
  PB(),
];

// ============================================================
// MASTER RECAP TABLE
// ============================================================
const recap = [
  H1("Tableau General de Synthese — Tous les temps"),
  P("Reference rapide : formation, usage principal et signal linguistique pour chaque temps."),
  SP(60),
  tbl([
    [ H("TEMPS"), H("FORMATION"), H("USAGE PRINCIPAL"), H("SIGNAL / MOT-CLE") ],
    [ "Present Simple",           "V  (+s/es/ies pour he/she/it)",      "Habitudes, verites, faits permanents",             "always, often, every, never" ],
    [ "Present Continuous",       "am/is/are + V-ing",                  "Action en cours, temporaire, futur arrange",        "now, at the moment, this week" ],
    [ "Past Simple",              "V-ed  /  irreguliers",               "Action passee terminee, habitudes passees",          "yesterday, in 2020, last year, ago" ],
    [ "Past Continuous",          "was/were + V-ing",                   "Contexte passe, action interrompue, simultaneite",   "while, when, at that time" ],
    [ "Present Perfect Simple",   "have/has + past participle",         "Lien passe-present, experience, resultat",           "yet, already, just, ever, never, for, since" ],
    [ "Present Perfect Continuous","have/has been + V-ing",             "Activite continue jusqu'au present",                 "for, since, how long, lately" ],
    [ "Past Perfect",             "had + past participle",              "Avant une autre action passee",                      "by the time, already, before, after, because" ],
    [ "Future — will",            "will + infinitif",                   "Decision spontanee, prediction, promesse",           "probably, definitely, I think, I'm sure" ],
    [ "Future — going to",        "am/is/are going to + inf.",          "Plan decide, prediction avec preuve visible",         "look!, clearly, I've decided, we've planned" ],
    [ "Future Continuous",        "will be + V-ing",                    "Activite en cours a un moment futur",                "at this time tomorrow, when you arrive" ],
    [ "Future Perfect",           "will have + past participle",        "Accompli avant un point futur donne",                "by Friday, by the time, by 2027" ],
  ], [2400, 2100, 2600, 1926]),
  SP(200),
];

// ============================================================
// ASSEMBLE & EXPORT
// ============================================================
const doc = new Document({
  styles: {
    default: {
      document: { run: { font: "Calibri", size: 20, color: C.gray } }
    },
  },
  sections: [{
    properties: {
      page: {
        size: { width: 11906, height: 16838 }, // A4
        margin: { top: 1080, right: 1080, bottom: 1080, left: 1080 }
      }
    },
    children: [
      ...cover,
      ...howToUse,
      ...s1,
      ...s2,
      ...s3,
      ...s4,
      ...s5,
      ...s6,
      ...s7,
      ...recap,
    ]
  }]
});

// On ajoute l'outil d'exécution de commandes Linux au début ou ici
const { exec } = require('child_process');

// Écriture du fichier Word, puis conversion immédiate en PDF
Packer.toBuffer(doc).then((buffer) => {
    const wordFile = "English_Mastery_Module_1.docx";
    
    // 1. On écrit le fichier Word
    fs.writeFileSync(wordFile, buffer);
    console.log("💾 1. Fichier Word généré.");

    // 2. On lance la conversion en PDF en arrière-plan
    console.log("⏳ 2. Conversion en PDF en cours...");
    exec(`libreoffice --headless --convert-to pdf ${wordFile}`, (err) => {
        if (err) {
            console.error("❌ Erreur lors de la conversion PDF :", err);
            return;
        }
        console.log("🎉 3. Succès ! Le fichier PDF est prêt !");
    });

}).catch((err) => {
    console.error("❌ Erreur globale :", err);
});

