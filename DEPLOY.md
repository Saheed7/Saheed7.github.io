# Put the site live at saheed7.github.io

Time needed: about 15 minutes. Cost: free.

## Step 1. Create the repository (2 minutes)
1. Go to https://github.com and sign in as **Saheed7**.
2. Click **+** at the top right, then **New repository**.
3. Repository name: **Saheed7.github.io** (exactly this; it is what makes the address saheed7.github.io).
4. Choose **Public**. GitHub Pages is free only for public repositories.
5. Leave "Add a README file" unticked. Click **Create repository**.

## Step 2. Upload the files (5 minutes)
1. Download `portfolio-site.zip` and unzip it on your computer.
2. On the empty repository page, click the link **uploading an existing file**.
3. Open the unzipped folder, select **everything inside it** (all .html files, the `assets` and `tools` folders, `.nojekyll`, `robots.txt`, `sitemap.xml`, `README.md`) and drag it into the browser.
   - `index.html` must be at the top level of the repository, not inside another folder.
   - `.nojekyll` is a hidden file. On a Mac press Cmd+Shift+. in Finder to see it; on Windows tick View > Hidden items. If it does not upload, the site still works.
4. Scroll down, type a message such as "First version", click **Commit changes**.

## Step 3. Turn on GitHub Pages (1 minute)
1. In the repository, click **Settings**, then **Pages** in the left menu.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Set **Branch** to **main** and the folder to **/ (root)**. Click **Save**.

## Step 4. Check it (2 to 5 minutes)
1. Wait a couple of minutes, then open **https://saheed7.github.io**.
2. Click through every page on your phone and your computer.
3. The **Actions** tab shows a green tick when each update has gone live.

## Step 5. Use it in your job search
- Put **saheed7.github.io** under your name at the top of every resume.
- On a healthcare resume, also link **saheed7.github.io/healthcare-ai.html**.
- On a FinTech or insurance resume, also link **saheed7.github.io/fintech-ai.html**.
- Add it to your GitHub profile (Edit profile > Website) and your email signature.
- Optional: add the site in Google Search Console (https://search.google.com/search-console), choose "URL prefix", verify, then submit `sitemap.xml`, so a recruiter who searches your name finds it.

## Optional: your own domain (like lukeagbetu.dev)
1. Buy a domain such as `kayodesaheed.dev` from a registrar like Cloudflare, Porkbun or Namecheap (about $12 to $15 a year).
2. In the registrar's DNS settings add four **A** records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`, and one **CNAME** record for `www` pointing to `saheed7.github.io`.
3. In the repository: **Settings > Pages > Custom domain**, enter the domain, click **Save**, then tick **Enforce HTTPS** once it is available.
4. Ask Claude to switch the site's links and sitemap to the new domain.

## Let Claude upload and update it for you instead
1. Connect your GitHub account at https://claude.ai/connect-github and install the Claude GitHub App on the **Saheed7.github.io** repository.
2. Tell Claude in this project "the repo is ready". Claude pushes the site and any future updates.
