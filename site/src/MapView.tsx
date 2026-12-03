import React, { useEffect, useRef } from 'react';
import maplibregl from 'maplibre-gl';
import { Protocol } from 'pmtiles';
import { buildLayerStack, createHatchPattern, parcelFillColorExpression } from './layers';
import { getTokens, contestColor, contestGeometryEra } from './tokens';
import type { ContestSpec, MapViewState, PoiCategory } from './types';

// ── E2 singleton: register the pmtiles protocol ONCE at module scope ──
// (never per-mount inside useEffect — eliminates duplicate registration and
//  aborted Range reads: net::ERR_ABORTED / content-length)
if (!(maplibregl as any).__pmtilesRegistered) {
  const protocol = new Protocol();
  maplibregl.addProtocol('pmtiles', protocol.tile);
  (maplibregl as any).__pmtilesRegistered = true;
}

interface MapViewProps {
  precinctsRaw: any;
  outOfWardMask: any;
  water: any;
  wardBoundary: any;
  transit: any;
  pois: Record<PoiCategory, any[]>;
  contests: ContestSpec[];
  state: MapViewState;
  onSelectPrecinct: (wp: number) => void;
  onSelectParcel: (pin10: string) => void;
  onMapReady?: (map: maplibregl.Map) => void;
}

const WARD_OVERVIEW: { center: [number, number]; zoom: number } = {
  center: [-87.6484, 41.9437],
  zoom: 12.5,
};

const POI_STYLE: Record<PoiCategory, { color: string; radius: number }> = {
  cta_station: { color: '#1f3a5f', radius: 6 },
  park: { color: '#2f6b3a', radius: 6 },
  community_center: { color: '#7a5c2e', radius: 5 },
  grocery_store: { color: '#b25e2a', radius: 5 },
  movie_theater: { color: '#6a2f6b', radius: 5 },
  game_hall: { color: '#2c4a6e', radius: 5 },
  live_music_venue: { color: '#a3245a', radius: 6 },
};

const POI_LAYER_IDS: string[] = (Object.keys(POI_STYLE) as PoiCategory[]).map(
  (cat) => `poi-${cat}`
);

function poisToFC(list: any[]): any {
  return {
    type: 'FeatureCollection',
    features: (list || [])
      .filter((p) => typeof p.lon === 'number' && typeof p.lat === 'number')
      .map((p) => ({
        type: 'Feature',
        geometry: { type: 'Point', coordinates: [p.lon, p.lat] },
        properties: { name: p.name, address: p.address ?? '' },
      })),
  };
}

function geometryForEra(f: any, era: 'M1' | 'M2'): any {
  const geom = era === 'M2'
    ? (f.properties.geom_2026 ?? f.geometry)
    : (f.properties.geom_2023_24 ?? f.geometry);
  return geom.type === 'Polygon' ? geom : f.geometry;
}

function buildPrecinctGeoJSON(raw: any, contest: ContestSpec, era: 'M1' | 'M2'): any {
  const excluded = new Set((contest.excludedPrecincts ?? []).map((e) => e.wardPrecinct));
  return {
    type: 'FeatureCollection',
    features: raw.features.map((f: any) => {
      const wp = f.properties.ward_precinct;
      const rawValue = f.properties[contest.column];
      const value = rawValue === undefined || rawValue === null ? null : Number(rawValue);
      const leader = contest.leaderColumn ? f.properties[contest.leaderColumn] : null;
      const fillColor = excluded.has(wp)
        ? getTokens().status.outside4AFill
        : contestColor(contest, value, leader);
      const isOutside4A = contest.id === 'schoolboard_4a' && excluded.has(wp);
      return {
        type: 'Feature',
        id: wp,
        geometry: geometryForEra(f, era),
        properties: {
          ...f.properties,
          fill_color: fillColor,
          contest_id: contest.id,
          precinct_label: String(f.properties.precinct),
          outside_4a_label: isOutside4A ? 'Outside 4A' : '',
        },
      };
    }),
  };
}

