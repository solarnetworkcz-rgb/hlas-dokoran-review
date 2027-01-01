export const sourceLinks = {
  home: 'https://hlasdokoran.blogspot.com/',
  biography: 'https://hlasdokoran.blogspot.com/p/monika-obermajerova-sramlova-nar.html',
  individualVoice: 'https://hlasdokoran.blogspot.com/p/blog-page_65.html',
  voiceWorkshop: 'https://hlasdokoran.blogspot.com/p/blog-page_84.html',
  circleOfSound: 'https://hlasdokoran.blogspot.com/p/blog-page_41.html',
  music: 'https://hlasdokoran.blogspot.com/p/blog-page_12.html',
  rootsConcert: 'https://hlasdokoran.blogspot.com/p/blog-page_28.html',
  leharmonja: 'https://hlasdokoran.blogspot.com/p/blog-page_85.html',
  theta: 'https://hlasdokoran.blogspot.com/p/blog-page_9.html',
  calendar: 'https://hlasdokoran.blogspot.com/p/blog-page_0.html',
  gallery: 'https://hlasdokoran.blogspot.com/p/blog-page_4.html',
  contact: 'https://hlasdokoran.blogspot.com/p/blog-page_97.html',
};

export const offers = [
  {
    number: '01',
    title: 'Individuální práce s hlasem',
    text: 'Setkání věnovaná hlasu, zpěvu a vlastnímu projevu v individuálním tempu.',
    href: '/prace-s-hlasem/',
    label: 'Prozkoumat individuální práci',
  },
  {
    number: '02',
    title: 'Hlasové dílny a kruhy',
    text: 'Hlas Dokořán a Kruh Znění otevírají prostor pro společný hlas a písně.',
    href: '/prace-s-hlasem/',
    label: 'Objevit dílny a kruhy',
  },
  {
    number: '03',
    title: 'Hudba a koncerty',
    text: 'Autorské album Volám Světlem a koncertní programy Mon Akirah.',
    href: '/hudba/',
    label: 'Prozkoumat hudbu',
  },
];

export const voiceOfferings = [
  {
    label: '01 · INDIVIDUÁLNĚ',
    title: 'Zpěv a práce s hlasem',
    text: 'Individuální setkání zaměřená na hlas, zpěv a vlastní projev.',
    href: sourceLinks.individualVoice,
    linkLabel: 'Původní popis individuální práce',
  },
  {
    label: '02 · DÍLNA',
    title: 'Hlas Dokořán',
    text: 'Skupinová hlasová dílna propojující práci s hlasem a dechem.',
    href: sourceLinks.voiceWorkshop,
    linkLabel: 'Původní popis dílny',
  },
  {
    label: '03 · SPOLEČNĚ',
    title: 'Kruh Znění',
    text: 'Společné setkání u písní a manter. Předchozí pěvecká zkušenost není nutná.',
    href: sourceLinks.circleOfSound,
    linkLabel: 'Původní popis Kruhu Znění',
  },
];

export const musicTracks = [
  'Hlásím do kořenů',
  'Probuzení',
  'Píseň Ženám',
  'Sesterství',
  'Odevzdávám se',
  'Volám Světlem',
  'V síle své',
  'Kéž slunce svítí',
];

export const musicPrograms = [
  {
    title: 'Hlasem Do Kořenů',
    text: 'Interaktivní koncertní program Mon Akirah, který zve publikum ke společnému zpěvu.',
    href: sourceLinks.rootsConcert,
    linkLabel: 'Více o programu',
  },
  {
    title: 'Le´HarMonja',
    text: 'Hudební duo, jehož součástí je Mon Akirah. Ukázky a aktuální vystoupení najdete v původních zdrojích.',
    href: sourceLinks.leharmonja,
    linkLabel: 'Více o Le´HarMonja',
  },
];

export const navigation = [
  { href: '/o-mne/', label: 'O mně' },
  { href: '/prace-s-hlasem/', label: 'Práce s hlasem' },
  { href: '/akce/', label: 'Akce' },
  { href: '/hudba/', label: 'Hudba' },
  { href: '/galerie/', label: 'Galerie' },
  { href: '/kontakt/', label: 'Kontakt' },
];

export const secondaryNavigation = [
  { href: '/archiv/', label: 'Archiv původních textů' },
  { href: '/theta-healing/', label: 'Theta Healing' },
];

export const footerNavigation = [
  { href: '/', label: 'Úvod' },
  ...navigation,
  ...secondaryNavigation,
];

export const publicEmail = 'hlasdokoran@seznam.cz';
