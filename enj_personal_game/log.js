import fs from 'fs'
import path from 'path'

function logsPath() {
  return path.resolve(new URL('.', import.meta.url).pathname, '..', 'logs.txt')
}

function isoNow() {
  return new Date().toISOString()
}

export function logError(message, err = null, context = null) {
  const parts = [`${isoNow()} ERROR: ${message}`]
  if (err) {
    parts.push('Error: ' + (err.stack || String(err)))
  }
  if (context) {
    try { parts.push('Context: ' + JSON.stringify(context)) } catch (e) { parts.push('Context: <unserializable>') }
  }
  const entry = parts.join('\n') + '\n\n'
  try {
    fs.appendFileSync(logsPath(), entry, { encoding: 'utf8' })
  } catch (e) {
    // swallow logging errors
  }
}

export default { logError }
