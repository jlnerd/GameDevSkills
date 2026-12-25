import { defineConfig } from 'vitepress'

const skill = (name: string) => ({ text: name, link: `/skills/${name}` })

export default defineConfig({
  base: '/GameDevSkills/',
  lang: 'en-US',
  title: 'GameDevSkills',
  description: 'Claude Code skills for making games, from idea to release.',
  cleanUrls: true,
  themeConfig: {
    nav: [
      { text: 'Guide', link: '/guide/how-it-works' },
      { text: 'Architecture', link: '/guide/architecture' },
      { text: 'Skills', link: '/skills/' },
    ],
    sidebar: [
      { text: 'Guide', items: [
        { text: 'Install', link: '/guide/install' },
        { text: 'How it works', link: '/guide/how-it-works' },
        { text: 'Architecture', link: '/guide/architecture' },
      ] },
      { text: 'Pipeline skills', items: [
        { text: 'Overview', link: '/skills/' },
        ...['game-wayfinder', 'game-plan-through-questioning', 'game-setup', 'game-big-plan'].map(skill),
      ] },
      { text: 'Craft skills', items: [
        'game-concept', 'game-design', 'level-design', 'game-art', 'game-audio', 'game-feel', 'playtest',
        'game-narrative', 'game-ui', 'game-balance', 'game-vfx', 'game-multiplayer', 'game-release',
      ].map(skill) },
    ],
    search: { provider: 'local' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/jlnerd/GameDevSkills' }],
  },
})