export default function MapView({
  precinctsRaw,
  outOfWardMask,
  water,
  wardBoundary,
  transit,
  pois,
  contests,
  state,
  onSelectPrecinct,
  onSelectParcel,
  onMapReady,
}: MapViewProps) {
  const mapRef = useRef<maplibregl.Map | null>(null);
  const mapLoadedRef = useRef(false);
  const containerRef = useRef<HTMLDivElement>(null);
  const handlersRef = useRef<{ onError: (e: any) => void } | null>(null);
  const popupRef = useRef<maplibregl.Popup | null>(null);

  // Live refs — click handler is registered once but must see current state/callbacks.
  const stateRef = useRef(state);
  stateRef.current = state;
  const callbacksRef = useRef({ onSelectPrecinct, onSelectParcel });
  callbacksRef.current = { onSelectPrecinct, onSelectParcel };

  const activeContest = contests.find((c) => c.id === state.activeContestId) ?? contests[0];

  useEffect(() => {
    if (!containerRef.current || mapRef.current) return;

    const era = contestGeometryEra(activeContest);
    const pg = buildPrecinctGeoJSON(precinctsRaw, activeContest, era);
    const waterFC = {
      type: 'FeatureCollection',
      features: water && water.geometry ? [water] : [],
    };

    const sources: any = {
      'basemap': { type: 'geojson', data: waterFC },
      'lake-michigan-label': {
        type: 'geojson',
        data: {
          type: 'FeatureCollection',
          features: [{
            type: 'Feature',
            geometry: { type: 'Point', coordinates: [-87.626, 41.940] },
            properties: { label: 'Lake Michigan' },
          }],
        },
      },
      'out-of-ward': { type: 'geojson', data: outOfWardMask },
      'precincts': { type: 'geojson', data: pg, promoteId: 'ward_precinct' },
      'precincts-compare': { type: 'geojson', data: { type: 'FeatureCollection', features: [] } },
      'ward-boundary': { type: 'geojson', data: wardBoundary },
      'permits': { type: 'geojson', data: { type: 'FeatureCollection', features: [] } },
      'transit': { type: 'geojson', data: transit },
      'w44-parcels': { type: 'vector', url: 'pmtiles://./tiles/w44-parcels.pmtiles' },
      'w44-streets': { type: 'vector', url: 'pmtiles://./tiles/w44-streets.pmtiles' },
    };
    for (const cat of Object.keys(POI_STYLE) as PoiCategory[]) {
      sources[`poi-${cat}`] = { type: 'geojson', data: poisToFC(pois[cat] || []) };
    }

    const map = new maplibregl.Map({
      container: containerRef.current,
      style: {
        version: 8,
        glyphs: './glyphs/{fontstack}/{range}.pbf',
        sources,
        layers: buildLayerStack({
          activeContest,
          precinctGeoJSON: pg,
          hasParcelLens: state.scale !== 'ward',
          parcelSubMode: state.parcelSubMode,
        }),
      },
      center: WARD_OVERVIEW.center,
      zoom: WARD_OVERVIEW.zoom,
      maxZoom: 19,
      minZoom: 10,
    });

    map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'top-right');

    // Expose live singleton state for runtime QA (no protocol re-registration).
    (window as any).__PUBLIC_LEDGER_PMTILES_REGISTERED = Boolean(
      (maplibregl as any).__pmtilesRegistered
    );

    // AbortError filter — ignore aborted tile/range cancels, log genuine errors.
    const onError = (e: any) => {
      const msg = String((e && e.error && e.error.message) || (e && e.error) || '');
      if (/AbortError|aborted|ERR_ABORTED|content-length/i.test(msg)) return;
      // eslint-disable-next-line no-console
      console.error('[map]', msg || e);
    };
    map.on('error', onError);
    handlersRef.current = { onError };

    (window as any).__PUBLIC_LEDGER_MAP = map;

    // Resize the canvas whenever the docked panel opens/closes (flex resize).
    const resizeObserver = new ResizeObserver(() => {
      if (mapRef.current) mapRef.current.resize();
    });
    resizeObserver.observe(containerRef.current);

    map.on('load', () => {
      const hatchCanvas = createHatchPattern();
      const hatchCtx = hatchCanvas.getContext('2d');
      if (hatchCtx) {
        map.addImage('hatch-45', hatchCtx.getImageData(0, 0, hatchCanvas.width, hatchCanvas.height), { pixelRatio: 2 });
      }

      // POI marker layers (7 categories) appended above the base stack
      for (const cat of Object.keys(POI_STYLE) as PoiCategory[]) {
        const st = POI_STYLE[cat];
        map.addLayer({
          id: `poi-${cat}`,
          type: 'circle',
          source: `poi-${cat}`,
          layout: { visibility: state.poiVisibility[cat] ? 'visible' : 'none' },
          paint: {
            'circle-radius': ['interpolate', ['linear'], ['zoom'], 11, st.radius * 0.6, 15, st.radius],
            'circle-color': st.color,
            'circle-stroke-width': 1.2,
            'circle-stroke-color': '#ffffff',
          },
        });
      }

      map.setFilter('precinct-lock-beacon', ['==', ['get', 'ward_precinct'], -1]);
      map.setFilter('precinct-hover-casing', ['==', ['get', 'ward_precinct'], -1]);

      // Hover pointer cursors across interactive layers.
      const hoverLayers = ['precinct-political-fill', 'parcel-fabric-fill', ...POI_LAYER_IDS];
      for (const layerId of hoverLayers) {
        map.on('mousemove', layerId, () => {
          if (map.getCanvas()) map.getCanvas().style.cursor = 'pointer';
        });
        map.on('mouseleave', layerId, () => {
          if (map.getCanvas()) map.getCanvas().style.cursor = '';
        });
      }

      // Single prioritized click handler — reads live state via stateRef.
      map.on('click', (e) => {
        const point = e.point;
        map.getCanvas().style.cursor = '';

        // Priority 1: parcel (only when past ward scale) → open lot, stop here.
        if (stateRef.current.scale !== 'ward') {
          const parcelHits = map.queryRenderedFeatures(point, { layers: ['parcel-fabric-fill'] });
          const parcel = parcelHits.find((f) => f.properties?.pin10 !== undefined);
          const pin = parcel?.properties?.pin10;
          if (pin !== undefined && pin !== null) {
            callbacksRef.current.onSelectParcel(String(pin));
            return;
          }
        }

        // Priority 2: visible POI layers → open safe DOM popup, stop here.
        const visiblePoiLayers = POI_LAYER_IDS.filter(
          (id) => map.getLayer(id) && map.getLayoutProperty(id, 'visibility') !== 'none'
        );
        if (visiblePoiLayers.length > 0) {
          const poiHits = map.queryRenderedFeatures(point, { layers: visiblePoiLayers });
          if (poiHits.length > 0) {
            const props = poiHits[0].properties ?? {};
            const name = String(props.name ?? 'Point of interest');
            const address = String(props.address ?? '');

            const container = document.createElement('div');
            container.className = 'poi-popup';
            const title = document.createElement('strong');
            title.className = 'poi-popup-name';
            title.textContent = name;
            container.appendChild(title);
            if (address) {
              const addr = document.createElement('div');
              addr.className = 'poi-popup-address';
              addr.textContent = address;
              container.appendChild(addr);
            }

            if (popupRef.current) popupRef.current.remove();
            popupRef.current = new maplibregl.Popup({ closeButton: true, closeOnClick: true })
              .setLngLat(e.lngLat)
              .setDOMContent(container)
              .addTo(map);
            return;
          }
        }

        // Priority 3: precinct selection.
        const precinctHits = map.queryRenderedFeatures(point, { layers: ['precinct-political-fill'] });
        const wp = precinctHits[0]?.properties?.ward_precinct;
        if (wp !== undefined && wp !== null) {
          callbacksRef.current.onSelectPrecinct(Number(wp));
        }
      });

      mapLoadedRef.current = true;
      onMapReady?.(map);
    });

    mapRef.current = map;

    return () => {
      resizeObserver.disconnect();
      if (popupRef.current) {
        popupRef.current.remove();
        popupRef.current = null;
      }
      const h = handlersRef.current;
      if (h) map.off('error', h.onError);
      handlersRef.current = null;
      mapLoadedRef.current = false;
      map.remove();
      mapRef.current = null;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []); // init once

  // Recolor precincts when active contest changes
  useEffect(() => {
    const map = mapRef.current;
    if (!map || (!mapLoadedRef.current && !map.isStyleLoaded())) return;
    const era = contestGeometryEra(activeContest);
    const pg = buildPrecinctGeoJSON(precinctsRaw, activeContest, era);
    (map.getSource('precincts') as maplibregl.GeoJSONSource | undefined)?.setData(pg);
  }, [activeContest, precinctsRaw]);

  // POI visibility + lock filters + parcel visibility (no camera).
  useEffect(() => {
    const map = mapRef.current;
    if (!map) return;
    const apply = () => {
      for (const cat of Object.keys(POI_STYLE) as PoiCategory[]) {
        if (map.getLayer(`poi-${cat}`)) {
          map.setLayoutProperty(`poi-${cat}`, 'visibility',
            state.poiVisibility[cat] ? 'visible' : 'none');
        }
      }
      const lockId = state.lockedPrecinctId ? Number(state.lockedPrecinctId) : -1;
      if (map.getLayer('precinct-lock-beacon')) {
        map.setFilter('precinct-lock-beacon', ['==', ['get', 'ward_precinct'], lockId]);
      }
      if (map.getLayer('precinct-political-fill')) {
        if (state.lockedPrecinctId) {
          map.setPaintProperty('precinct-political-fill', 'fill-opacity',
            ['case', ['==', ['get', 'ward_precinct'], lockId], 0.82, 0.4]);
        } else {
          map.setPaintProperty('precinct-political-fill', 'fill-opacity', 0.82);
        }
      }
      const showParcels = state.scale !== 'ward';
      const lockFilter: any = state.lockedPrecinctId
        ? ['==', ['get', 'ward_precinct'], lockId]
        : null;
      for (const id of ['parcel-fabric-fill', 'parcel-edge-hairline']) {
        if (map.getLayer(id)) {
          map.setLayoutProperty(id, 'visibility', showParcels ? 'visible' : 'none');
          map.setFilter(id, lockFilter);
        }
      }
      if (map.getLayer('parcel-fabric-fill')) {
        map.setPaintProperty('parcel-fabric-fill', 'fill-color',
          parcelFillColorExpression(state.parcelSubMode));
      }
    };
    if (mapLoadedRef.current || map.isStyleLoaded()) {
      apply();
      return;
    }
    map.once('load', apply);
    return () => {
      map.off('load', apply);
    };
  }, [state, activeContest, precinctsRaw]);

  // ── Camera transitions: keyed ONLY on lock/contest/precinct geometry. ──
  // Runs fitBounds only when the locked precinct changes, and restores the
  // Ward 44 overview when unlocking (never on parcel click or POI toggle).
  const prevLockedRef = useRef<string | null>(null);
  useEffect(() => {
    const map = mapRef.current;
    if (!map) return;
    const lockedId = state.lockedPrecinctId;
    const prevLocked = prevLockedRef.current;

    if (lockedId === prevLocked) return;

    let cancelled = false;
    const commitCamera = () => {
      if (cancelled || mapRef.current !== map) return;
      if (stateRef.current.lockedPrecinctId !== lockedId) return;
      if (!lockedId) {
        prevLockedRef.current = null;
        map.resize();
        map.easeTo({ center: WARD_OVERVIEW.center, zoom: WARD_OVERVIEW.zoom, duration: 500 });
        return;
      }
      const feat = precinctsRaw.features.find(
        (f: any) => String(f.properties.ward_precinct) === String(lockedId)
      );
      if (!feat) return;
      const geom = geometryForEra(feat, contestGeometryEra(activeContest));
      const b = new maplibregl.LngLatBounds();
      const walk = (coords: any) => {
        if (typeof coords[0] === 'number') b.extend(coords as [number, number]);
        else coords.forEach(walk);
      };
      walk(geom.coordinates);
      const el = containerRef.current;
      const w = el ? el.clientWidth : 1024;
      const h = el ? el.clientHeight : 768;
      const padding = w <= 768
        ? {
            top: 20,
            right: 16,
            bottom: Math.min(Math.round(h * 0.45) + 12, Math.max(20, h - 160)),
            left: 16,
          }
        : 60;
      prevLockedRef.current = lockedId;
      map.resize();
      map.fitBounds(b, { padding, maxZoom: 15.2, duration: 400 });
    };

    if (mapLoadedRef.current) {
      commitCamera();
      return;
    }
    map.once('load', commitCamera);
    return () => {
      cancelled = true;
      map.off('load', commitCamera);
    };
  }, [state.lockedPrecinctId, activeContest, precinctsRaw]);

  return <div ref={containerRef} className="map-container" />;
}
