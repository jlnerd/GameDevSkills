// One page per skill, built from its SKILL.md so the docs can't drift from the pack.
import { readFileSync, readdirSync } from 'node:fs'
import { join, posix } from 'node:path'

const root = join(import.meta.dirname, '../..')
const skills = 'plugins/game-dev/skills'
const blob = 'https://github.com/jlnerd/GameDevSkills/blob/main/'

export default {
  watch: [`../../${skills}/*/SKILL.md`],
  paths() {
    return readdirSync(join(root, skills)).sort().map((name) => {
      const text = readFileSync(join(root, skills, name, 'SKILL.md'), 'utf8')
      const [, front, body] = /^---\n([\s\S]*?)\n---\n([\s\S]*)$/.exec(text)
      const description = /^description: (.*)$/m.exec(front)[1]
      const linked = body.replace(/\]\((?!https?:|#)([^)]+)\)/g,
        (_, to) => `](${blob}${posix.join(skills, name, to)})`)
      return {
        params: { skill: name },
        content: `> **When Claude uses it:** ${description}\n\n${linked}`,
      }
    })
  },
}
