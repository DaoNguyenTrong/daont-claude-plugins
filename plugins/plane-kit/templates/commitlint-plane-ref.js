// plane-kit: v{{pluginVersion}}
// Mẫu để gộp tay vào commitlint.config.js: nhận mã {{identifier}}-<số> trong trailer `Refs:` và cảnh báo
// khi commit feat/fix/perf/refactor thiếu trailer. Đổi mức 1 thành 2 để chặn hẳn.
const TYPES_NEEDING_PLANE_REF = ['feat', 'fix', 'perf', 'refactor']

module.exports = {
  parserPreset: {
    parserOpts: { issuePrefixes: ['{{identifier}}-'], issuePrefixesCaseSensitive: false }
  },
  plugins: [
    {
      rules: {
        'plane-ref': ({ type, references }) => [
          !TYPES_NEEDING_PLANE_REF.includes(type) || references.length > 0,
          `${type} commits need a "Refs: {{identifier}}-<n>" footer — name the branch after the work item and the commit-msg hook adds it`
        ]
      }
    }
  ],
  rules: {
    'plane-ref': [1, 'always']
  }
}
