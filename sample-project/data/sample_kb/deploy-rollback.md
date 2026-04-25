---
doc_id: deploy-rollback
title: Rolling Back a Deployment
url: https://docs.acme.cloud/deploy/rollback
source_type: public
---
ACME Cloud keeps the last ten successful deployments so you can roll back quickly if a release misbehaves.

To roll back a deployment to a previous version, open the Deployments tab, find the previous successful release, and click Promote. The rollback completes in under a minute and routes traffic to the selected version.

Automated rollback can be enabled so that a failed health check after a deploy automatically restores the previous version without manual action.
