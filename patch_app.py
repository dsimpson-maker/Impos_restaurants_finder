with open('/sessions/vibrant-blissful-newton/restaurant-finder.html', encoding='utf-8') as f:
    c = f.read()

# --- 1. Add cursor:pointer to .result-item ---
c = c.replace(
    '  transition: box-shadow 0.2s;\n}\n.result-item:hover { box-shadow: var(--shadow); }',
    '  transition: box-shadow 0.2s, border-color 0.2s;\n  cursor: pointer;\n}\n.result-item:hover { box-shadow: var(--shadow); border-color: rgba(0,85,139,0.35); }'
)

# --- 2. Add userOriginStr variable alongside userLabel ---
c = c.replace(
    "let userLat = null, userLng = null;\nlet userLabel = '';",
    "let userLat = null, userLng = null;\nlet userLabel = '';\nlet userOriginStr = ''; // Google Maps origin (lat,lng or address string)"
)

# --- 3. Update searchAddress: store typed address as origin before geocoding ---
c = c.replace(
    "  setLocationDisplay('🔍 Searching for \"' + q + '\"…');",
    "  userOriginStr = q; // store for Google Maps directions\n  setLocationDisplay('🔍 Searching for \"' + q + '\"…');"
)

# --- 4. Update useGPS: store lat,lng string as origin ---
old_gps = "    pos => setUserLocation(pos.coords.latitude, pos.coords.longitude, 'Your current location'),"
new_gps = """    pos => {
      userOriginStr = pos.coords.latitude + ',' + pos.coords.longitude;
      setUserLocation(pos.coords.latitude, pos.coords.longitude, 'Your current location');
    },"""
c = c.replace(old_gps, new_gps)

# --- 5. Add openDirections function after setLocationDisplay ---
open_dirs_fn = """
/* ---- GOOGLE MAPS DIRECTIONS ---- */
function openDirections(r) {
  const dest = [r.a, r.sb, r.st, r.pc, r.co].filter(Boolean).join(', ');
  const origin = userOriginStr || (userLat + ',' + userLng);
  const url = 'https://www.google.com/maps/dir/?api=1' +
    '&origin=' + encodeURIComponent(origin) +
    '&destination=' + encodeURIComponent(dest) +
    '&travelmode=driving';
  window.open(url, '_blank');
}

"""
# Insert before the renderStatus function
c = c.replace(
    '/* ---- HAVERSINE ---- */',
    open_dirs_fn + '/* ---- HAVERSINE ---- */'
)

# --- 6. Make result-item clickable with onclick ---
old_item = '''  listEl.innerHTML = shown.map((r, i) => `
    <div class="result-item">'''
new_item = '''  listEl.innerHTML = shown.map((r, i) => `
    <div class="result-item" onclick="openDirections(${JSON.stringify(r).replace(/`/g, '\\\\`')})" title="Click for directions in Google Maps">'''
c = c.replace(old_item, new_item)

# --- 7. Add a small directions hint to result-address ---
c = c.replace(
    '        <div class="result-address">${escHtml(r.a ? r.a + \', \' : \'\')}${escHtml(r.sb)}, ${escHtml(r.st)} ${escHtml(r.pc)}</div>',
    '        <div class="result-address">${escHtml(r.a ? r.a + \', \' : \'\')}${escHtml(r.sb)}, ${escHtml(r.st)} ${escHtml(r.pc)}</div>\n        <div class="directions-hint">🗺 Tap for directions</div>'
)

# Add CSS for directions hint
c = c.replace(
    '.approx-badge {',
    '''.directions-hint {
  font-size: 0.72rem;
  color: var(--accent);
  margin-top: 3px;
  opacity: 0;
  transition: opacity 0.2s;
}
.result-item:hover .directions-hint { opacity: 1; }
.approx-badge {'''
)

