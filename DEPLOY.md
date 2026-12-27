# Putting the new raksyon.tech live

Edit the files in this folder, then build the live version into `dist/`: plain HTML, CSS, JavaScript and images. It needs no server code or database, so any static host can serve it (your current host, Cloudflare Pages, Netlify, Vercel, GitHub Pages, S3 + CloudFront, or nginx/Apache).

## 1. Build

Needs Node.js 18 or newer.

```
npm install      (first time only)
npm run build
```

This minifies every page, leaves out internal files, and adds a version to each CSS and JS link so visitors get changes without a hard refresh. It stops with a list of problems if a page fails an SEO or AI-search check (titles, descriptions, canonical addresses, sitemap, structured data, links, crawler access). `dist/` is rebuilt from scratch each time and isn't stored in Git.

## 2. Upload

**On GitHub Pages this is automatic.** Set Settings > Pages > Source to **GitHub Actions** once. After that, every merge to `main` builds and publishes the site (`.github/workflows/pages.yml`); progress shows in the repository's Actions tab. If a check fails, the live site stays as it was. The steps below are only for other hosts.

1. Back up the current site.
2. Upload everything inside `dist/` to the web root that serves https://raksyon.tech/, replacing the old files.
   - Include the hidden `.well-known` folder (it holds `security.txt`). Some FTP tools hide dot-folders by default.
3. In your host's settings, set `404.html` as the "not found" page. On Apache, add `ErrorDocument 404 /404.html` to `.htaccess`; on nginx, `error_page 404 /404.html;`.
4. Make sure HTTPS is on and `http://` and `www.` both redirect to `https://raksyon.tech/`.

Optional, for speed: turn on gzip or Brotli compression, and cache `site.css`, `site.js`, `tester.js` and `assets/` for a week.

## 3. Check it

Open these after uploading:

- http://raksyon.tech/ (must jump to https; if not, tick **Enforce HTTPS** in the GitHub repository under Settings > Pages)
- https://raksyon.tech/robots.txt (shows the sitemap line)
- https://raksyon.tech/sitemap.xml (lists 22 pages)
- https://raksyon.tech/.well-known/security.txt
- https://raksyon.tech/some-page-that-does-not-exist (shows the 404 page)

Old links keep working: `#product`, `#edge`, `#pricing` and `#demo` still exist on the homepage, and `trust.html` still forwards to the privacy page.

## 4. Get indexed by Google

1. Go to https://search.google.com/search-console and add a **Domain** property for `raksyon.tech`. Verify it with the DNS TXT record Google gives you (at your domain registrar).
2. Open **Sitemaps** and submit `sitemap.xml`.
3. Open **URL Inspection**, paste each of these, and click **Request indexing**:
   - https://raksyon.tech/
   - https://raksyon.tech/r-secure.html
   - https://raksyon.tech/pricing.html
   - https://raksyon.tech/faq.html
   - https://raksyon.tech/compare-sentience.html
4. Check the structured data at https://search.google.com/test/rich-results with the homepage and the FAQ page.

## 5. Get indexed by Bing (and the AI search tools that use it)

Go to https://www.bing.com/webmasters, choose **Import from Google Search Console**, and select raksyon.tech. Bing will pick up the sitemap too.

## 6. Check how links look when shared

Paste https://raksyon.tech/ into a LinkedIn post draft or https://www.opengraph.xyz/ to see the share card (title, description and the R-Secure image).

New pages usually start appearing in Google within a few days to a few weeks. Search Console's **Pages** report shows what's indexed.
