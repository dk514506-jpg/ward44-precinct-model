import type { ContestSpec } from './types';
import { getTokens } from './tokens';

// ── Build the MapLibre style layer array ──────────────────────────────
// Z-order strictly bottom-to-top per ARCHITECTURE §4.

export function buildLayerStack(opts: {
  activeContest: ContestSpec;
  precinctGeoJSON: any; // FeatureCollection with computed fill_color
  hasParcelLens: boolean;
  parcelSubMode: 'class_bucket' | 'unit_band';
}): any[] {
  const t = getTokens();
  const L = t.lineWeights;
  const S = t.surfaces;
  const layers: any[] = [];

  // Z1 bg-paper
  layers.push({
    id: 'bg-paper',
    type: 'background',
    paint: { 'background-color': S.mapPaper },
  });

  // Z3 parks-open-space
  layers.push({
    id: 'parks-open-space',
    type: 'fill',
    source: 'w44-streets',
    'source-layer': 'parks',
    minzoom: 11,
    paint: { 'fill-color': S.park },
  });

  // Z4 out-of-ward-mask (canonical generated-geo.json:outOfWardMask)
  layers.push({
    id: 'out-of-ward-mask',
    type: 'fill',
    source: 'out-of-ward',
    paint: {
      'fill-color': S.outOfWardMask,
      'fill-opacity': S.outOfWardMaskOpacity,
    },
  });

  // Z4.5 water-lake-michigan (above Z4 mask, below Z5 fill; no source-layer)
  layers.push({
    id: 'water-lake-michigan',
    type: 'fill',
    source: 'basemap',
    paint: { 'fill-color': S.water },
  });
  layers.push({
    id: 'water-shoreline-stroke',
    type: 'line',
    source: 'basemap',
    paint: {
      'line-color': '#9fb7c7',
      'line-width': 0.75,
    },
  });

  // Z5 precinct-political-fill
  layers.push({
    id: 'precinct-political-fill',
    type: 'fill',
    source: 'precincts',
    paint: {
      'fill-color': ['get', 'fill_color'],
      'fill-opacity': opts.hasParcelLens
        ? ['interpolate', ['linear'], ['zoom'], 14.5, 0.82, 15.5, 0.16]
        : 0.82,
    },
  });

  // Z5.2 precinct-compare-fill (single-instance Split-Compare curtain)
  layers.push({
    id: 'precinct-compare-fill',
    type: 'fill',
    source: 'precincts-compare',
    paint: {
      'fill-color': ['get', 'fill_color'],
      'fill-opacity': 0.82,
    },
  });

  // Z6 precinct-outside-4a-fill
  layers.push({
    id: 'precinct-outside-4a-fill',
    type: 'fill',
    source: 'precincts',
    filter: ['all',
      ['==', ['get', 'contest_id'], 'schoolboard_4a'],
      ['in', ['get', 'ward_precinct'], ['literal', [44003, 44009, 44012]]],
    ],
    paint: {
      'fill-color': t.status.outside4AFill,
      'fill-opacity': opts.hasParcelLens
        ? ['interpolate', ['linear'], ['zoom'], 14.5, 0.82, 15.5, 0.16]
        : 0.82,
    },
  });

  // Z7 parcel-fabric-fill (hidden until parcel lens / xray)
  layers.push({
    id: 'parcel-fabric-fill',
    type: 'fill',
    source: 'w44-parcels',
    'source-layer': 'parcels',
    minzoom: 13.8,
    layout: { visibility: opts.hasParcelLens ? 'visible' : 'none' },
    paint: {
      'fill-color': parcelFillColorExpression(opts.parcelSubMode),
      'fill-opacity': ['interpolate', ['linear'], ['zoom'], 14.5, 0.0, 15.5, 0.88],
    },
  });

  // Z8 parcel-unknown-hatch (hidden until unit_band lens)
  layers.push({
    id: 'parcel-unknown-hatch',
    type: 'fill',
    source: 'w44-parcels',
    'source-layer': 'parcels',
    minzoom: 13.8,
    filter: ['==', ['get', 'unit_band'], 'UNKNOWN'],
    layout: {
      visibility:
        opts.parcelSubMode === 'unit_band' && opts.hasParcelLens
          ? 'visible'
          : 'none',
    },
    paint: {
      'fill-pattern': 'hatch-45',
      'fill-opacity': ['interpolate', ['linear'], ['zoom'], 14.5, 0.0, 15.5, 0.88],
    },
  });

  // Z9 parcel-edge-hairline (hidden until parcel lens / xray)
  layers.push({
    id: 'parcel-edge-hairline',
    type: 'line',
    source: 'w44-parcels',
    'source-layer': 'parcels',
    minzoom: 14.0,
    layout: { visibility: opts.hasParcelLens ? 'visible' : 'none' },
    paint: {
      'line-color': '#b8b2a6',
      'line-width': L.parcelEdgePx,
    },
  });

  // Z10 streets-local
  layers.push({
    id: 'streets-local',
    type: 'line',
    source: 'w44-streets',
    'source-layer': 'streets',
    minzoom: 12.5,
    filter: ['==', ['get', 'class'], '4'],
    paint: {
      'line-color': S.streetLocal,
      'line-width': L.streetLocalPx,
    },
  });

  // Z11 streets-arterial-casing
  layers.push({
    id: 'streets-arterial-casing',
    type: 'line',
    source: 'w44-streets',
    'source-layer': 'streets',
    minzoom: 11,
    filter: ['in', ['get', 'class'], ['literal', ['2', '3', 'E']]],
    paint: {
      'line-color': S.streetArterialCasing,
      'line-width': ['interpolate', ['linear'], ['zoom'],
        11, L.streetArterialMinPx,
        18, L.streetArterialMaxPx,
      ],
    },
  });

  // Z12 streets-arterial-fill
  layers.push({
    id: 'streets-arterial-fill',
    type: 'line',
    source: 'w44-streets',
    'source-layer': 'streets',
    minzoom: 11,
    filter: ['in', ['get', 'class'], ['literal', ['2', '3', 'E']]],
    paint: {
      'line-color': '#ffffff',
      'line-width': ['interpolate', ['linear'], ['zoom'],
        11, 1.0,
        18, 3.2,
      ],
    },
  });

  // Z13 precinct-boundary-line
  layers.push({
    id: 'precinct-boundary-line',
    type: 'line',
    source: 'precincts',
    paint: {
      'line-color': S.inkPrimary,
      'line-width': L.precinctBoundaryPx,
    },
  });

  // Z13b precinct-recut-dash (cross-recut dashed edges)
  layers.push({
    id: 'precinct-recut-dash',
    type: 'line',
    source: 'precincts',
    filter: ['in', ['get', 'ward_precinct'], ['literal', [44004, 44008]]],
    paint: {
      'line-color': S.inkSecondary,
      'line-width': L.precinctRecutDashPx,
      'line-dasharray': [4, 3],
    },
  });

  // Z14 ward44-outer-boundary
  layers.push({
    id: 'ward44-outer-boundary',
    type: 'line',
    source: 'ward-boundary',
    paint: {
      'line-color': S.inkPrimary,
      'line-width': L.wardOuterBoundaryPx,
    },
  });

  // Z15 precinct-lock-beacon (navy #1f3a5f per ADDENDUM-D)
  layers.push({
    id: 'precinct-lock-beacon',
    type: 'line',
    source: 'precincts',
    filter: ['==', ['get', 'ward_precinct'], -1],
    paint: {
      'line-color': t.chrome.focusAccent,
      'line-width': 2.5,
    },
  });

  // Z15b precinct-hover casing
  layers.push({
    id: 'precinct-hover-casing',
    type: 'line',
    source: 'precincts',
    filter: ['==', ['get', 'ward_precinct'], -1],
    paint: {
      'line-color': t.chrome.hoverOuter,
      'line-width': 3.0,
    },
  });
  layers.push({
    id: 'precinct-hover-inner',
    type: 'line',
    source: 'precincts',
    filter: ['==', ['get', 'ward_precinct'], -1],
    paint: {
      'line-color': t.chrome.hoverInner,
      'line-width': 1.8,
    },
  });

  // Z16 permits-temporal-glyphs (hidden until permits lens)
  layers.push({
    id: 'permits-demolition',
    type: 'circle',
    source: 'permits',
    minzoom: 11.5,
    layout: { visibility: 'none' },
    filter: ['all',
      ['==', ['get', 'c'], 'demolition'],
      ['==', ['get', 'visible'], true],
    ],
    paint: {
      'circle-radius': ['interpolate', ['linear'], ['zoom'], 11.5, 2.5, 18, 6],
      'circle-color': t.contextLenses.permits.demolition,
      'circle-stroke-width': 0.5,
      'circle-stroke-color': '#ffffff',
    },
  });
  layers.push({
    id: 'permits-new-construction',
    type: 'circle',
    source: 'permits',
    minzoom: 11.5,
    layout: { visibility: 'none' },
    filter: ['all',
      ['==', ['get', 'c'], 'new_construction'],
      ['==', ['get', 'visible'], true],
    ],
    paint: {
      'circle-radius': ['interpolate', ['linear'], ['zoom'], 11.5, 2.5, 18, 6],
      'circle-color': t.contextLenses.permits.new_construction,
      'circle-stroke-width': 0.5,
      'circle-stroke-color': '#ffffff',
    },
  });
  layers.push({
    id: 'permits-renovation',
    type: 'circle',
    source: 'permits',
    minzoom: 11.5,
    layout: { visibility: 'none' },
    filter: ['all',
      ['==', ['get', 'c'], 'renovation'],
      ['==', ['get', 'visible'], true],
    ],
    paint: {
      'circle-radius': ['interpolate', ['linear'], ['zoom'], 11.5, 1.5, 18, 3.5],
      'circle-color': t.contextLenses.permits.renovation,
      'circle-opacity': 0.8,
    },
  });
  layers.push({
    id: 'permits-express-easy',
    type: 'circle',
    source: 'permits',
    minzoom: 11.5,
    layout: { visibility: 'none' },
    filter: ['all',
      ['==', ['get', 'c'], 'express_easy'],
      ['==', ['get', 'visible'], true],
    ],
    paint: {
      'circle-radius': ['interpolate', ['linear'], ['zoom'], 11.5, 1.2, 18, 2.5],
      'circle-color': t.contextLenses.permits.express_easy,
      'circle-opacity': 0.6,
    },
  });

  // Z17 transit-cta-pills (rail stations)
  layers.push({
    id: 'transit-cta-pills',
    type: 'circle',
    source: 'transit',
    minzoom: 11.5,
    filter: ['==', ['get', 'type'], 'rail'],
    paint: {
      'circle-radius': ['interpolate', ['linear'], ['zoom'], 11.5, 4, 18, 8],
      'circle-color': S.transitRailPill,
      'circle-stroke-width': 1.5,
      'circle-stroke-color': '#ffffff',
    },
  });

  // Z18a LAKE MICHIGAN label
  layers.push({
    id: 'water-lake-michigan-label',
    type: 'symbol',
    source: 'lake-michigan-label',
    layout: {
      'text-field': ['get', 'label'],
      'text-font': ['Inter SemiBold'],
      'text-size': 13,
      'text-letter-spacing': 0.18,
      'text-transform': 'uppercase',
      'text-allow-overlap': true,
    },
    paint: {
      'text-color': '#6f8797',
      'text-halo-color': '#ffffff',
      'text-halo-width': 1.2,
    },
  });

  // Z18b precinct-labels (†/‡ via self-hosted OFL 8192-8447)
  layers.push({
    id: 'precinct-labels',
    type: 'symbol',
    source: 'precincts',
    minzoom: 11,
    maxzoom: 15.0,
    layout: {
      'text-field': ['get', 'precinct_label'],
      'text-font': ['Inter Regular'],
      'text-size': ['interpolate', ['linear'], ['zoom'],
        11, 9,
        14.2, 11,
        15.0, 0,
      ],
      'text-allow-overlap': true,
    },
    paint: {
      'text-color': S.inkSecondary,
      'text-halo-color': '#ffffff',
      'text-halo-width': 1.5,
      'text-opacity': ['interpolate', ['linear'], ['zoom'],
        14.2, 1.0,
        15.0, 0.0,
      ],
    },
  });

  // Z18c outside-4A italic label (schoolboard_4a only, subdistrict-only filter)
  layers.push({
    id: 'precinct-outside-4a-label',
    type: 'symbol',
    source: 'precincts',
    minzoom: 11,
    filter: ['all',
      ['==', ['get', 'contest_id'], 'schoolboard_4a'],
      ['in', ['get', 'ward_precinct'], ['literal', [44003, 44009, 44012]]],
    ],
    layout: {
      'text-field': ['get', 'outside_4a_label'],
      'text-font': ['Inter SemiBold'],
      'text-size': 10,
      'text-transform': 'uppercase',
      'text-letter-spacing': 0.06,
      'text-allow-overlap': false,
      'text-padding': 6,
      'text-offset': [0, 1.4],
      'symbol-sort-key': 50,
    },
    paint: {
      'text-color': S.inkSecondary,
      'text-halo-color': '#ffffff',
      'text-halo-width': 1.4,
    },
  });

  // Z18d street-labels (arterials 13.5, local 14.5)
  layers.push({
    id: 'street-labels-arterial',
    type: 'symbol',
    source: 'w44-streets',
    'source-layer': 'streets',
    minzoom: 13.5,
    filter: ['in', ['get', 'class'], ['literal', ['2', '3', 'E']]],
    layout: {
      'text-field': ['get', 'street_label'],
      'text-font': ['Inter SemiBold'],
      'text-size': 10,
      'symbol-placement': 'line',
      'symbol-spacing': 350,
      'text-max-angle': 30,
      'text-allow-overlap': false,
    },
    paint: {
      'text-color': S.inkPrimary,
      'text-halo-color': '#ffffff',
      'text-halo-width': 1.5,
    },
  });

  layers.push({
    id: 'street-labels-local',
    type: 'symbol',
    source: 'w44-streets',
    'source-layer': 'streets',
    minzoom: 14.5,
    filter: ['==', ['get', 'class'], '4'],
    layout: {
      'text-field': ['get', 'street_label'],
      'text-font': ['Inter Regular'],
      'text-size': 9,
      'symbol-placement': 'line',
      'symbol-spacing': 350,
      'text-max-angle': 30,
      'text-allow-overlap': false,
    },
    paint: {
      'text-color': S.inkSecondary,
      'text-halo-color': '#ffffff',
      'text-halo-width': 1.4,
    },
  });

  return layers;
}

