import React, { useEffect, useRef, useCallback } from 'react';
import maplibregl from 'maplibre-gl';
import { Protocol } from 'pmtiles';
import { buildLayerStack, createHatchPattern, parcelFillColorExpression } from './layers';
import { getTokens, contestColor, contestGeometryEra, clipGeometryAtLongitude } from './tokens';
import type { ContestSpec, PublicLedgerAppState } from './types';

interface MapViewProps {
  precinctsRaw: any;
  outOfWardMask: any;
  water: any;
  wardBoundary: any;
  permits: any;
  transit: any;
  contests: ContestSpec[];
  state: PublicLedgerAppState;
  onStateChange: (
    s:
      | Partial<PublicLedgerAppState>
      | ((prev: PublicLedgerAppState) => Partial<PublicLedgerAppState>)
  ) => void;
  onMapReady: (map: maplibregl.Map) => void;
}

function geometryForEra(f: any, era: 'M1' | 'M2'): any {
  const geom = era === 'M2'
    ? (f.properties.geom_2026 ?? f.geometry)
    : (f.properties.geom_2023_24 ?? f.geometry);
  return geom.type === 'Polygon' ? geom : f.geometry;
}

function precinctLabel(f: any, contest: ContestSpec): string {
  const num = String(f.properties.precinct);
  const caveats = contest.caveatPrecincts ?? [];
  const wp = f.properties.ward_precinct;
  const flags = new Set(caveats.filter((c) => c.wardPrecinct === wp).map((c) => c.flag));
  const marks: string[] = [];
  if (flags.has('recut_2025')) marks.push('†');
  if (flags.has('reg_ballots_anomaly') || flags.has('ballots_gt_registered_2024ge')) marks.push('‡');
  return marks.length ? `${num}${marks.join('')}` : num;
}

function buildPrecinctGeoJSON(
  raw: any,
  contest: ContestSpec,
  era: 'M1' | 'M2'
): any {
  const excluded = new Set(
    (contest.excludedPrecincts ?? []).map((e) => e.wardPrecinct)
  );
  return {
    type: 'FeatureCollection',
    features: raw.features.map((f: any) => {
      const wp = f.properties.ward_precinct;
      const geom = geometryForEra(f, era);
      const raw_value = f.properties[contest.column];
      const value = raw_value === undefined || raw_value === null ? null : Number(raw_value);
      const leader = contest.leaderColumn
        ? f.properties[contest.leaderColumn]
        : null;
      const fillColor = excluded.has(wp)
        ? getTokens().status.outside4AFill
        : contestColor(contest, value, leader);
      const isOutside4A = contest.id === 'schoolboard_4a' && excluded.has(wp);
      return {
        type: 'Feature',
        id: wp,
        geometry: geom,
        properties: {
          ...f.properties,
          fill_color: fillColor,
          rug_value: value,
          leader: leader,
          contest_id: contest.id,
          is_excluded: excluded.has(wp) ? 1 : 0,
          precinct_label: precinctLabel(f, contest),
          outside_4a_label: isOutside4A ? 'Outside 4A' : '',
        },
      };
    }),
  };
}

function buildCompareGeoJSON(
  raw: any,
  contest: ContestSpec,
  era: 'M1' | 'M2',
  curtainLon: number
): any {
  const excluded = new Set(
    (contest.excludedPrecincts ?? []).map((e) => e.wardPrecinct)
  );
  return {
    type: 'FeatureCollection',
    features: raw.features
      .map((f: any) => {
        const wp = f.properties.ward_precinct;
        const geom = clipGeometryAtLongitude(geometryForEra(f, era), curtainLon, false);
        if (!geom) return null;
        const raw_value = f.properties[contest.column];
        const value = raw_value === undefined || raw_value === null ? null : Number(raw_value);
        const leader = contest.leaderColumn ? f.properties[contest.leaderColumn] : null;
        const fillColor = excluded.has(wp)
          ? getTokens().status.outside4AFill
          : contestColor(contest, value, leader);
        return {
          type: 'Feature',
          id: wp,
          geometry: geom,
          properties: {
            ...f.properties,
            fill_color: fillColor,
            contest_id: contest.id,
            is_excluded: excluded.has(wp) ? 1 : 0,
          },
        };
      })
      .filter(Boolean),
  };
}

