// Receives survey answers from docs/index.html and appends one row per response.
// Setup steps are in apps-script/SETUP.md.
// Standalone project: opens the sheet by ID (bound editor fails with several Google accounts signed in).
const SHEET_ID = "1MbjhgZg410nHmVtgjTLf0KkY2-Cd2sNbBhfTVKmSfKw";

const COLUMNS = [
  "received_at", "version", "lang", "seconds",
  "a1_use", "a2_recommend", "a3_feeling", "a4_like_less", "a5_tired",
  "a6_ok_me", "a7_ok_others", "a8_suspected", "a9_confident",
  "b1_label", "b1_quality", "b1_effort", "b1_share",
  "b2_label", "b2_quality", "b2_effort", "b2_share",
  "b3_label", "b3_quality", "b3_effort", "b3_share",
  "b4_label", "b4_quality", "b4_effort", "b4_share",
  "c1_guess", "c1_conf", "c2_guess", "c2_conf", "c3_guess", "c3_conf", "c4_guess", "c4_conf",
  "d1_age", "d2_status", "d3_country", "e1_why"
];
// Free-text answers keep up to 500 characters, everything else 10.
const LONG = ["e1_why"];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const data = JSON.parse(e.postData.contents);
    // Reject anything that is not a plausible response.
    if (data.hp || !(data.seconds >= 60) || !["fr", "en"].includes(data.lang)) return ok();
    const sheet = SpreadsheetApp.openById(SHEET_ID).getSheetByName("responses");
    if (sheet.getLastRow() === 0) sheet.appendRow(COLUMNS);
    const row = COLUMNS.map(c => c === "received_at" ? new Date().toISOString().slice(0, 10)
      : (data[c] === undefined ? "" : String(data[c]).slice(0, LONG.includes(c) ? 500 : 10)));
    sheet.appendRow(row);
    return ok();
  } catch (err) {
    return ok();
  } finally {
    lock.releaseLock();
  }
}

function ok() {
  return ContentService.createTextOutput("ok");
}
