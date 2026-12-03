import React, { useEffect, useState } from 'react';

interface DossierBundle {
  overview: any;
  zoning: any;
  intermediary: any;
  mapCatalog: any;
}

export default function DossierPage({
  onViewPrecinct,
}: {
  onViewPrecinct: (precinctId: string) => void;
}) {
  const [data, setData] = useState<DossierBundle | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const [overview, zoning, intermediary, mapCatalog] = await Promise.all([
          fetch('./data/dossier/dossier-overview.json').then((r) => r.json()),
          fetch('./data/dossier/zoning-context.json').then((r) => r.json()),
          fetch('./data/dossier/intermediary-citations.json').then((r) => r.json()),
          fetch('./data/dossier/map-catalog.json').then((r) => r.json()),
        ]);
        if (!cancelled) {
          setData({ overview, zoning, intermediary, mapCatalog });
          setLoading(false);
        }
      } catch (e) {
        if (!cancelled) {
          setError('Dossier bundle unavailable.');
          setLoading(false);
        }
      }
    })();
    return () => { cancelled = true; };
  }, []);

  if (loading) return <div className="dossier-page dossier-state">Loading dossier…</div>;
  if (error) return <div className="dossier-page dossier-state" role="alert">{error}</div>;
  if (!data) return null;

  const { overview, zoning, intermediary, mapCatalog } = data;
  const committees = intermediary.committees ?? {};
  const entities = intermediary.entities ?? [];

  return (
    <div className="dossier-page" aria-label="Focused dossier">
      <section className="dp-section">
        <h2 className="dp-title">Layer A/B vs Layer C</h2>
        <div className="dp-card">
          <div className="dp-row">
            <span className="dp-label">Layer A / B</span>
            <span>{overview.layer_ab?.definition}</span>
          </div>
          <div className="dp-row">
            <span className="dp-label">Layer C</span>
            <span>{overview.layer_c?.definition}</span>
          </div>
        </div>
      </section>

      <section className="dp-section">
        <h2 className="dp-title">Zoning Regimes</h2>
        <div className="dp-card">
          <div className="dp-hertz">
            {Object.entries(zoning.hertz_crosswalk ?? {}).map(([yr, rule]) => (
              <div key={yr} className="dp-hertz-row">
                <span className="dp-hertz-year">{yr}</span>
                <span>{rule as string}</span>
              </div>
            ))}
          </div>
          <div className="dp-row">
            <span className="dp-label">VP1 appreciation</span>
            <span className="tabular-nums">+{zoning.vp1_appreciation?.pct}% ({zoning.vp1_appreciation?.window})</span>
          </div>
          <div className="dp-row">
            <span className="dp-label">T-180 TIF</span>
            <span className="tabular-nums">
              {zoning.t180_tif?.members?.toLocaleString('en-US')} member / {zoning.t180_tif?.majority?.toLocaleString('en-US')} majority of {zoning.t180_tif?.ward44_pins?.toLocaleString('en-US')} PINs
              <span className="caveat-flag"> DECLARED-GAP</span> (PDF pins)
            </span>
          </div>
          <div className="dp-row">
            <span className="dp-label">CA 6 / CA 7</span>
            <span>{zoning.community_area_vintage_separation?.note}</span>
          </div>
        </div>
      </section>

      <section className="dp-section">
        <h2 className="dp-title">Public Filings &amp; Intermediaries</h2>
        <div className="dp-card">
          <div className="dp-row"><span className="dp-label">R-B3</span><span>{intermediary.r_b3?.rule}</span></div>
          <div className="dp-committees">
            {Object.entries(committees).map(([id, c]: [string, any]) => (
              <div key={id} className="dp-committee">
                <div className="dp-committee-head">
                  <span className="dp-committee-id">{id}</span>
                  <span className="dp-committee-name">{c.name}</span>
                </div>
                <div className="dp-committee-meta">
                  {c.filing_receipts_total_usd !== undefined && (
                    <span className="tabular-nums">${c.filing_receipts_total_usd.toLocaleString('en-US')}</span>
                  )}
                  {c.window && (<span>{c.window[0]} → {c.window[1]}</span>)}
                  <span className="status-badge status-official">{c.tag}</span>
                </div>
                {c.note && <div className="dp-committee-note">{c.note}</div>}
              </div>
            ))}
          </div>
          <div className="dp-entities">
            {entities.map((e: any) => (
              <div key={e.entity_name_as_filed} className="dp-entity">
                <span className="dp-entity-name">{e.entity_name_as_filed}</span>
                <span className={`dp-entity-status ${e.status === 'ABSENT-DECLARED' ? 'absent' : 'present'}`}>
                  {e.status} · {e.hits} hits
                </span>
              </div>
            ))}
          </div>
          <div className="dp-row">
            <span className="dp-label">38699 / 17150 / JBJ / BJB</span>
            <span>Three-way committee separation; JBJ Properties ABSENT-DECLARED distinct from BJB Properties, Inc.</span>
          </div>
          <div className="dp-counsel">
            {intermediary.t2_counsel_review?.label}
          </div>
        </div>
      </section>

      <section className="dp-section">
        <h2 className="dp-title">Map Archive ({mapCatalog.map_count})</h2>
        <div className="dp-catalog-meta">
          {mapCatalog.repository_count} repositories · {mapCatalog.scope_count} scopes
        </div>
        <div className="dp-maps">
          {mapCatalog.maps?.map((m: any) => (
            <div key={m.map_id} className="dp-map">
              <div className="dp-map-title">{m.title}</div>
              <div className="dp-map-meta">
                <span>{m.year_or_span}</span>
                <span>{m.repository}</span>
                <span className="status-badge status-official">{m.provenance_tier}</span>
              </div>
            </div>
          ))}
        </div>
      </section>

      <section className="dp-section">
        <h2 className="dp-title">Jump to Precinct</h2>
        <div className="dp-precinct-jumps">
          {Array.from({ length: 21 }, (_, i) => `44${String(i + 1).padStart(3, '0')}`).map((p) => (
            <button key={p} className="dp-jump-btn" onClick={() => onViewPrecinct(p)}>
              View Precinct {p.slice(2)} on Map →
            </button>
          ))}
        </div>
      </section>

      <div className="dp-subculture">
        Subculture anchors: ABSENT-DECLARED — not ingested.
      </div>
    </div>
  );
}
