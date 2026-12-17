# Student Management DevOps Assignment

An editable learning implementation for the Fall 2026 DevOps assignment: Flask + SQLite CRUD, pytest, GitHub Actions, Docker Compose, Terraform with the local Docker provider, and Ansible local configuration management.

## Folder map

```text
.github/workflows/ci.yml  GitHub Actions build, tests, Docker image build
app/main.py              Flask application and SQLite CRUD
 tests/test_students.py   Four automated tests
Dockerfile               Container image
 docker-compose.yml       Local web deployment with persistent SQLite volume
terraform/                Docker image, network and container as IaC
ansible/                  Local inventory, idempotent playbook and managed config
```

## Requirements

- Git and a GitHub account
- Python 3.12
- Docker Desktop with Docker Compose v2
- Terraform 1.5 or later
- Ansible (WSL or Linux is recommended on Windows)

No paid cloud service is used. Run shell commands in the project folder.

## 1. Run locally and execute tests

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
python -m app.main
```

Open http://127.0.0.1:5000. Add a student, edit it, then delete it. The four tests cover add/view, update, delete and duplicate-email handling.

## 2. Git and GitHub workflow

Create an empty GitHub repository under your own account. In this folder:

```powershell
git init -b main
git add .
git commit -m "feat: add student CRUD application and tests"
git branch development
git switch development
git add .
git commit -m "build: add Docker Compose deployment"
git add .
git commit -m "ci: add automated build and test workflow"
git push -u origin main
git push -u origin development
```

Before pushing, add your repository as `origin` using the URL shown by GitHub:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

Create and merge a feature branch:

```powershell
git switch development
git switch -c feature/student-crud
# Make a small meaningful change, such as improving a form label.
git add .
git commit -m "feat: improve student form usability"
git push -u origin feature/student-crud
git switch development
git merge --no-ff feature/student-crud -m "merge: student CRUD feature"
git push origin development
```

Use your own meaningful edits and commit messages. The instructor asks for main/development, a feature branch merged into development, and at least three meaningful commits. Confirm the graph with `git log --oneline --graph --all`.

## 3. Continuous Integration

The workflow at `.github/workflows/ci.yml` checks out source, installs Python dependencies, compiles the source, executes pytest, and builds the Docker image. Push a commit to `main`, `development`, or `feature/*`, then open the GitHub repository's Actions tab. Save a screenshot of a green successful run showing the test step.

## 4. Docker and Compose deployment

```powershell
docker compose config
docker compose up --build -d
docker compose ps
```

Open http://localhost:5000. Exercise all four CRUD actions in the browser. Persistent records are stored in the named `student_data` volume. Stop the deployment when finished:

```powershell
docker compose down
```

To remove the persistent database too, run `docker compose down -v` (this deletes the demo records).

## 5. Terraform local infrastructure

Terraform independently provisions a Docker image, a Docker network and a container, exposing port 5002. Run from the `terraform` directory:

```powershell
terraform init
terraform validate
terraform plan
terraform apply
terraform output
```

Type `yes` at the apply prompt. Open the printed `application_url` (default http://localhost:5002). Capture command output for init, validate, plan, apply and output. Clean up after evidence capture:

```powershell
terraform destroy
```

Compose and Terraform use different host ports and container names. Do not change the defaults unless the selected ports are free.

## 6. Ansible configuration management

Use WSL/Linux with Ansible installed. From the project root:

```bash
ansible --version
ansible-playbook -i ansible/inventory.ini ansible/site.yml
ansible-playbook -i ansible/inventory.ini ansible/site.yml
```

The first play creates `ansible/managed/` and writes `app.env`; the second play should report `changed=0`. This demonstrates idempotency. The final `stat` task confirms the Compose file exists. Capture both run summaries.

## 7. Show an application update and redeploy

Change a visible label in `app/main.py`, then run:

```powershell
git add app/main.py
git commit -m "feat: update student dashboard label"
docker compose up --build -d
```

Refresh http://localhost:5000 and capture the updated page and `docker compose ps`. Push the commit to GitHub so the updated revision also triggers CI.

## Evidence checklist

Keep screenshots of: (1) branches and commit history, (2) feature merge, (3) successful Actions run and test step, (4) pytest output, (5) Docker build and Compose services, (6) browser CRUD before/after each action, (7) Terraform init/validate/plan/apply/output/destroy, (8) both Ansible runs, and (9) updated UI after redeploy. Screenshots support the work; submit the source files too.

## Important

This is a starter solution and guide. Replace `YOUR-USERNAME` and `YOUR-REPOSITORY`, understand each tool/configuration, make your own feature change, run the commands on your machine, and capture genuine evidence. Do not claim that a screenshot or remote deployment exists until you have actually produced it. Check your course's collaboration and submission rules before submitting generated or assisted work.
