import json

with open('/sessions/vibrant-blissful-newton/restaurants.json') as f:
    restaurants_json = f.read()

html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Impos Restaurant Finder – Jonas Software</title>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
:root {
  --primary:      #1d374b;
  --accent:       #00558b;
  --grey:         #333740;
  --bg-light:     #f4f6f8;
  --bg-card:      #ffffff;
  --border:       rgba(29,55,75,0.12);
  --radius:       10px;
  --shadow:       0 2px 8px rgba(0,0,0,0.10);
  --font:         "Open Sans", -apple-system, "Segoe UI", sans-serif;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: var(--font); background: var(--bg-light); color: var(--grey); min-height: 100vh; }

/* HEADER */
header {
  background: var(--primary);
  padding: 16px 24px;
  display: flex;
  align-items: center;
  gap: 16px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.25);
}
.logo-mark {
  display: flex;
  align-items: center;
  gap: 10px;
  text-decoration: none;
}
.logo-box {
  background: #00558b;
  color: #fff;
  font-weight: 700;
  font-size: 0.85rem;
  padding: 5px 10px;
  border-radius: 4px;
  letter-spacing: 0.03em;
  line-height: 1.2;
}
.logo-tagline {
  color: rgba(255,255,255,0.6);
  font-size: 0.72rem;
  letter-spacing: 0.05em;
  text-transform: uppercase;
}
header h1 {
  color: #fff;
  font-size: 1.1rem;
  font-weight: 700;
  margin-left: 4px;
}
header .header-sub {
  color: rgba(255,255,255,0.65);
  font-size: 0.85rem;
  margin-left: auto;
}

/* MAIN */
main { max-width: 960px; margin: 0 auto; padding: 24px 16px; }

