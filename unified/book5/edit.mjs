import fs from 'node:fs/promises';
import { FileBlob, SpreadsheetFile } from '@oai/artifact-tool';
const mode=process.argv[2]||'before';
const book=await SpreadsheetFile.importXlsx(await FileBlob.load(mode==='verify'?'jubeta翻译.xlsx':(mode==='edit'?'unified/book5/verified.xlsx':'unified/backup/jubeta翻译.xlsx')));
const sheet=book.worksheets.getItemAt(0);
console.log((await book.inspect({kind:'sheet',include:'id,name',maxChars:260})).ndjson);
if(mode==='edit'){
 sheet.unmergeCells('G2598:G2601');sheet.unmergeCells('G2603:G2606');
 const edits=JSON.parse(await fs.readFile('unified/book5/targets.json','utf8'));
 for(const [ix, [before,after]] of Object.entries(edits)){
 const cell=sheet.getRange('G'+ix);
 if(cell.values[0][0]!==before)throw Error('Unexpected source G'+ix);
 cell.values=[[after]]; if(after.includes('\n'))cell.format.wrapText=true;
 }
 book.recalculate();
}
console.log((await book.inspect({kind:'region',sheetId:sheet.name,range:'F188:G191',maxChars:400})).ndjson);
console.log(sheet.getRange('G189').values,sheet.getRange('G189').formulas);
if(mode==='verify'){const p=await book.render({sheetName:sheet.name,range:'F2599:G2602',scale:1,format:'png'});await fs.writeFile('unified/book5/sample.png',new Uint8Array(await p.arrayBuffer()));}
const view=await book.render({sheetName:sheet.name,range:'F185:G194',scale:1,format:'png'});
await fs.writeFile('unified/book5/'+mode+'.png',new Uint8Array(await view.arrayBuffer()));
if(mode==='edit'){
 console.log((await book.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:5},maxChars:400})).ndjson);
 await (await SpreadsheetFile.exportXlsx(book)).save('unified/book5/draft.xlsx');
}
