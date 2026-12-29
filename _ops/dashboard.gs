// Google Apps Script. Deploy as a web app accessible only to yourself.
const property = 'YOUR_NUMERIC_GA4_PROPERTY_ID';

function cadence(now, latest) {
  const slot = new Date(now);
  slot.setUTCDate(slot.getUTCDate() - (slot.getUTCDay() + 6) % 7);
  slot.setUTCHours(12, 15, 0, 0);
  // Give Actions and Pages one hour before declaring a missed slot.
  const week = 7 * 86400000;
  if (now < +slot + 3600000) slot.setTime(+slot - week);
  return latest && Date.parse(latest) >= +slot && Date.parse(latest) <= now
    ? 'green' : 'red';
}

function backlog(n) {
  return n >= 4 ? 'green' : n >= 2 ? 'orange' : 'red';
}

function doGet() {
  const now = new Date();
  let html = `<style>
    body{font:18px system-ui;color:#192936;margin:8vh auto;max-width:680px;padding:16px}
    section{padding:20px;margin:12px 0;background:#f2f5f8;border-radius:12px}
    strong{display:block;font-size:28px}
    .green{background:#dcfce7}.orange{background:#ffedd5}.red{background:#fee2e2}
  </style><h1>johncorni.sh</h1>`;
  function card(label, value, color='') {
    html += `<section class="${color}">${label}<strong>${value}</strong></section>`;
  }
  function read(url) {
    return JSON.parse(UrlFetchApp.fetch(url).getContentText());
  }
  try {
    const live = read('https://johncorni.sh/publication.json?t=' + now.getTime());
    if (!live.published) {
      card('Last staged release', 'No release recorded', 'red');
      card('Staged after release', 'Awaiting first release');
    } else {
      const status = cadence(now, live.published);
      const date = Utilities.formatDate(new Date(live.published), 'America/Denver', 'yyyy-MM-dd HH:mm z');
      card('Last staged release', date + (status === 'green' ? ' · On time' : ' · Overdue'), status);
      const n = live.remaining;
      if (!Number.isInteger(n) || n < 0) throw Error('Invalid queue size');
      card('Staged immediately after release', n + (n < 2 ? ' · Refill now' : n < 4 ? ' · Running low' : ' · Ready'), backlog(n));
    }
  } catch (error) {
    card('Publication snapshot', 'Unavailable', 'red');
  }
  try {
    const report = AnalyticsData.Properties.runReport({
      dateRanges: [{startDate:'7daysAgo',endDate:'yesterday'}],
      metrics: [{name:'activeUsers'}, {name:'screenPageViews'}]
    }, 'properties/' + property);
    const values = report.rows?.[0]?.metricValues;
    card('Last 7 complete days', Number(values?.[0].value || 0) + ' active users · '
      + Number(values?.[1].value || 0) + ' views');
  } catch (error) {
    card('Google Analytics', 'Unavailable');
  }
  return HtmlService.createHtmlOutput(html + '<small>Checked ' + now.toUTCString() +
    ' · Reload to refresh</small>').setTitle('Publishing and traffic');
}
