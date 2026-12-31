// Portable cross-check: independent expected values in volume_cases.json against the shipped engine.
const fs = require('fs'), vm = require('vm')
const ctx = vm.createContext({})
vm.runInContext(fs.readdirSync('src/engine').sort().map(p => fs.readFileSync('src/engine/' + p, 'utf8')).join('\n'), ctx)
const cases = JSON.parse(fs.readFileSync('tests/volume_cases.json', 'utf8')).cases

const call = q => { const a = ctx.bridge(JSON.stringify(q)); if (a.startsWith('!')) throw Error(a); return a }
const atom = x => x === '' || x === undefined ? null : x[0] === 'n' ? +x.slice(1) : x[0] === 'b' ? x === 'b1' : x[0] === 'd' ? +x.slice(1) : decodeURIComponent(x.slice(1))
const same = (a, b, tol) => typeof b === 'number' && typeof a === 'number' ? Math.abs(a - b) <= Math.max(1e-8, tol * Math.abs(b)) : a === b

function sourceRows(c) {
  return c.data.map((row, i) => row.map((v, j) => {
    const f = (c.formulas || {})[String.fromCharCode(65 + j) + (i + 1)]
    return f === '=NA()' ? { error: '#N/A' } : v
  }))
}

let checked = 0, skipped = 0
const failures = []
for (const [id, c] of Object.entries(cases)) {
  const kind = c.engine
  if (!kind || kind === 'prod:skip') { skipped++; continue }
  try {
    if (kind.startsWith('prod:')) {
      const rows = c.data, settings = {
        J01: { style: 'navy' }, J06: { mode: 'transpose' }, J07: { mode: 'rows', interval: 2, count: 1 },
        J11: { prefix: 'P-', start: 1, step: 1, width: 3, group: false }, J12: {}, J22: { from: 'mm', to: 'in', precision: 4 },
        J27: { mode: 'count', holidays: [], weekend: '0000011' }
      }[kind.slice(5)]
      const got = JSON.parse(call({ op: 'productivity', task: kind.slice(5), settings, data: rows, parts: [rows] })).rows
      for (const [t, r0, c0, block] of c.checks.filter(x => x[0] === 'block')) {
        if (got.length !== block.length) throw Error(`rows ${got.length} != ${block.length}`)
        block.forEach((row, i) => row.forEach((v, j) => { if (!same(got[i][j] ?? null, v === '' ? null : v, 1e-7) && !(v === null && got[i][j] === '')) throw Error(`${i},${j}: ${got[i][j]} != ${v}`) }))
      }
      checked++; continue
    }
    const q = kind === 'feature'
      ? { op: 'feature', id, params: c.params || '', a: { rows: sourceRows(c) }, b: c.other ? { rows: c.other } : undefined }
      : { op: 'run', mode: kind.slice(4), options: {}, a: { rows: c.data }, b: c.other ? { rows: c.other } : undefined }
    const sheets = JSON.parse(call(q)).sheets
    const grid = [], offsets = []
    let offset = 0
    sheets.forEach((s, k) => {
      offsets.push(offset); offset += s.width + 2
      if (s.name === 'Run Info') return
      const text = []
      for (let start = 0; start < s.count; start += 2000) text.push(call({ op: 'block', sheet: k, start }))
      text.join('\n').split('\n').forEach((line, r) => line.split('\t').forEach((x, j) => { (grid[r] = grid[r] || [])[offsets[k] + j] = atom(x) }))
    })
    const tol = c.tolerance || 1e-6
    const at = (row, col) => (grid[row] || [])[col] ?? null
    for (const check of c.checks) {
      if (check[0] === 'body') {
        const [, col, r, v] = check
        const got = at(r + 1, col)
        if (!same(got, v, tol)) throw Error(`row ${r} col ${col}: ${got} != ${v}`)
      } else if (check[0] === 'design') {
        const rows = grid.slice(1)
        const combos = new Set(rows.map(r => r.slice(1, 4).join()))
        if (rows.length !== 8 * check[2] || combos.size !== 8) throw Error('design')
      } else if (check[0] === 'rows') {
        if (grid.length - 1 < check[1]) throw Error(`rows ${grid.length - 1}`)
      }
    }
    checked++
  } catch (e) {
    failures.push(`${id}: ${String(e.message).slice(0, 300)}`)
  }
}
console.log(`engine cross-check: ${checked} passed, ${failures.length} failed, ${skipped} Excel-only`)
failures.forEach(f => console.log('  ' + f))
process.exitCode = failures.length ? 1 : 0