# --- 8. Update updateMap to always show TOP 10 on the map ---
old_map_fallback = """  if (!results) {
    let withCoords = [];
    RESTAURANTS.forEach(r => {
      const c = pcCache[r.pc];
      if (c) withCoords.push({...r, lat: c.lat, lng: c.lng, dist: haversine(userLat||0, userLng||0, c.lat, c.lng)});
    });
    withCoords.sort((a,b) => a.dist - b.dist);
    const limit = resultCount === 0 ? withCoords.length : resultCount;
    results = withCoords.slice(0, limit);
  }"""

new_map_fallback = """  // Map always shows top 10 closest (regardless of list count selector)
  const MAP_LIMIT = 10;
  if (!results) {
    let withCoords = [];
    RESTAURANTS.forEach(r => {
      const c = pcCache[r.pc];
      if (c) withCoords.push({...r, lat: c.lat, lng: c.lng, dist: haversine(userLat||0, userLng||0, c.lat, c.lng)});
    });
    withCoords.sort((a,b) => a.dist - b.dist);
    results = withCoords.slice(0, MAP_LIMIT);
  } else {
    results = results.slice(0, MAP_LIMIT);
  }"""

c = c.replace(old_map_fallback, new_map_fallback)

# --- 9. Update updateMap popup to include directions link ---
old_popup = """    ).addTo(mapObj).bindPopup(
      '<strong>' + escHtml(r.n) + '</strong><br>' +
      escHtml((r.a ? r.a + ', ' : '') + r.sb + ', ' + r.st + ' ' + r.pc) +
      '<br><span style="color:#00558b;font-weight:700;">' + fmtDist(r.dist) + ' away</span>'
    );"""

new_popup = """    ).addTo(mapObj).bindPopup(
      '<strong>' + escHtml(r.n) + '</strong><br>' +
      escHtml((r.a ? r.a + ', ' : '') + r.sb + ', ' + r.st + ' ' + r.pc) +
      '<br><span style="color:#00558b;font-weight:700;">' + fmtDist(r.dist) + ' away</span>' +
      '<br><a href="' + buildMapsUrl(r) + '" target="_blank" style="color:#00558b;font-size:0.85rem;">🗺 Get directions</a>'
    );"""

c = c.replace(old_popup, new_popup)

# Add buildMapsUrl helper near openDirections
c = c.replace(
    'function openDirections(r) {',
    '''function buildMapsUrl(r) {
  const dest = [r.a, r.sb, r.st, r.pc, r.co].filter(Boolean).join(', ');
  const origin = userOriginStr || (userLat + ',' + userLng);
  return 'https://www.google.com/maps/dir/?api=1' +
    '&origin=' + encodeURIComponent(origin) +
    '&destination=' + encodeURIComponent(dest) +
    '&travelmode=driving';
}

function openDirections(r) {'''
)

# Make openDirections use buildMapsUrl for DRY code
c = c.replace(
    """  const dest = [r.a, r.sb, r.st, r.pc, r.co].filter(Boolean).join(', ');
  const origin = userOriginStr || (userLat + ',' + userLng);
  const url = 'https://www.google.com/maps/dir/?api=1' +
    '&origin=' + encodeURIComponent(origin) +
    '&destination=' + encodeURIComponent(dest) +
    '&travelmode=driving';
  window.open(url, '_blank');""",
    "  window.open(buildMapsUrl(r), '_blank');"
)

# --- Verify key changes are present ---
checks = {
    'cursor: pointer on result-item': 'cursor: pointer' in c,
    'userOriginStr variable': 'userOriginStr' in c,
    'openDirections function': 'function openDirections' in c,
    'buildMapsUrl function': 'function buildMapsUrl' in c,
    'onclick on result-item': 'onclick="openDirections' in c,
    'directions hint CSS': 'directions-hint' in c,
    'MAP_LIMIT = 10': 'MAP_LIMIT = 10' in c,
    'Get directions in popup': 'Get directions' in c,
}

all_ok = True
for k, v in checks.items():
    print(f"{'✅' if v else '❌'} {k}")
    if not v: all_ok = False

print(f"\nAll OK: {all_ok}")
print(f"File size: {len(c)/1024:.1f} KB")

with open('/sessions/vibrant-blissful-newton/restaurant-finder.html', 'w', encoding='utf-8') as f:
    f.write(c)
print("Saved.")