/* SEARCH CARD */
.search-card {
  background: #fff;
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  padding: 20px 24px;
  margin-bottom: 20px;
  border: 1px solid var(--border);
}
.search-card h2 {
  font-size: 1rem;
  font-weight: 700;
  color: var(--primary);
  margin-bottom: 14px;
}
.input-row {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}
.address-input {
  flex: 1;
  min-width: 200px;
  padding: 10px 14px;
  border: 1.5px solid var(--border);
  border-radius: 8px;
  font-family: var(--font);
  font-size: 0.93rem;
  color: var(--grey);
  outline: none;
  transition: border-color 0.2s;
}
.address-input:focus { border-color: var(--accent); }
.btn {
  padding: 10px 18px;
  border: none;
  border-radius: 8px;
  font-family: var(--font);
  font-size: 0.9rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s, transform 0.1s;
  white-space: nowrap;
}
.btn:active { transform: scale(0.97); }
.btn-primary { background: var(--accent); color: #fff; }
.btn-primary:hover { background: #004a7a; }
.btn-secondary { background: var(--primary); color: #fff; }
.btn-secondary:hover { background: #162c3d; }
.btn-outline {
  background: transparent;
  color: var(--accent);
  border: 1.5px solid var(--accent);
}
.btn-outline:hover { background: rgba(0,85,139,0.07); }

/* CONTROLS ROW */
.controls-row {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 16px;
}
.view-toggle {
  display: flex;
  background: #fff;
  border: 1.5px solid var(--border);
  border-radius: 8px;
  overflow: hidden;
}
.view-btn {
  padding: 8px 18px;
  border: none;
  background: transparent;
  font-family: var(--font);
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--grey);
  cursor: pointer;
  transition: background 0.2s, color 0.2s;
}
.view-btn.active { background: var(--accent); color: #fff; }
.count-select {
  padding: 8px 12px;
  border: 1.5px solid var(--border);
  border-radius: 8px;
  font-family: var(--font);
  font-size: 0.88rem;
  color: var(--grey);
  background: #fff;
  cursor: pointer;
  outline: none;
}
.count-select:focus { border-color: var(--accent); }
.results-label {
  font-size: 0.88rem;
  color: var(--grey);
  margin-left: auto;
}

/* PROGRESS BAR */
.progress-wrap {
  background: #fff;
  border-radius: var(--radius);
  border: 1px solid var(--border);
  padding: 12px 16px;
  margin-bottom: 16px;
  display: none;
}
.progress-wrap.visible { display: block; }
.progress-label {
  font-size: 0.83rem;
  color: var(--grey);
  margin-bottom: 8px;
  display: flex;
  justify-content: space-between;
}
.progress-bar-bg {
  background: var(--bg-light);
  border-radius: 4px;
  height: 6px;
  overflow: hidden;
}
.progress-bar-fill {
  background: var(--accent);
  height: 100%;
  border-radius: 4px;
  width: 0%;
  transition: width 0.4s;
}

/* STATUS MESSAGES */
.status-msg {
  text-align: center;
  padding: 40px 20px;
  color: var(--grey);
  font-size: 0.95rem;
  background: #fff;
  border-radius: var(--radius);
  border: 1px solid var(--border);
  box-shadow: var(--shadow);
}
.status-msg .icon { font-size: 2.5rem; margin-bottom: 12px; }
.status-msg p { color: #888; font-size: 0.88rem; margin-top: 6px; }

/* LIST VIEW */
#list-view { display: block; }
.result-item {
  background: #fff;
  border-radius: var(--radius);
  border: 1px solid var(--border);
  padding: 14px 18px;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 14px;
  box-shadow: 0 1px 4px rgba(0,0,0,0.06);
  transition: box-shadow 0.2s;
}
.result-item:hover { box-shadow: var(--shadow); }
.rank-badge {
  background: var(--primary);
  color: #fff;
  font-weight: 700;
  font-size: 0.82rem;
  border-radius: 50%;
  width: 30px;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.result-info { flex: 1; min-width: 0; }
.result-name {
  font-weight: 700;
  font-size: 0.97rem;
  color: var(--primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.result-address {
  font-size: 0.82rem;
  color: #777;
  margin-top: 2px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.result-distance {
  font-weight: 700;
  font-size: 1rem;
  color: var(--accent);
  flex-shrink: 0;
  text-align: right;
  min-width: 70px;
}
.result-distance span {
  font-size: 0.72rem;
  font-weight: 400;
  color: #aaa;
  display: block;
}
.approx-badge {
  font-size: 0.7rem;
  color: #aaa;
  background: var(--bg-light);
  border-radius: 4px;
  padding: 1px 5px;
  margin-top: 2px;
  display: inline-block;
}

/* MAP VIEW */
#map-view { display: none; }
#map { height: 520px; border-radius: var(--radius); border: 1px solid var(--border); box-shadow: var(--shadow); }

/* FOOTER */
footer {
  text-align: center;
  padding: 24px;
  color: #aaa;
  font-size: 0.78rem;
  margin-top: 16px;
}

/* RESPONSIVE */
@media (max-width: 600px) {
  .input-row { flex-direction: column; }
  .address-input { min-width: unset; }
  header h1 { display: none; }
  .header-sub { display: none; }
}
</style>
</head>
<body>

<header>
  <div class="logo-mark">
    <div class="logo-box">JONAS<div class="logo-tagline">Software for Life</div></div>
  </div>
  <h1>Impos Restaurant Finder</h1>
  <span class="header-sub">4,262 venues across Australia &amp; NZ</span>
</header>

<main>
  <!-- SEARCH -->
  <div class="search-card">
    <h2>Find restaurants near you</h2>
    <div class="input-row">
      <input type="text" id="address-input" class="address-input"
        placeholder="Enter an address, suburb or postcode…"
        onkeydown="if(event.key===\'Enter\') searchAddress()">
      <button class="btn btn-primary" onclick="searchAddress()">🔍 Search</button>
      <button class="btn btn-secondary" onclick="useGPS()">📍 Use my location</button>
    </div>
    <div id="location-display" style="margin-top:10px; font-size:0.85rem; color:#888; display:none;"></div>
  </div>

  <!-- CONTROLS -->
  <div class="controls-row">
    <div class="view-toggle">
      <button class="view-btn active" id="btn-list" onclick="setView(\'list\')">☰ List</button>
      <button class="view-btn" id="btn-map" onclick="setView(\'map\')">🗺 Map</button>
    </div>
    <select class="count-select" id="count-select" onchange="setCount(this.value)">
      <option value="10">Show 10</option>
      <option value="25">Show 25</option>
      <option value="50">Show 50</option>
      <option value="100">Show 100</option>
      <option value="0">Show all</option>
    </select>
    <span class="results-label" id="results-label"></span>
  </div>

  <!-- PROGRESS -->
  <div class="progress-wrap" id="progress-wrap">
    <div class="progress-label">
      <span id="progress-text">Loading restaurant locations…</span>
      <span id="progress-count"></span>
    </div>
    <div class="progress-bar-bg">
      <div class="progress-bar-fill" id="progress-bar"></div>
    </div>
  </div>

  <!-- LIST VIEW -->
  <div id="list-view">
    <div class="status-msg" id="status-msg">
      <div class="icon">📍</div>
      <strong>Enter your location to find nearby restaurants</strong>
      <p>Use the search bar above or click "Use my location" to get started.</p>
    </div>
    <div id="results-list"></div>
  </div>

  <!-- MAP VIEW -->
  <div id="map-view">
    <div id="map"></div>
  </div>
</main>

<footer>Jonas Software – Internal use only &nbsp;|&nbsp; Location data approximate (postcode level)</footer>

<script>
const RESTAURANTS = ''' + restaurants_json + ''';

let userLat = null, userLng = null;
let userLabel = '';
let currentView = 'list';
let resultCount = 10;
let pcCache = {};      // postcode -> {lat, lng}
let geocodeQueue = [];
let geocoding = false;
let geocodeDone = 0, geocodeTotal = 0;
let mapObj = null;
let mapMarkers = [];
let userMarker = null;

/* ---- INIT ---- */
window.addEventListener('DOMContentLoaded', () => {
  try {
    const saved = localStorage.getItem('jonasRestPcCache');
    if (saved) pcCache = JSON.parse(saved);
  } catch(e) {}
  renderStatus();
});

/* ---- VIEWS ---- */
function setView(v) {
  currentView = v;
  document.getElementById('btn-list').classList.toggle('active', v === 'list');
  document.getElementById('btn-map').classList.toggle('active', v === 'map');
  document.getElementById('list-view').style.display = v === 'list' ? 'block' : 'none';
  document.getElementById('map-view').style.display = v === 'map' ? 'block' : 'none';
  if (v === 'map') {
    initMap();
    updateMap();
  }
}

function setCount(val) {
  resultCount = parseInt(val) || 0;
  if (userLat !== null) renderResults();
}

/* ---- LOCATION ---- */
async function searchAddress() {
  const q = document.getElementById('address-input').value.trim();
  if (!q) return;
  setLocationDisplay('🔍 Searching for "' + q + '"…');
  try {
    const url = 'https://nominatim.openstreetmap.org/search?q=' + encodeURIComponent(q + ', Australia') + '&format=json&limit=1';
    const resp = await fetch(url, {headers: {'User-Agent': 'JonasRestaurantFinder/1.0'}});
    const data = await resp.json();
    if (data && data.length > 0) {
      setUserLocation(parseFloat(data[0].lat), parseFloat(data[0].lon), data[0].display_name);
    } else {
      // Try without "Australia" suffix
      const url2 = 'https://nominatim.openstreetmap.org/search?q=' + encodeURIComponent(q) + '&format=json&limit=1';
      const resp2 = await fetch(url2, {headers: {'User-Agent': 'JonasRestaurantFinder/1.0'}});
      const data2 = await resp2.json();
      if (data2 && data2.length > 0) {
        setUserLocation(parseFloat(data2[0].lat), parseFloat(data2[0].lon), data2[0].display_name);
      } else {
        setLocationDisplay('⚠️ Location not found. Try a more specific address.');
      }
    }
  } catch(e) {
    setLocationDisplay('⚠️ Search failed. Please check your connection.');
  }
}

function useGPS() {
  if (!navigator.geolocation) {
    setLocationDisplay('⚠️ GPS not supported in this browser.');
    return;
  }
  setLocationDisplay('📡 Getting your location…');
  navigator.geolocation.getCurrentPosition(
    pos => setUserLocation(pos.coords.latitude, pos.coords.longitude, 'Your current location'),
    err => setLocationDisplay('⚠️ Could not get GPS location. Try entering an address instead.')
  );
}

function setUserLocation(lat, lng, label) {
  userLat = lat; userLng = lng;
  userLabel = label;
  // Show a short version of the label
  const shortLabel = label.length > 60 ? label.substring(0, 57) + '…' : label;
  setLocationDisplay('✅ Location set: ' + shortLabel);
  startGeocoding();
}

function setLocationDisplay(msg) {
  const el = document.getElementById('location-display');
  el.textContent = msg;
  el.style.display = 'block';
}

/* ---- HAVERSINE ---- */
function haversine(lat1, lon1, lat2, lon2) {
  const R = 6371;
  const dLat = (lat2 - lat1) * Math.PI / 180;
  const dLon = (lon2 - lon1) * Math.PI / 180;
  const a = Math.sin(dLat/2)**2 + Math.cos(lat1*Math.PI/180)*Math.cos(lat2*Math.PI/180)*Math.sin(dLon/2)**2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
}

function fmtDist(km) {
  if (km < 1) return (km*1000).toFixed(0) + ' m';
  if (km < 10) return km.toFixed(1) + ' km';
  return km.toFixed(0) + ' km';
}

/* ---- GEOCODING ---- */
function startGeocoding() {
  // Build list of unique postcodes not yet cached, prioritising user\'s likely state
  const userState = guessStateFromCoords(userLat, userLng);

  const allPCs = {};
  RESTAURANTS.forEach(r => {
    if (r.pc && r.pc !== \'nan\' && !pcCache[r.pc]) {
      allPCs[r.pc] = r;
    }
  });

  // Sort: same state first, then by postcode number
  const pending = Object.keys(allPCs).sort((a, b) => {
    const aIsLocal = allPCs[a].st === userState ? 0 : 1;
    const bIsLocal = allPCs[b].st === userState ? 0 : 1;
    if (aIsLocal !== bIsLocal) return aIsLocal - bIsLocal;
    return a.localeCompare(b);
  });

  geocodeQueue = pending;
  geocodeDone = 0;
  geocodeTotal = pending.length;

  if (geocodeTotal === 0) {
    renderResults();
    return;
  }

  showProgress(true);
  updateProgressUI();
  renderResults(); // Show what we have so far

  if (!geocoding) processGeocodeQueue();
}

function guessStateFromCoords(lat, lng) {
  if (!lat) return null;
  if (lat < -10 && lat > -44 && lng > 112 && lng < 154) {
    // Rough state boundaries
    if (lat > -29 && lng > 138) return \'QLD\';
    if (lat < -37.5) { if (lng > 147) return \'TAS\'; return \'VIC\'; }
    if (lng < 129) { if (lat > -26) return \'NT\'; return \'WA\'; }
    if (lng < 141 && lng > 129) return \'SA\';
    if (lat > -37 && lat < -34 && lng > 140 && lng < 151) return \'NSW\';
    return \'VIC\';
  }
  return null;
}

async function processGeocodeQueue() {
  geocoding = true;
  while (geocodeQueue.length > 0) {
    const pc = geocodeQueue.shift();
    if (pcCache[pc]) { geocodeDone++; continue; }

    // Find a restaurant with this postcode to get country
    const r = RESTAURANTS.find(x => x.pc === pc);
    const country = r ? (r.co === \'New Zealand\' ? \'NZ\' : \'AU\') : \'AU\';
    const countryFull = country === \'NZ\' ? \'New Zealand\' : \'Australia\';

    try {
      const url = \'https://nominatim.openstreetmap.org/search?postalcode=\' + encodeURIComponent(pc) + \'&country=\' + encodeURIComponent(countryFull) + \'&format=json&limit=1\';
      const resp = await fetch(url, {headers: {\'User-Agent\': \'JonasRestaurantFinder/1.0\'}});
      const data = await resp.json();
      if (data && data.length > 0) {
        pcCache[pc] = {lat: parseFloat(data[0].lat), lng: parseFloat(data[0].lon)};
      }
    } catch(e) {}

    geocodeDone++;
    updateProgressUI();

    // Save to localStorage every 20 geocodes
    if (geocodeDone % 20 === 0) {
      saveCache();
      renderResults();
    }

    // Rate limit: 1 req/sec
    await sleep(1050);
  }

  saveCache();
  renderResults();
  geocoding = false;
  showProgress(false);
}

function updateProgressUI() {
  const pct = geocodeTotal > 0 ? Math.round(geocodeDone / geocodeTotal * 100) : 100;
  document.getElementById(\'progress-bar\').style.width = pct + \'%\';
  document.getElementById(\'progress-text\').textContent = \'Loading restaurant locations…\';
  document.getElementById(\'progress-count\').textContent = geocodeDone + \' / \' + geocodeTotal + \' postcodes (\' + pct + \'%)\';
}

function showProgress(show) {
  document.getElementById(\'progress-wrap\').classList.toggle(\'visible\', show);
}

function saveCache() {
  try { localStorage.setItem(\'jonasRestPcCache\', JSON.stringify(pcCache)); } catch(e) {}
}

function sleep(ms) { return new Promise(r => setTimeout(r, ms)); }

/* ---- RENDER RESULTS ---- */
function renderStatus() {
  if (userLat === null) {
    document.getElementById(\'status-msg\').style.display = \'block\';
    document.getElementById(\'results-list\').innerHTML = \'\';
    document.getElementById(\'results-label\').textContent = \'\';
  }
}

function renderResults() {
  if (userLat === null) return;

  // Get all restaurants with known coords
  let withCoords = [];
  RESTAURANTS.forEach(r => {
    const coords = pcCache[r.pc];
    if (coords) {
      const dist = haversine(userLat, userLng, coords.lat, coords.lng);
      withCoords.push({...r, lat: coords.lat, lng: coords.lng, dist, approx: true});
    }
  });

  withCoords.sort((a, b) => a.dist - b.dist);

  const limit = resultCount === 0 ? withCoords.length : resultCount;
  const shown = withCoords.slice(0, limit);

  const totalLoaded = withCoords.length;
  const pct = Math.round(totalLoaded / RESTAURANTS.length * 100);

  document.getElementById(\'results-label\').textContent =
    \'Showing \' + Math.min(shown.length, limit) + \' of \' + totalLoaded + \' venues loaded (\' + pct + \'%)\';

  // List view
  document.getElementById(\'status-msg\').style.display = \'none\';
  const listEl = document.getElementById(\'results-list\');

  if (shown.length === 0) {
    listEl.innerHTML = \'<div class="status-msg"><div class="icon">⏳</div><strong>Loading venue locations…</strong><p>Results will appear as postcodes are geocoded.</p></div>\';
    return;
  }

  listEl.innerHTML = shown.map((r, i) => `
    <div class="result-item">
      <div class="rank-badge">${i+1}</div>
      <div class="result-info">
        <div class="result-name" title="${escHtml(r.n)}">${escHtml(r.n)}</div>
        <div class="result-address">${escHtml(r.a ? r.a + \', \' : \'\')}${escHtml(r.sb)}, ${escHtml(r.st)} ${escHtml(r.pc)}</div>
      </div>
      <div class="result-distance">
        ${fmtDist(r.dist)}
        <span>away</span>
        <div class="approx-badge">~postcode</div>
      </div>
    </div>
  `).join(\'\');

  // Update map if visible
  if (currentView === \'map\') updateMap(shown);
}

function escHtml(s) {
  if (!s) return \'\';
  return String(s).replace(/&/g,\'&amp;\').replace(/</g,\'&lt;\').replace(/>/g,\'&gt;\').replace(/"/g,\'&quot;\');
}

/* ---- MAP ---- */
function initMap() {
  if (mapObj) return;
  mapObj = L.map(\'map\').setView([-25.27, 133.77], 5);
  L.tileLayer(\'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png\', {
    attribution: \'© <a href="https://openstreetmap.org">OpenStreetMap</a>\',
    maxZoom: 18
  }).addTo(mapObj);
}

function updateMap(results) {
  if (!mapObj) return;

  // Clear existing markers
  mapMarkers.forEach(m => m.remove());
  mapMarkers = [];
  if (userMarker) { userMarker.remove(); userMarker = null; }

  if (userLat !== null) {
    userMarker = L.circleMarker([userLat, userLng], {
      radius: 10, fillColor: \'#e74c3c\', color: \'#fff\', weight: 2, fillOpacity: 0.9
    }).addTo(mapObj).bindPopup(\'<strong>Your location</strong>\');
  }

  if (!results) {
    let withCoords = [];
    RESTAURANTS.forEach(r => {
      const c = pcCache[r.pc];
      if (c) withCoords.push({...r, lat: c.lat, lng: c.lng, dist: haversine(userLat||0, userLng||0, c.lat, c.lng)});
    });
    withCoords.sort((a,b) => a.dist - b.dist);
    const limit = resultCount === 0 ? withCoords.length : resultCount;
    results = withCoords.slice(0, limit);
  }

  const bounds = [];
  if (userLat !== null) bounds.push([userLat, userLng]);

  results.forEach((r, i) => {
    const marker = L.circleMarker([r.lat, r.lng], {
      radius: 7, fillColor: \'#00558b\', color: \'#fff\', weight: 1.5, fillOpacity: 0.85
    }).addTo(mapObj).bindPopup(
      \'<strong>\' + escHtml(r.n) + \'</strong><br>\' +
      escHtml((r.a ? r.a + \', \' : \'\') + r.sb + \', \' + r.st + \' \' + r.pc) +
      \'<br><span style="color:#00558b;font-weight:700;">\' + fmtDist(r.dist) + \' away</span>\'
    );
    mapMarkers.push(marker);
    bounds.push([r.lat, r.lng]);
  });

  if (bounds.length > 1) {
    mapObj.fitBounds(bounds, {padding: [40, 40]});
  } else if (bounds.length === 1) {
    mapObj.setView(bounds[0], 12);
  }
}
</script>
</body>
</html>'''

with open('/sessions/vibrant-blissful-newton/restaurant-finder.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"HTML file written: {len(html)/1024:.1f} KB")
