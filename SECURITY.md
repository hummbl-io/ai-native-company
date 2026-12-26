# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it privately:

1. **Do not open a public GitHub issue.**
2. Email reuben@hummbl.io with `hummbl-io/ai-native-company` and the affected version or commit.
3. Describe the impact and include a minimal example using synthetic data. Remove credentials, personal data and private logs before sending.

The [HUMMBL security policy](https://github.com/hummbl-io/.github/blob/main/SECURITY.md) sets an initial response target of 48 hours. If the vulnerability is confirmed, a fix will be prioritized and a security advisory will be published after the fix is deployed.

## License

See the [repository license](LICENSE).

## Reviewing changes locally

The self-hosted GitHub workflow runs on pushes to main and master. Before
merging a pull request, check the proposed index locally from the repository
root. Use a trusted copy of the script when reviewing changes to the script.

```bash
bash .github/scripts/check-staged.sh
```

This check covers a limited set of key formats and conflict markers in
tracked text, including Markdown. Inspect the diff for private source
material separately. Keep sensitive excerpts out of public review.
