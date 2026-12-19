# dev — DevOps &amp; DevSecOps

Two full interactive courses and seven lab project pages built on a university DevOps/DevSecOps module. One delivery chain is carried from a commit to a hardened release: continuous integration, infrastructure as code, cloud deployment, container orchestration, monitoring, and static security analysis.

**Live:** [Portfolio](https://4ngel0-bit.github.io/dev/)

## Interactive pages

`index.html` is the portfolio hub. Every page under `projects/` is a self-contained static HTML file with its own design and needs no build step.

| Page | Kind | Covers |
|------|------|--------|
| `projects/devops-course.html` | Course | CI/CD, containers, IaC, orchestration, observability, with exercises and a quiz |
| `projects/devsecops-course.html` | Course | Shift-left, SAST/SCA, secrets, supply chain, secure coding, with exercises and a quiz |
| `projects/tp1-pipeline.html` | Lab | GitLab CI: build, test, package |
| `projects/tp2-terraform.html` | Lab | Terraform provisioning on AWS |
| `projects/tp3-ci-aws.html` | Lab | A commit deployed to AWS through Terraform |
| `projects/tp4-k8s.html` | Lab | Kubernetes self-healing deployment |
| `projects/tp5-sast.html` | Lab | SonarQube static analysis, five CWE classes |
| `projects/tp6-zabbix.html` | Lab | Zabbix monitoring wall, triggers |
| `projects/marksync.html` | App | Real-time collaborative markdown editor |

`project.html` is the earlier single-page evidence view, kept for reference. The pages inline their own fonts (`assets/fonts/`); the `build_*.py` scripts regenerate them.

## Source

| Path | Lab | Covers |
|------|-----|--------|
| `devops/contact-book/` | TP1–TP3 | GitLab CI pipeline, Docker, Terraform on AWS, S3 remote state |
| `devops/contact-book-k8s/` | TP4 | Terraform + kind + Kubernetes, self-healing deployment |
| `devsecops/sast-sonarqube/` | TP5 | SAST with SonarQube, five CWE classes found and fixed |
| `devops/marksync-ci/`, `devops/marksync-deploy/` | Extra | A second app through CI, with a gitleaks + npm audit security stage |
| `docs/screenshots/` | — | Pipeline, SonarQube and Zabbix captures |

## The application

A small Express API with a static UI for creating, listing, updating and deleting contacts. Six Jest tests cover the contact store. The image builds on `node:18-alpine` at 185 MB.

```bash
cd devops/contact-book
npm install
npm test        # 6 passing
node app.js     # http://localhost:3000
```

## Results at a glance

- Pipeline: build → test → package → manual deploy, 6/6 tests green
- Terraform: EC2 and security group created from code; Kubernetes cluster (6 resources) from one apply
- Kubernetes: 2 replicas, a deleted pod replaced in about 15 seconds
- Zabbix: 2 hosts, 356 templates, 121 items collecting at 1.63 values/s
- SonarQube: five planted flaws fixed; second scan passes the quality gate with 0 vulnerabilities

## Scope

These are teaching labs. The security scans are reporting-only (`allow_failure`), the AWS firewall rules are lab-grade, and `server-vuln.js` under `devsecops/sast-sonarqube/` is a deliberately vulnerable file kept as the "before" state for the scanner. See the Limits section of the project page for the full list.

---

G.M.I
