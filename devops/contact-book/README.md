# contact-book

A small Node.js contact manager: an Express API with a static UI for adding, listing, updating and deleting contacts. This is the application used across labs TP1–TP3 of the DevSecOps module.

## Run locally

```bash
npm install
npm test        # 6 Jest tests
node app.js     # http://localhost:3000
```

## Pipeline

`.gitlab-ci.yml` defines four stages:

| Stage | Image | Does |
|-------|-------|------|
| build | `node:18` | `npm install`, `node -c` on each source file |
| test | `node:18` | `npm test` — 6 Jest tests |
| package | `docker:dind` | `docker build` → `contact-book:1.0` (185 MB) |
| deploy | `hashicorp/terraform` | `terraform plan` + `apply`, **manual** |

The deploy stage runs Terraform in `terraform/` and is gated with `when: manual`.

## Infrastructure (`terraform/`)

Provisions the app on AWS:

- `aws_security_group` — inbound 22, 3000, 80 (lab-grade: open to `0.0.0.0/0`)
- `aws_instance` — `t3.micro` on Amazon Linux 2, provisioned by `user_data.sh`

State is stored in an S3 backend (see `provider.tf`). The bucket name and account ID are placeholders — set your own before running.

```bash
cd terraform
terraform init
terraform plan
terraform apply
terraform destroy   # when finished
```

## Notes

- `user_data.sh` installs Node.js 16 (Amazon Linux 2 ships glibc 2.26, too old for Node 18) and starts the app with PM2.
- Never commit `terraform.tfstate*`, `*.pem`, or `.env`.
