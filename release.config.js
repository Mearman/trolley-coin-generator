/**
 * Runs on `main`. Reads the commits since the last tag, picks the next version, tags the commit and creates the GitHub Release with generated notes. It commits nothing back: the version lives only in the tag. The workflow attaches the models and pictures to the release afterwards, from the tagged commit, so none of them is committed.
 *
 * Only a change someone using the model can notice releases; documentation, tests, formatting, refactors, build and CI changes do not.
 */
const releaseRules = [
  { breaking: true, release: "major" },
  { type: "feat", release: "minor" },
  { type: "fix", release: "patch" },
  { type: "perf", release: "patch" },
  { type: "revert", release: "patch" },
  { type: "refactor", release: false },
  { type: "docs", release: false },
  { type: "style", release: false },
  { type: "test", release: false },
  { type: "build", release: false },
  { type: "ci", release: false },
  { type: "chore", release: false },
];

/** @type {import("semantic-release").Options} */
export default {
  branches: ["main"],
  plugins: [
    ["@semantic-release/commit-analyzer", { preset: "angular", releaseRules }],
    ["@semantic-release/release-notes-generator", { preset: "angular" }],
    "@semantic-release/github",
    // The next jobs need the tag, so the release hands it over through the job outputs.
    ["@semantic-release/exec", { publishCmd: 'echo "tag=v${nextRelease.version}" >> "$GITHUB_OUTPUT"' }],
  ],
};
