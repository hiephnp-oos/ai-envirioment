import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const [engine, commit] = process.argv.slice(2);
const input = JSON.parse(readFileSync(0, 'utf8'));
const module = await import(pathToFileURL(join(engine, 'lib/ziwei/chart-entry.ts')).href);
const generate = module.generateTrueSolarChart ?? module.default?.generateTrueSolarChart;
if (typeof generate !== 'function') throw Error('Upstream entry point unavailable');
const { clock, gender, longitude, lateZishi } = input;
const ziwei = generate({
  year: clock.year, month: clock.month, day: clock.day,
  hour: 0, gender, ...(longitude === null ? {} : {longitude})
}, clock, {lateZishi});
const { fourPillars, fourPillarsLunar } = ziwei.lunarInfo;
for (const pillars of [fourPillars, fourPillarsLunar]) {
  if (!Array.isArray(pillars) || pillars.length !== 4 ||
      !pillars.every(p => typeof p === 'string' && p.length === 2))
    throw Error('Invalid upstream four pillars');
}
if (ziwei.palaces?.length !== 12 || new Set(ziwei.palaces.map(p => p.branch)).size !== 12)
  throw Error('Invalid upstream palaces');
console.log(JSON.stringify({
  schemaVersion: 1, engine: {repository: 'Renhuai123/ziwei-doushu', commit},
  input, ziwei, bazi: {
    order: ['year', 'month', 'day', 'hour'],
    solarTerm: fourPillars, lunarCalendar: fourPillarsLunar,
    convention: 'upstream chart date and two-hour branch midpoint'
  }
}, null, 2));
