# GitHub Pages Configuration & Repository Setup

This document provides step-by-step instructions for configuring GitHub repository settings for automated GitHub Pages deployment.

---

## ⚙️ Repository Settings & Permissions

### 1. Enable GitHub Actions & Pages Setup
1. Go to repository **Settings** -> **Pages**.
2. Under **Build and deployment**:
   - **Source**: Select **GitHub Actions** (Beta).

### 2. Configure Workflow Permissions
1. Go to repository **Settings** -> **Actions** -> **General**.
2. Scroll to **Workflow permissions**:
   - Select **Read and write permissions**.
   - Check **Allow GitHub Actions to create and approve pull requests**.
3. Click **Save**.

---

## 🔑 Environment Variables & Secrets

The workflow `.github/workflows/deploy-and-test.yml` automatically defines standard defaults:
- `BASE_URL`: `https://ganeshreddy-178.github.io/periodontal-recall-ai/`
- `GITHUB_USERNAME`: `ganeshreddy-178`
- `REPO_NAME`: `periodontal-recall-ai`

### Custom Domain Override (Optional)
If deploying to a custom domain (e.g. `https://recall.dentalclinic.com/`), add a Repository Variable under **Settings** -> **Secrets and variables** -> **Actions** -> **Variables**:
- `BASE_URL` = `https://recall.dentalclinic.com/`

---

## 📋 Required Permissions Block in Workflow

Ensure your workflow includes:
```yaml
permissions:
  contents: write
  pages: write
  id-token: write
  actions: write
```

---

## 🌐 Live Application Verification

Once configured and pushed to `main`, the live app will be accessible at:
`https://ganeshreddy-178.github.io/periodontal-recall-ai/`