// ── Parcel fill-color expression (shared by build + runtime toggle) ─────

export function parcelFillColorExpression(subMode: 'class_bucket' | 'unit_band'): any {
  const t = getTokens();
  if (subMode === 'class_bucket') {
    return [
      'match', ['get', 'class_bucket'],
      'single_family', t.contextLenses.parcelClasses.single_family,
      'flat_2_6', t.contextLenses.parcelClasses.flat_2_6,
      'condominium', t.contextLenses.parcelClasses.condominium,
      'multifamily_7plus', t.contextLenses.parcelClasses.multifamily_7plus,
      'commercial_mixed', t.contextLenses.parcelClasses.commercial_mixed,
      'institutional_exempt', t.contextLenses.parcelClasses.institutional_exempt,
      'vacant_special', t.contextLenses.parcelClasses.vacant_special,
      'special_unclear', t.contextLenses.parcelClasses.special_unclear,
      t.contextLenses.parcelClasses.special_unclear,
    ];
  }
  return [
    'match', ['get', 'unit_band'],
    'single family', t.contextLenses.unitBands.single_family,
    'three-flat', t.contextLenses.unitBands.three_flat,
    'duplex', t.contextLenses.unitBands.duplex,
    '4-6', t.contextLenses.unitBands.band_4_6,
    t.status.unknownFill,
  ];
}

// ── Hatch pattern generator ────────────────────────────────────────────

export function createHatchPattern(): HTMLCanvasElement {
  const t = getTokens();
  const size = 8;
  const canvas = document.createElement('canvas');
  canvas.width = size;
  canvas.height = size;
  const ctx = canvas.getContext('2d')!;
  ctx.fillStyle = t.status.unknownFill;
  ctx.fillRect(0, 0, size, size);
  ctx.strokeStyle = t.status.unknownHatchStroke;
  ctx.lineWidth = 1.2;
  // 45° lines
  for (let i = -size; i < size * 2; i += 3) {
    ctx.beginPath();
    ctx.moveTo(i, 0);
    ctx.lineTo(i + size, size);
    ctx.stroke();
  }
  return canvas;
}