function filterPermits(
  permits: any,
  year: number,
  window: '1y' | '3y' | 'cumulative',
  showExpress: boolean
): any {
  const minYear =
    window === '1y' ? year :
    window === '3y' ? year - 2 :
    2010;
  return {
    type: 'FeatureCollection',
    features: permits.features
      .filter((f: any) => {
        const y = f.properties.y;
        if (y < minYear || y > year) return false;
        if (!showExpress && f.properties.c === 'express_easy') return false;
        return true;
      })
      .map((f: any) => ({
        ...f,
        properties: { ...f.properties, visible: true },
      })),
  };
}

export default function MapView({
  precinctsRaw,
  outOfWardMask,
  water,
  wardBoundary,
  permits,
  transit,
  contests,
  state,
  onStateChange,
  onMapReady,
}: MapViewProps) {
  const mapRef = useRef<maplibregl.Map | null>(null);
  const containerRef = useRef<HTMLDivElement>(null);

  const activeContest = contests.find((c) => c.id === state.activeContestId)!;
  const compareContest = contests.find((c) => c.id === state.compareContestId) ?? null;

  const waterFC = useCallback(() => ({
    type: 'FeatureCollection',
    features: water && water.geometry ? [water] : [],
  }), [water]);

  const lakeLabelFC = () => ({
    type: 'FeatureCollection',
    features: [{
      type: 'Feature',
      geometry: { type: 'Point', coordinates: [-87.626, 41.940] },
      properties: { label: 'Lake Michigan' },
    }],
  });

  const updateSources = useCallback(
    (map: maplibregl.Map) => {
      const era = contestGeometryEra(activeContest);
      const pg = buildPrecinctGeoJSON(precinctsRaw, activeContest, era);
      (map.getSource('precincts') as maplibregl.GeoJSONSource)?.setData(pg);
      (map.getSource('basemap') as maplibregl.GeoJSONSource)?.setData(waterFC() as any);

      // Split-Compare second source clipped at curtain longitude
      if (state.compareContestId && compareContest) {
        const cmpEra = contestGeometryEra(compareContest);
        const lon = curtainLongitude(pg, state.splitPosition);
        const cg = buildCompareGeoJSON(precinctsRaw, compareContest, cmpEra, lon);
        (map.getSource('precincts-compare') as maplibregl.GeoJSONSource)?.setData(cg);
      } else {
        (map.getSource('precincts-compare') as maplibregl.GeoJSONSource)?.setData({
          type: 'FeatureCollection', features: [],
        });
      }

      const pf = filterPermits(
        permits,
        state.scrubberYear,
        state.scrubberWindow,
        state.showExpressPermits
      );
      (map.getSource('permits') as maplibregl.GeoJSONSource)?.setData(pf);

      const hoverId = state.hoveredPrecinctId ?? -1;
      const lockId = state.lockedPrecinctId ?? -1;
      map.setFilter('precinct-hover-casing', ['==', ['get', 'ward_precinct'], hoverId]);
      map.setFilter('precinct-hover-inner', ['==', ['get', 'ward_precinct'], hoverId]);
      map.setFilter('precinct-lock-beacon', ['==', ['get', 'ward_precinct'], lockId]);

      // Selective lock dim: locked stays 0.82, others dim to 0.45
      if (state.lockedPrecinctId !== null) {
        map.setPaintProperty('precinct-political-fill', 'fill-opacity',
          ['case', ['==', ['get', 'ward_precinct'], lockId], 0.82, 0.45]
        );
      } else {
        map.setPaintProperty('precinct-political-fill', 'fill-opacity',
          state.zoomMode === 'parcel_xray' || state.activeContextLensId === 'parcel_fabric'
            ? ['interpolate', ['linear'], ['zoom'], 14.5, 0.82, 15.5, 0.16]
            : 0.82
        );
      }

      // parcelSubMode toggle: re-apply fill-color + hatch filter + visibility
      map.setPaintProperty('parcel-fabric-fill', 'fill-color',
        parcelFillColorExpression(state.parcelSubMode));
      map.setFilter('parcel-unknown-hatch', ['==', ['get', 'unit_band'], 'UNKNOWN']);

      const showPermits = state.activeContextLensId === 'permits';
      const showParcels =
        state.activeContextLensId === 'parcel_fabric' ||
        state.zoomMode === 'parcel_xray';
      for (const id of ['permits-demolition', 'permits-new-construction', 'permits-renovation', 'permits-express-easy']) {
        map.setLayoutProperty(id, 'visibility', showPermits ? 'visible' : 'none');
      }
      for (const id of ['parcel-fabric-fill', 'parcel-edge-hairline']) {
        map.setLayoutProperty(id, 'visibility', showParcels ? 'visible' : 'none');
      }
      map.setLayoutProperty('parcel-unknown-hatch', 'visibility',
        showParcels && state.parcelSubMode === 'unit_band' ? 'visible' : 'none'
      );
    },
    [activeContest, compareContest, state, permits, precinctsRaw, waterFC]
  );

  useEffect(() => {
    if (!containerRef.current || mapRef.current) return;

    const protocol = new Protocol();
    maplibregl.addProtocol('pmtiles', protocol.tile);

    const era = contestGeometryEra(activeContest);
    const pg = buildPrecinctGeoJSON(precinctsRaw, activeContest, era);

    const map = new maplibregl.Map({
      container: containerRef.current,
      style: {
        version: 8,
        glyphs: './glyphs/{fontstack}/{range}.pbf',
        sources: {
          'basemap': { type: 'geojson', data: waterFC() as any },
          'lake-michigan-label': { type: 'geojson', data: lakeLabelFC() as any },
          'out-of-ward': { type: 'geojson', data: outOfWardMask },
          'precincts': { type: 'geojson', data: pg, promoteId: 'ward_precinct' },
          'precincts-compare': { type: 'geojson', data: { type: 'FeatureCollection', features: [] } },
          'ward-boundary': { type: 'geojson', data: wardBoundary },
          'permits': { type: 'geojson', data: filterPermits(permits, state.scrubberYear, state.scrubberWindow, state.showExpressPermits) },
          'transit': { type: 'geojson', data: transit },
          'w44-parcels': {
            type: 'vector',
            url: 'pmtiles://./tiles/w44-parcels.pmtiles',
          },
          'w44-streets': {
            type: 'vector',
            url: 'pmtiles://./tiles/w44-streets.pmtiles',
          },
        },
        layers: buildLayerStack({
          activeContest,
          precinctGeoJSON: pg,
          hasParcelLens: state.activeContextLensId === 'parcel_fabric' || state.zoomMode === 'parcel_xray',
          parcelSubMode: state.parcelSubMode,
        }),
      },
      center: [-87.6484, 41.9437],
      zoom: 12.5,
      maxZoom: 19,
      minZoom: 10,
    });

    map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'top-right');

    (window as any).__PUBLIC_LEDGER_MAP = map;

    map.on('load', () => {
      const hatchCanvas = createHatchPattern();
      const hatchCtx = hatchCanvas.getContext('2d');
      if (!hatchCtx) throw new Error('2D context unavailable for hatch-45');
      const hatchImageData = hatchCtx.getImageData(0, 0, hatchCanvas.width, hatchCanvas.height);
      map.addImage('hatch-45', hatchImageData, { pixelRatio: 2 });

      // Cold-load source sync ensures correct None-lens visibility regardless of init state
      updateSources(map);

      map.on('mousemove', 'precinct-political-fill', (e) => {
        if (e.features?.length) {
          const wp = e.features[0].properties.ward_precinct;
          onStateChange({ hoveredPrecinctId: wp });
          map.getCanvas().style.cursor = 'pointer';
        }
      });
      map.on('mouseleave', 'precinct-political-fill', () => {
        onStateChange({ hoveredPrecinctId: null });
        map.getCanvas().style.cursor = '';
      });
      map.on('click', 'precinct-political-fill', (e) => {
        if (e.features?.length) {
          const wp = e.features[0].properties.ward_precinct;
          onStateChange((prev) => ({
            lockedPrecinctId: prev.lockedPrecinctId === wp ? null : wp,
          }));
        }
      });

      onMapReady(map);
    });

    mapRef.current = map;

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []); // init once

  // Update on state/contest changes
  useEffect(() => {
    if (mapRef.current && mapRef.current.isStyleLoaded()) {
      updateSources(mapRef.current);
    }
  }, [updateSources]);

  return <div ref={containerRef} className="map-container" />;
}

// Curtain longitude from a FeatureCollection fraction (0..1 across ward bbox)
function curtainLongitude(fc: any, fraction: number): number {
  let minx = Infinity, maxx = -Infinity;
  for (const f of fc.features) {
    const g = f.geometry;
    const polys = g.type === 'Polygon' ? [g.coordinates] : g.coordinates;
    for (const poly of polys) {
      for (const [x] of poly[0]) {
        if (x < minx) minx = x;
        if (x > maxx) maxx = x;
      }
    }
  }
  if (!isFinite(minx)) return -87.6484;
  return minx + (maxx - minx) * fraction;
}
