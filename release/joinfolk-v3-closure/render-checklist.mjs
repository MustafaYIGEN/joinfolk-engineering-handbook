import fs from "node:fs";
import path from "node:path";
import {fileURLToPath} from "node:url";
const root=path.dirname(fileURLToPath(import.meta.url));
const ledger=JSON.parse(fs.readFileSync(path.join(root,"CHECKLIST.json"),"utf8").replace(/^\uFEFF/,""));
const safe=v=>String(v??"").replace(/\|/g,"\\|").replace(/\r?\n/g," ");
const lines=["# Generated checklist — "+ledger.plan_id+" v"+ledger.plan_version,"","Generated from CHECKLIST.json; never edit statuses here. Review revision: "+ledger.review_revision+". Checkpoint: "+(ledger.execution_checkpoint||"NONE"),"","| Task | State | Title | Dependencies | Model / effort |","|---|---|---|---|---|",...ledger.tasks.map(t=>"| "+t.id+" | "+t.status+" | "+safe(t.title)+" | "+(t.dependencies||[]).join(", ")+" | "+(t.recommended_model||"N/A")+" / "+(t.recommended_effort||"N/A")+" |")];
fs.writeFileSync(path.join(root,"CHECKLIST.md"),lines.join("\n")+"\n");
console.log(JSON.stringify({rendered:true,tasks:ledger.tasks.length,source:"CHECKLIST.json"}));
