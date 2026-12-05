const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);
await p.pdf({path:process.argv[3],format:'A4',displayHeaderFooter:true,
headerTemplate:'<div style="font-size:7px;color:#888;width:100%;padding:0 15mm">'+(process.argv[4]||'')+'</div>',
footerTemplate:'<div style="font-size:7px;color:#888;width:100%;padding:0 15mm;text-align:right">Seite <span class="pageNumber"></span></div>',
margin:{top:'16mm',bottom:'16mm',left:'15mm',right:'15mm'}});await b.close();})();
