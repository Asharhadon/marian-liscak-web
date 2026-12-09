// Pri builde stiahne zoznam najnovších videí z kanála @ZabudnutedejinyKysuc (RSS, bez API kľúča).
// Ak sieť nie je dostupná, ponechá existujúci src/data/videos.json.
import fs from 'node:fs';
const HANDLE = process.env.YT_HANDLE || 'ZabudnutedejinyKysuc';
const OUT = 'src/data/videos.json';
const CHANNEL_ID = process.env.YT_CHANNEL_ID || '';
async function main() {
  let id = CHANNEL_ID;
  if (!id) {
    const html = await (await fetch(`https://www.youtube.com/@${HANDLE}`, { headers: { 'accept-language': 'sk' } })).text();
    id = (html.match(/"channelId":"(UC[\w-]{22})"/) || html.match(/channel\/(UC[\w-]{22})/) || [])[1];
  }
  if (!id) throw new Error('channelId sa nenašlo');
  const xml = await (await fetch(`https://www.youtube.com/feeds/videos.xml?channel_id=${id}`)).text();
  const entries = [...xml.matchAll(/<entry>([\s\S]*?)<\/entry>/g)].map(m => ({
    id: (m[1].match(/<yt:videoId>(.*?)<\/yt:videoId>/) || [])[1],
    title: ((m[1].match(/<title>(.*?)<\/title>/) || [])[1] || '').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'"),
    published: (m[1].match(/<published>(.*?)<\/published>/) || [])[1],
  })).filter(e => e.id);
  if (!entries.length) throw new Error('prázdny feed');
  fs.writeFileSync(OUT, JSON.stringify(entries, null, 1));
  console.log(`YouTube: ${entries.length} videí (kanál ${id})`);
}
main().catch(e => { console.warn('YouTube feed nedostupný:', e.message); if (!fs.existsSync(OUT)) fs.writeFileSync(OUT, '[]'); });
