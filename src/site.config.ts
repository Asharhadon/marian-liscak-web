// Hlavné nastavenia webu – meňte tu.
export const SITE = {
  // Doména: po rozhodnutí nastavte napr. 'https://marianliscak.sk' alebo 'https://terrakisucensis.eu'
  url: process.env.SITE_URL || 'https://marian-liscak-web.vercel.app',
  author: 'Marián Liščák',
  authorFull: 'PhDr. Marián Liščák, PhD.',
  // Tretí jazyk: 'hu' | 'pl' | 'de' | null  (null = web len SK + EN)
  third: null as null | 'hu' | 'pl' | 'de',
  orcid: '',            // napr. '0000-0002-1825-0097' – doplniť po registrácii
  zenodoCommunity: '',  // voliteľné
  academia: 'https://independent.academia.edu/', // doplniť presný odkaz na profil
  youtubeHandle: 'ZabudnutedejinyKysuc',
  youtubeUrl: 'https://www.youtube.com/@ZabudnutedejinyKysuc',
  email: '',            // kontakt – doplniť, ak ho chcete zverejniť
  spbd: 'https://www.spbd.eu',
};
