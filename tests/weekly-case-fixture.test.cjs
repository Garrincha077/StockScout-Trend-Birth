const {test}=require('node:test');
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {resolve}=require('node:path');
const {weeklyCaseDates}=require('./fixtures/weekly-case-dates.cjs');

const calendar=JSON.parse(readFileSync(resolve(__dirname,'../lab/data/exchange-sessions-v1.json'),'utf8'));
const sessions=calendar.sessions.map(([day])=>day);

for(const [asOf,entry,exit5] of [
  ['2026-11-20','2026-11-23','2026-12-01'],
  ['2026-11-27','2026-11-30','2026-12-07'],
  ['2026-12-07','2026-12-08','2026-12-15'],
]){
  test('Weekly cases retain measured and pending horizons as publication advances to '+asOf,()=>{
    const {matured,pending}=weeklyCaseDates(calendar,asOf);
    assert.equal(pending.signalDate,asOf);
    assert.equal(pending.entryDate,entry);
    assert.equal(pending.exitDates['5'],exit5);
    assert.equal(matured.exitDates['5'],sessions[sessions.indexOf(asOf)-1]);
    assert.ok(matured.signalDate<matured.entryDate&&matured.entryDate<matured.exitDates['5']);
    for(const sample of [matured,pending]){
      const entryIndex=sessions.indexOf(sample.entryDate);
      for(const [horizon,exit] of Object.entries(sample.exitDates)){
        assert.equal(exit,sessions[entryIndex+Number(horizon)]??null);
        if(sample===pending||horizon!=='5')assert.ok(exit===null||exit>asOf);
      }
    }
  });
}
