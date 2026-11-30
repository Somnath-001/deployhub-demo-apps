# DeployHub demo apps

Small apps for demonstrating DeployHub
(https://github.com/Somnath-001/self-hosted-deployment-platform).
Each branch is one app at the repository root. Deploy them from the
DeployHub dashboard with repository URL
`https://github.com/Somnath-001/deployhub-demo-apps` and the branch below.

| App name | Branch(es), in order | Expected result |
|---|---|---|
| success-python-app | success-python, then success-python-v2 | Healthy; then a compatible update on the same port |
| success-node-app | success-node | Healthy Node.js app (runtime detected automatically) |
| fail-breaking-api | success-python, then fail-breaking-api | Second deploy blocked by the API compatibility gate |
| fail-unhealthy-app | fail-unhealthy | Trial container fails /health; nothing replaced |
| fail-rollback-app | success-python, then fail-after-promotion | Trial passes, production fails, rolled back to v1 |
| fail-build-error | fail-build | Docker image build fails |
| fail-no-runtime | fail-no-runtime | No Python or Node.js project found |

Every app listens on port 8000 and answers GET /health, as DeployHub requires.
The main branch only holds this README.
