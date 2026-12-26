---
name: devops
description: CI/CD, Docker, deployment (Vercel/Railway), Sentry/Datadog izleme kurulumu. Sunucu dağıtımı, konteyner yapılandırması veya izleme kurulacaksa kullan.
---
# DevOps & Infrastructure Automation Skill

## Overview
Automates build pipelines, deployment workflows, container orchestration, database migrations, and error monitoring.

---

## Core Playbooks

### 1. GitHub Actions CI/CD Pipeline Setup
- Create automated workflow files (`.github/workflows/ci.yml`).
- Include steps for code checkout, dependency caching, static security audits, Playwright E2E UI tests, and production build checks.

### 2. Branch Protection & Merge Enforcement
- Require CI status checks to pass before merging PRs into `main`.
- Enforce deletion restrictions and block force-pushes (`git push --force`).

### 3. Database Migration Management
- Write idempotent DDL SQL scripts using `CREATE TABLE IF NOT EXISTS`, `ALTER TABLE ... ENABLE ROW LEVEL SECURITY`, and `DROP POLICY IF EXISTS`.
- Ensure migrations can be executed safely without downtime or schema corruption.

### 4. Containerization & Monitoring
- Generate multi-stage Dockerfiles optimized for small image size and non-root execution.
- Configure error monitoring integration hooks for runtime error capture.
