const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  
  const pages = [
    'http://localhost:3000/index.html',
    'http://localhost:3000/thesis.html',
    'http://localhost:3000/capabilities.html',
    'http://localhost:3000/cases.html',
    'http://localhost:3000/services.html',
    'http://localhost:3000/industries.html',
    'http://localhost:3000/contact.html',
    'http://localhost:3000/service-details.html'
  ];

  for (const url of pages) {
    console.log(`\n=== Checking Page: ${url} ===`);
    try {
      await page.goto(url, { waitUntil: 'domcontentloaded' });
      
      const sections = await page.evaluate(() => {
        return Array.from(document.querySelectorAll('section, main')).map(sec => {
          const style = window.getComputedStyle(sec);
          const titleEl = sec.querySelector('.section-title, h1, h2, h3');
          const titleText = titleEl ? titleEl.textContent.trim() : 'N/A';
          const titleColor = titleEl ? window.getComputedStyle(titleEl).color : 'N/A';
          const titleTag = titleEl ? titleEl.tagName : 'N/A';
          const titleClass = titleEl ? titleEl.className : 'N/A';
          
          return {
            id: sec.id,
            className: sec.className,
            tagName: sec.tagName,
            backgroundColor: style.backgroundColor,
            backgroundImage: style.backgroundImage,
            titleText: titleText.substring(0, 50),
            titleTag,
            titleClass,
            titleColor
          };
        });
      });

      console.table(sections);
    } catch (e) {
      console.error(`Error loading page ${url}:`, e.message);
    }
  }

  await browser.close();
})();
