'use strict';

// Keep the browser fixture's measured 5D case and pending longer horizons
// consistent when the repository's published EOD advances.
function weeklyCaseDates(calendar,asOf){
  const sessions=calendar.sessions.map(([day])=>day);
  const current=sessions.indexOf(asOf);
  if(calendar.schemaVersion!=='xnys-eod-sessions-v1'||current<7||current+6>=sessions.length){
    throw new RangeError('Weekly case fixture requires a published session with prior and future exchange dates.');
  }
  const dates=index=>({
    signalDate:sessions[index],
    entryDate:sessions[index+1],
    exitDates:Object.fromEntries(['5','20','63','126'].map(horizon=>[
      horizon,sessions[index+1+Number(horizon)]??null
    ])),
  });
  // Entry is the next close; five full exchange sessions later is the exit.
  // Seven sessions back makes that exit precede asOf, with 20D+ still pending.
  return {matured:dates(current-7),pending:dates(current)};
}

module.exports={weeklyCaseDates};
