import React from 'react';

export interface StreetLifePrecinct {
  '311_2019_2026': {
    total: number;
    by_bucket: Record<string, number>;
    by_type: Record<string, number>;
    by_year: Record<string, number>;
  };
  crime_2001_2026: {
    total: number;
    violent: number;
    property: number;
    top_types: Array<[string, number]>;
  };
  crime_2019_2026: { total: number; violent: number; property: number };
  caveats: Array<{ flag: string; note: string }>;
  vintage_notes: string[];
}

export interface StreetLifeDoc {
  ward: number;
  precincts: Record<string, StreetLifePrecinct>;
  unmatched_out_of_ward_polygon_count: Record<string, number>;
}

const BUCKET_LABELS: Record<string, string> = {
  street_paving_potholes: 'Street paving / potholes',
  street_lights_signals: 'Street lights / signals',
  trees_landscaping_forestry: 'Trees / landscaping',
  sanitation_rodents_alleys: 'Sanitation / rodents / alleys',
  sidewalks_curbs_viaducts: 'Sidewalks / curbs / viaducts',
  water_sewer_drainage: 'Water / sewer / drainage',
  building_housing_complaints: 'Building / housing complaints',
  other_city_services: 'Other city services',
};

const REPAIR_BUCKETS = [
  'street_paving_potholes',
  'street_lights_signals',
  'trees_landscaping_forestry',
  'sidewalks_curbs_viaducts',
  'water_sewer_drainage',
];

function Bar({ label, value, max }: { label: string; value: number; max: number }) {
  const pct = max > 0 ? Math.max(2, (value / max) * 100) : 0;
  return (
    <div className="sl-bar-row">
      <span className="sl-bar-label">{label}</span>
      <span className="sl-bar-track">
        <span className="sl-bar-fill" style={{ width: `${pct}%` }} />
      </span>
      <span className="sl-bar-value tabular-nums">{value.toLocaleString('en-US')}</span>
    </div>
  );
}

export default function StreetLifePanel({
  precinctId,
  doc,
  loading,
  error,
  onRetry,
  onBack,
}: {
  precinctId: string;
  doc: StreetLifeDoc | null;
  loading: boolean;
  error: string | null;
  onRetry: () => void;
  onBack: () => void;
}) {
  return (
    <aside className="street-life-panel" aria-label={`Precinct ${precinctId} street life`}>
      <div className="slp-header">
        <button className="slp-back" onClick={onBack}>
          ← Back to Ward 44
        </button>
        <h2 className="slp-title">Precinct {precinctId.slice(2)}</h2>
      </div>

      {loading && <div className="slp-state">Loading street life…</div>}
      {error && (
        <div className="slp-state slp-error" role="alert">
          {error}
          <button className="slp-retry" onClick={onRetry}>
            Retry
          </button>
        </div>
      )}

      {!loading && !error && doc && (() => {
        const rec = doc.precincts[precinctId];
        if (!rec) {
          return (
            <div className="slp-state slp-unavailable" role="status">
              Street-life data unavailable for precinct {precinctId.slice(2)}.
            </div>
          );
        }
        const buckets = rec['311_2019_2026'].by_bucket;
        const repairMax = Math.max(1, ...REPAIR_BUCKETS.map((b) => buckets[b] ?? 0));
        const years = Object.keys(rec['311_2019_2026'].by_year).sort();
        const yearMax = Math.max(1, ...years.map((y) => rec['311_2019_2026'].by_year[y]));
        return (
          <div className="slp-body">
            {rec.caveats.length > 0 && (
              <section className="slp-section slp-caveats">
                <h3 className="slp-section-title">Caveats</h3>
                {rec.caveats.map((c) => (
                  <div key={c.flag} className="slp-caveat">
                    <span className="caveat-flag">{c.flag}</span> {c.note}
                  </div>
                ))}
              </section>
            )}

            <section className="slp-section">
              <h3 className="slp-section-title">
                311 Requests 2019–2026
                <span className="slp-total tabular-nums">
                  {rec['311_2019_2026'].total.toLocaleString('en-US')} total
                </span>
              </h3>
              <div className="sl-bars">
                {REPAIR_BUCKETS.map((b) => (
                  <Bar key={b} label={BUCKET_LABELS[b] ?? b} value={buckets[b] ?? 0} max={repairMax} />
                ))}
              </div>
              {years.length > 0 && (
                <div className="sl-years" aria-label="311 by year">
                  {years.map((y) => (
                    <span key={y} className="sl-year">
                      <span className="sl-year-col">
                        <span
                          className="sl-year-bar"
                          style={{ height: `${Math.max(4, (rec['311_2019_2026'].by_year[y] / yearMax) * 40)}px` }}
                        />
                      </span>
                      <span className="sl-year-label">{y.slice(2)}</span>
                    </span>
                  ))}
                </div>
              )}
            </section>

            <section className="slp-section">
              <h3 className="slp-section-title">Crime 2001–2026</h3>
              <div className="slp-crime-grid">
                <div className="slp-crime-cell">
                  <span className="slp-crime-val tabular-nums">{rec.crime_2001_2026.total.toLocaleString('en-US')}</span>
                  <span className="slp-crime-label">total</span>
                </div>
                <div className="slp-crime-cell">
                  <span className="slp-crime-val tabular-nums">{rec.crime_2001_2026.violent.toLocaleString('en-US')}</span>
                  <span className="slp-crime-label">violent</span>
                </div>
                <div className="slp-crime-cell">
                  <span className="slp-crime-val tabular-nums">{rec.crime_2001_2026.property.toLocaleString('en-US')}</span>
                  <span className="slp-crime-label">property</span>
                </div>
              </div>
              <div className="slp-crime-types">
                {rec.crime_2001_2026.top_types.slice(0, 6).map(([t, n]) => (
                  <span key={t} className="slp-crime-type">
                    <span>{t.toLowerCase()}</span>
                    <span className="tabular-nums">{n.toLocaleString('en-US')}</span>
                  </span>
                ))}
              </div>
            </section>

            <section className="slp-section">
              <h3 className="slp-section-title">Crime 2019–2026</h3>
              <div className="slp-crime-grid">
                <div className="slp-crime-cell">
                  <span className="slp-crime-val tabular-nums">{rec.crime_2019_2026.total.toLocaleString('en-US')}</span>
                  <span className="slp-crime-label">total</span>
                </div>
                <div className="slp-crime-cell">
                  <span className="slp-crime-val tabular-nums">{rec.crime_2019_2026.violent.toLocaleString('en-US')}</span>
                  <span className="slp-crime-label">violent</span>
                </div>
                <div className="slp-crime-cell">
                  <span className="slp-crime-val tabular-nums">{rec.crime_2019_2026.property.toLocaleString('en-US')}</span>
                  <span className="slp-crime-label">property</span>
                </div>
              </div>
            </section>

            <section className="slp-section slp-vintage">
              {rec.vintage_notes.map((n, i) => (
                <div key={i} className="slp-vintage-note">{n}</div>
              ))}
            </section>
          </div>
        );
      })()}
    </aside>
  );
}
