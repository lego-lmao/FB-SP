// Read your Marketplace Selling page into window.__M (title, price, status, listed date, clicks).
// Open https://www.facebook.com/marketplace/you/selling , then run: eval this file text, then  await __scan()
// The list is virtualized, so it scrolls and accumulates. Result: JSON string (keep output short; read in slices).
window.__M=window.__M||{};
window.__scan=async()=>{const sl=ms=>new Promise(r=>setTimeout(r,ms));let still=0,last=0;while(still<4){[...document.querySelectorAll('[role=button][aria-label]')].forEach(e=>{const a=e.getAttribute('aria-label');const m=a.match(/^(.*?), \$([\d,]+), (Active|Sold)(?:, Listed on (\d+\/\d+))?.*?(?:, (\d+) clicks? on listing)?$/);if(m)window.__M[m[1]+'|'+m[2]]={t:m[1],p:+m[2].replace(/,/g,''),s:m[3],d:m[4]||'',c:m[5]||''}});window.scrollTo(0,document.body.scrollHeight);await sl(1500);const n=Object.keys(window.__M).length;still=n===last?still+1:0;last=n}return JSON.stringify(Object.values(window.__M)).length+' chars, '+last+' listings'};
// Rejected rows have no "Active" in the label ("We rejected this listing...") -- check them by eye or search the label text.
