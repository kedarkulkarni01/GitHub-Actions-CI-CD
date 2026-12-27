# GitHub Actions CI/CD Portfolio

Workflow examples for pull-request validation, automated tests and repository security checks.

## Included workflows

- `.github/workflows/ci.yml` — Python test job on pushes and pull requests.
- `.github/workflows/security.yml` — dependency review on pull requests and a basic repository secret-file guard.

## Use this repository

1. Push or create a pull request against `main`.
2. Open the Actions tab and inspect the run summary.
3. Configure branch protection to require the CI job before merging.
4. For deployment, use GitHub Environments, reviewer approvals and short-lived OIDC credentials.

## Security

Use minimum workflow permissions, pin third-party actions to reviewed full commit SHAs for production, never echo secrets, and avoid long-lived cloud keys. The included checks are starter examples, not a substitute for a dedicated secret scanner or vulnerability-management process.

## Portfolio evidence

Add screenshots of passing CI, dependency review and branch-protection settings after enabling and running them.
