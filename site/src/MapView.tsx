import React, { useEffect, useRef, useCallback } from 'react';
import maplibregl from 'maplibre-gl';
import { Protocol } from 'pmtiles';
import { buildLayerStack, createHatchPattern } from './layers';
import { getTokens, contestColor, buildRugLookup, contestGeometryEra } from './tokens';
import type { ContestSpec, PublicLedgerAppState } from './types';

interface MapViewProps {
  precinctsRaw: any;
  wardBoundary: any;
  permits: any;
  transit: any;
  contests: ContestSpec[];
  state: PublicLedgerAppState;
  onStateChange: (s: Partial<PublicLedgerAppState>) => void;
  onMapReady: (map: maplibregl.Map) => void;
}

function buildPrecinctGeoJSON(
  raw: any,
  contest: ContestSpec,
  era: 'M1' | 'M2'
): any {
  const lookup = buildRugLookup(contest);
  const excluded = new Set(
    (contest.excludedPrecincts ?? []).map((e) => e.wardPrecinct)
  );
  return {
    type: 'FeatureCollection',
    features: raw.features.map((f: any) => {
      const wp = f.properties.ward_precinct;
      const geom = era === 'M2'
        ? (f.properties.geom_2026 ?? f.geometry)
        : (f.properties.geom_2023_24 ?? f.geometry);
      const value = lookup.get(wp) ?? null;
      const leader = contest.leaderColumn
        ? f.properties[contest.leaderColumn]
        : null;
      const fillColor = excluded.has(wp)
        ? getTokens().status.outside4AFill
        : contestColor(contest, value, leader);
      return {
        type: 'Feature',
        id: wp,
        geometry: geom.type === 'Polygon' ? geom : f.geometry,
        properties: {
          ...f.properties,
          fill_color: fillColor,
          rug_value: value,
          leader: leader,
          contest_id: contest.id,
          is_excluded: excluded.has(wp) ? 1 : 0,
        },
      };
    }),
  };
}

function buildOutOfWard(wardBoundary: any): any {
  const ring = wardBoundary.geometry.coordinates[0];
  // Large outer rectangle
  const minLon = -87.75, maxLon = -87.55, minLat = 41.88, maxLat = 42.0;
  return {
    type: 'FeatureCollection',
    features: [
      {
        type: 'Feature',
        geometry: {
          type: 'Polygon',
          coordinates: [
            [
              [minLon, minLat],
              [maxLon, minLat],
              [maxLon, maxLat],
              [minLon, maxLat],
              [minLon, minLat],
            ],
            ring,
          ],
        },
        properties: {},
      },
    ],
  };
}

function buildWater(): any {
  return {
    type: 'FeatureCollection',
    features: [
      {
        type: 'Feature',
        geometry: {
          type: 'Polygon',
          coordinates: [
            [
              [-87.56, 41.88],
              [-87.50, 41.88],
              [-87.50, 42.00],
              [-87.56, 42.00],
              [-87.56, 41.88],
            ],
          ],
        },
        properties: { name: 'Lake Michigan' },
      },
    ],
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

  const updateSources = useCallback(
    (map: maplibregl.Map) => {
      const era = contestGeometryEra(activeContest);
      const pg = buildPrecinctGeoJSON(precinctsRaw, activeContest, era);
      (map.getSource('precincts') as maplibregl.GeoJSONSource)?.setData(pg);

      // Update permit filter
      const pf = filterPermits(
        permits,
        state.scrubberYear,
        state.scrubberWindow,
        state.showExpressPermits
      );
      (map.getSource('permits') as maplibregl.GeoJSONSource)?.setData(pf);

      // Update hover/lock filters
      const hoverId = state.hoveredPrecinctId ?? -1;
      const lockId = state.lockedPrecinctId ?? -1;
      map.setFilter('precinct-hover-casing', ['==', ['get', 'ward_precinct'], hoverId]);
      map.setFilter('precinct-hover-inner', ['==', ['get', 'ward_precinct'], hoverId]);
      map.setFilter('precinct-lock-beacon', ['==', ['get', 'ward_precinct'], lockId]);

      // Dim non-locked when locked
      if (state.lockedPrecinctId !== null) {
        map.setPaintProperty('precinct-political-fill', 'fill-opacity',
          state.zoomMode === 'parcel_xray'
            ? ['interpolate', ['linear'], ['zoom'], 14.5, 0.45, 15.5, 0.16]
            : 0.45
        );
      } else {
        map.setPaintProperty('precinct-political-fill', 'fill-opacity',
          state.zoomMode === 'parcel_xray' || state.activeContextLensId === 'parcel_fabric'
            ? ['interpolate', ['linear'], ['zoom'], 14.5, 0.82, 15.5, 0.16]
            : 0.82
        );
      }

      // Update parcel hatch visibility
      map.setFilter('parcel-unknown-hatch', ['==', ['get', 'unit_band'], 'UNKNOWN']);

      // Update lens visibility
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
    [activeContest, state, permits, precinctsRaw]
  );

  useEffect(() => {
    if (!containerRef.current || mapRef.current) return;

    // Register PMTiles protocol
    const protocol = new Protocol();
    maplibregl.addProtocol('pmtiles', protocol.tile);

    const t = getTokens();
    const era = contestGeometryEra(activeContest);
    const pg = buildPrecinctGeoJSON(precinctsRaw, activeContest, era);

    const map = new maplibregl.Map({
      container: containerRef.current,
      style: {
        version: 8,
        glyphs: 'https://fonts.openmaptiles.org/{fontstack}/{range}.pbf',
        sources: {
          'basemap': { type: 'geojson', data: buildWater() },
          'out-of-ward': { type: 'geojson', data: buildOutOfWard(wardBoundary) },
          'precincts': { type: 'geojson', data: pg, promoteId: 'ward_precinct' },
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

    map.on('load', () => {
      // Add hatch pattern
      const hatchCanvas = createHatchPattern();
      map.addImage('hatch-45', hatchCanvas as any, { pixelRatio: 2 });

      // Mouse interactions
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
          onStateChange({
            lockedPrecinctId: state.lockedPrecinctId === wp ? null : wp,
          });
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
