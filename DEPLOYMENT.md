# Deploying to Streamlit Cloud ☁️

Your application is now ready to be deployed to Streamlit Cloud! Follow these steps to make your market analyzer available to the world.

## Prerequisites

1.  **GitHub Account:** You need a GitHub account to host your code.
2.  **Streamlit Cloud Account:** You can sign up using your GitHub account at [share.streamlit.io](https://share.streamlit.io/).

## Step 1: Push Code to GitHub

Since you have a local Git repository, you need to push it to GitHub.

1.  **Create a New Repository on GitHub:**
    *   Go to [https://github.com/new](https://github.com/new).
    *   Name your repository (e.g., `warsaw-padel-analyzer`).
    *   **Do not** initialize with README/gitignore (we already have them).
    *   Click **Create repository**.

2.  **Push Your Code:**
    *   Copy the commands under "…or push an existing repository from the command line".
    *   Run them in your terminal:
        ```bash
        git remote add origin https://github.com/YOUR_USERNAME/warsaw-padel-analyzer.git
        git branch -M main
        git push -u origin main
        ```

## Step 2: Deploy on Streamlit Cloud

1.  **Log in to Streamlit Cloud:**
    *   Go to [share.streamlit.io](https://share.streamlit.io/).
    *   Click **New app**.

2.  **Configure the Deployment:**
    *   **Repository:** Select your new repository (`warsaw-padel-analyzer`).
    *   **Branch:** `main`.
    *   **Main file path:** `app.py`.

3.  **Deploy!**
    *   Click **Deploy!**.

## Step 3: Verify

Streamlit will provision a server and install the dependencies listed in `requirements.txt`.
Once finished, you will see your app running live!

**Note:** The application is configured to automatically generate the `competitors.json` data file if it's missing, so you don't need to worry about uploading data manually.
