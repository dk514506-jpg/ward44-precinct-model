# S6 SCOUT — Ward 44 institutions (civil-society directory)

Scout mode: **READ-ONLY. Nothing downloaded.** Probes were `curl -L` HEAD/small GETs of
public homepages and one-line directory pages only. Probe date: **2026-11-23**.
Written only to this file.

Evidence labels used below:
- **CONFIRMED** — URL resolved HTTP 200 and the quoted text was read from that page at probe time.
- **INFERRED-FROM-SERPS** — site returned 403/406 to curl, or has no site; claim sourced from
  a search-engine result snippet, marked as such.
- **GAP** — searched and not found, or found to be defunct/absorbed; trail recorded.

Boundary quotes are the core deliverable. All street-line boundaries below are quoted
verbatim and are intended to be intersected with the 2022 precinct geometry at fold time.
Ward/community-area assignments are **not** re-derived here; they are quoted from the
publishing organization and flagged where the publisher's own geography differs from
Lakeview community area.

Pinned geometry available for later mapping: `verified/stage-1/M4-ward44-boundary.geojson`
(bbox lon -87.66653 to -87.63042, lat 41.93252 to 41.95445).

---

## 1. Residential neighborhood associations

### 1.0 Lake View Citizens' Council (LVCC) — CONFIRMED (umbrella)

- **URL:** https://www.lakeviewcitizens.org/ — **HTTP 200**.
- **Boundary (verbatim, homepage):**
  > "The LAKE VIEW CITIZENS COUNCIL (LVCC) aims to improve the quality of life for the area
  > between Lake Michigan, the Chicago River, Irving Park, and Diversey."
- **Boundary (verbatim, /our-history/):**
  > "The LVCC boundaries (roughly Lake Michigan on the east, the north branch of the Chicago
  > River on the west, Diversey Parkway on the south, going south on Lakewood Avenue until it
  > meets the Chicago River, and Irving Park Road on the north) are approximately those of the
  > original township of Lake View."
- **Function:** 501(c)(3) umbrella civic council and liaison among Lakeview neighborhood
  associations; founded 1952. Annual member meeting for elections (summer); board meets
  first Thursday of Mar/Jun/Sep/Dec, 6:30 PM on Zoom; dues $10/individual.
- **Current member branches (verbatim, homepage):**
  > "CLVN : Central Lake View Neighbors
  > ELVN : East Lake View Neighbors (includes Heart of Lakeview as of May 20, 2025; formerly
  > Hawthorne and Triangle)
  > SELVN : South East Lake View Neighbors
  > SLN : South Lakeview Neighbors
  > SNA : Southport Neighbors Association
  > WLVN : West Lakeview Neighbors"
- **Data-quality note:** the 44th Ward office page says LVCC "includes eight member branches"
  but enumerates five (CLVN, ELVN, SELVN, SNA, WLVN); the LVCC homepage lists six (adds SLN).
  Recorded verbatim, not reconciled. Eight may be a stale count from before the 2006/2014/2025
  absorptions described below.
- **Interactive boundary map:** homepage links a Google My Maps
  (`mid=17n-qIQ7Ywal2h9sre--nHcP80DLRCO1M`), not machine-readable without a download.

### 1.1 Belmont Harbor Neighbors — GAP (dissolved)

- **Name in Master Plan:** yes. **Alive:** no.
- **URL:** none live found; `belmontharborneighbors.org` and `www.belmontharborneighbors.org`
  both **000** (DNS fail).
- **Trail (INFERRED-FROM-SERPS):** DNAinfo (2014-02-24) reported the 1973-formed group voted to
  dissolve after legal costs; a 2015 DNAinfo item reports a short-lived revival. LakeView
  Historical Chronicles states Belmont Harbor Neighbors "dissolved in 2013" and was "absorbed
  mostly by East Lake View Neighbors Association in 2020."
- **Boundary:** none published at probe time (GAP).
- **Disposition:** treat as absorbed into ELVN.

### 1.2 Central Lake View Neighbors (CLVN) — CONFIRMED (alive)

- **URL:** https://www.clvn.org/ — **HTTP 200** (Wix).
- **Boundary (verbatim, clvn.org/about-us):**
  > "Central Lake View community major boundaries are the north side of Diversey to the south
  > side Belmont and the east side of Racine to the west side of Halsted."
- **Boundary (verbatim, 44thward.org/resources/community-organizations/):**
  > "The boundries for the CLVN branch of the LVCC are Belmont to the north, Halsted to the
  > east, Racine to west and Diversey to the south."
- **Function:** LVCC branch; zoning/development review, beautification, annual events
  (Clean & Green, wine tasting, plant sale, Halloween party benefiting Harriet Tubman IB
  School, holiday celebration); collaborates with Lakeview East Chamber, CPD, 19th District
  Police, Advocate Illinois Masonic.
- **Contact:** centrallakeviewneighbors@gmail.com.

### 1.3 East Lake View Neighbors (ELVN) — CONFIRMED (alive)

- **URL:** https://eastlakeview.org/ — **HTTP 200**; /about also 200.
- **Boundary (verbatim, 44thward.org/resources/community-organizations/):**
  > "The ELVN boundaries run from Irving Park, Addison, Racine, Belmont, and the Lake."
- **Absorption (verbatim, LVCC homepage):**
  > "ELVN : East Lake View Neighbors (includes Heart of Lakeview as of May 20, 2025; formerly
  > Hawthorne and Triangle)"
- **Function:** 501(c)(3) civic/charitable organization; community meetings with elected
  officials; pancake breakfast, movies in the park, Oktoberfest; proceeds fund East Lakeview
  schools and nonprofits. Homepage names 44th Ward Ald. Bennett Lawson and 46th Ward
  Alderwoman Angela Clay as its aldermen.
- **Note:** ELVN is therefore the surviving successor for the Master Plan's **Hawthorne** and
  **Triangle** branches, and (per §1.1) for Belmont Harbor.

### 1.4 Hawthorne Neighbors — GAP (absorbed 2025-05-20)

- **Name in Master Plan:** yes. **Alive as independent org:** no evidence found.
- **Trail:** LVCC homepage states ELVN "includes Heart of Lakeview as of May 20, 2025;
  formerly Hawthorne and Triangle" (CONFIRMED on LVCC page). No live Hawthorne-neighbors
  domain found. (Hawthorne Scholastic Academy is a CPS school, not the association.)
- **Boundary:** subsumed in ELVN's boundary above.

### 1.5 Hamlin Park Neighbors — CONFIRMED (alive, placeholder site)

- **URL:** http://www.hamlinpark.org/ — **HTTP 200 over plain HTTP only**; HTTPS fails with a
  self-signed certificate (`https://hamlinpark.org` → 000, curl error 60).
- **Boundary (verbatim, homepage):**
  > "Hamlin Park Neighbors is a Chicago neighborhood bounded by Belmont Ave. on the north,
  > Ravenswood Ave. on the east, the Diversey Parkway on the south and the Chicago River on
  > the west."
- **Function:** neighborhood civic association; site says "We are currently updating our
  website. Stay Tuned!" No current meeting/dues info published.
- **Geography note:** Wikipedia (INFERRED-FROM-SERPS) places Hamlin Park Neighbors in the
  **North Center** community area, and the Hamlin Park Advisory Council describes working with
  the **Ward 32** alderman's office. This area sits west of Ward 44's western edge; map
  intersection will decide overlap, not the name.

### 1.6 South East Lake View Neighbors (SELVN) — CONFIRMED (alive)

- **URL:** http://www.selvn.org/ — **HTTP 200** (also livable at
  southeastlakeviewneighbors.wildapricot.org, linked by the ward office).
- **Boundary (verbatim, homepage):**
  > "South East Lake View Neighbors (SELVN) is the local neighborhood organization
  > encompassing the area bounded by Diversey, Halsted, Belmont, and the lake."
- **Boundary (verbatim, 44thward.org):**
  > "SELVN is bounded by Belmont, Diversey, Halsted and the lake."
  > "SELVN serves the community within the boundaries of Belmont Avenue, Diversey Parkway,
  > Halsted Street, and Lake Michigan."
- **Function:** civic association; monthly meetings (second Monday, Chabad East Lakeview,
  615 W Wellington, 7:00 PM); zoning/development positions (3115 N Broadway, Diversey Soccer
  Field, proposed landmark district); CAPS meetings; membership open inside boundaries,
  affiliated membership outside.

### 1.7 South Lakeview Neighbors (SLN) — CONFIRMED (alive)

- **URL:** https://slneighbors.org/ — **HTTP 200**; /about 200.
- **Boundary (verbatim, slneighbors.org/about/):**
  > "Boundaries for South Lakeview Neighbors include Belmont on the north, Diversey to the
  > south, Ravenswood to the west, and Racine to the east. SLN is in the 19th police district,
  > divided into two police beats (1932 and 1931)."
- **Function:** civic organization with a Neighborhood Development and Review Committee that
  works with the alderman on zoning variances; candidate forums; newsletter; meets at the
  Athenaeum Center, 2936 N Southport.

### 1.8 Southport Neighbors Association (SNA) — CONFIRMED (alive)

- **URL:** http://southportneighbors.com/ — **HTTP 200**.
- **Boundary (verbatim, homepage):**
  > "Southport Neighbors Association (SNA) is a not-for-profit organization serving the
  > Southport Neighborhood from Addison Street north to Irving Park Road and Clark Street
  > west to Ashland Avenue."
- **Boundary (verbatim, 44thward.org):**
  > "The Southport Neighbors Association (SNA) serves the area from Addison Street north to
  > Irving Park Road, and from Clark Street west to east of Ashland Avenue."
- **Function:** LVCC branch; compatible development, beautification, crime & safety,
  planning/zoning, events (annual Southport festival, formerly "Summer on Southport").
  Contact: info@southportneighbors.com.
- **Alias:** this is the Master Plan's **"Southport"** branch.

### 1.9 Sheil Park Neighbors — GAP (absorbed 2006)

- **Name in Master Plan:** yes. **Alive as independent residential association:** no evidence.
- **Trail (INFERRED-FROM-SERPS):** LakeView Historical Chronicles states "Sheil Park Neighbors
  merged with West Lake View Neighbors in 2006." No live association site found.
- **Boundary:** absorbed into WLVN (§1.10). Note: **Sheil Park** the park still has a separate
  **Sheil Park Advisory Council** (§4.3), which is a park body, not the neighborhood association.

### 1.10 Triangle Neighbors — GAP (absorbed 2025-05-20)

- **Name in Master Plan:** yes. **Alive as independent org:** no evidence found.
- **Trail:** LVCC homepage states ELVN "includes Heart of Lakeview as of May 20, 2025;
  formerly Hawthorne and Triangle" (CONFIRMED). LakeView Historical Chronicles notes Triangle
  Neighbors had gained an area east of Halsted before the merger.
- **Boundary:** subsumed in ELVN's boundary above.

### 1.11 West Lakeview Neighbors (WLVN) — CONFIRMED (alive)

- **URL:** http://www.wlvn.org/ — **HTTP 200**.
- **Boundary (verbatim, homepage):**
  > "Our boundaries are: Irving Park (between Ravenswood and Ashland) and Addison (between
  > Ashland and Racine) on the north; Belmont on the south; Racine on the east; and Ravenswood
  > on the west."
- **Boundary (verbatim, 44thward.org):**
  > "WLVN boundaries run from Addison on the north, Belmont on the south, Racine on the east,
  > and Ravenswood on the west."
- **Function:** LVCC branch; zoning, traffic, liquor licenses, sidewalk cafés; grant program;
  advises the 44th, 32nd and 47th Ward aldermen. Absorbed Sheil Park Neighbors in 2006.

### 1.12 West DePaul Neighbors — GAP / INFERRED (paper existence)

- **Name in Master Plan:** yes. **Alive:** no live site found.
- **URL:** `westdepaulneighbors.org` and `www.westdepaulneighbors.org` → **000** (DNS fail).
- **Trail (INFERRED-FROM-SERPS):** Bizapedia has a registry entry "WEST DEPAUL NEIGHBORHOOD
  ASSOCIATION" (Chicago, IL). Wikipedia's Lake View article says "West DePaul Neighborhood
  Association is in the **Lincoln Park** Community Area" (and Hamlin Park Neighbors in North
  Center). No current boundary statement, meeting schedule, or dues found.
- **Boundary:** GAP — none published. Address/name suggests the DePaul University area; map
  intersection must establish any Ward 44 overlap.

---

## 2. Business / commercial organizations

### 2.1 Northalsted Business Alliance — CONFIRMED (alive)

- **URL:** https://northalsted.com/ — **HTTP 200**; /about-northalsted/ 200.
- **Boundary (verbatim, About page):**
  > "it spans fourteen lively city blocks of Halsted St. from Belmont Avenue to Grace Street
  > and on Broadway from Grace Street to Irving Park Road."
- **Service area (verbatim):**
  > "Northalsted Business Alliance is the sole service provider for SSA #18."
- **Function:** chamber of commerce for Chicago's LGBTQ+ district; events (Chicago Pride Fest,
  Northalsted Market Days, Haunted Halsted Halloween Parade, Taste of Northalsted); 120+
  businesses; founded 1981. Address 3656 N Halsted St.
- **Note:** "Boystown"/"Boys Town" is the historical colloquial name; the district was
  designated Chicago's gay neighborhood in 1997.

### 2.2 Southport Corridor business association — GAP (no standalone body)

- **Master Plan name:** "Southport Corridor / Southport Neighbors". The **residential** body
  is SNA (§1.8), which is alive.
- **Business-side probes:**
  - `southportcorridor.com` → **200 but parked**: raw HTML is a redirect shell to `/lander`
    (domain-for-sale lander), no association content.
  - `southportcorridor.org` → **000** (DNS fail).
  - `southportcorridorchicago.com` → **403 to curl**; SERP identifies it as a neighborhood
    news site (published the 2027 44th Ward election story), not a membership association.
- **Who serves the corridor:** Lakeview Roscoe Village Chamber of Commerce (§2.4) runs
  "Southport Holiday Cocktail Crawl" and lists Southport businesses; SNA hosts the annual
  Southport festival. **No independent Southport business alliance CONFIRMED.**

### 2.3 Central Lake View Chamber — GAP (no such chamber found)

- **Probes:** `lakeviewchamber.com` (linked from LVCC) → **000** (dead);
  `lakeviewchamber.org` → **000**; `clvn.org` is the residential neighbors group, not a chamber.
- **Conclusion:** no separate "Central Lake View Chamber" is alive. The central-Lakeview
  business territory is served by the **Lakeview Roscoe Village Chamber** (§2.4), whose
  boundary expressly reaches Racine Ave. on the east. Do not create this entity in the fold.

### 2.4 Lakeview Roscoe Village Chamber of Commerce — CONFIRMED (alive)

- **URL:** https://www.lakeviewroscoevillage.org/ — **HTTP 200**; /yourchamber 200.
  `lrvcc.org` redirects here.
- **Boundary (verbatim, /yourchamber):**
  > "We serve the area bounded by the Chicago River on the west and Racine Ave. on the east.
  > West of Ravenswood Ave., our service area extends from Diversey Pkwy. on the south to
  > Addison St. on the north. East of Ravenswood Ave., our service area extends from Diversey
  > Pkwy. on the south to Irving Park Rd. on the north."
- **Function:** business chamber; founded 1951 as the **Lincoln Belmont Ashland Business
  Association**; 400+ members; events (gift guides, Southport Holiday Cocktail Crawl, Lakeview
  Tree Lighting, SSA 27 Community Events & Placemaking Grant); manages SSA 27 programming.
- **Note:** this is the successor identity behind the dead `lakeviewchamber.com` link.

### 2.5 Lakeview East Chamber of Commerce — CONFIRMED (alive)

- **URL:** https://lakevieweast.com/ — **HTTP 200**; /area-map/ and /live-in-lakeview/ 200.
- **Boundary (verbatim, /area-map/):**
  > "The boundaries are from Diversey Parkway, North to Irving Park Road. From The Lake, West
  > to Racine Ave."
  > "The Lakeview East Chamber of Commerce is the sole service provider for Special Service
  > Areas #8 and #17."
- **Function:** business chamber and SSA manager; business directory, events, gift card,
  "Live in Lakeview East" marketing; address 3138 N Broadway. Also operates
  `wrigleyvillechicago.com` (§2.6).

### 2.6 Wrigleyville groups — GAP / INFERRED (no active independent civic body)

- **`wrigleyresidents.com`** → **HTTP 200 but stale**: homepage news posts dated 2013
  (Ricketts land-grab, Wrigley renovation hearings). No current meeting/board info. Treat as
  dormant, **GAP** for present-day activity.
- **`wrigleyvillechicago.com`** → **HTTP 200**; footer: "Copyright © 2026 Lakeview East
  Chamber of Commerce." It is a **tourism/business** site, not a residents' association.
- **Wrigley Field Neighbors** (MLB.com/Cubs) — a Cubs-operated email list for ZIPs 60613,
  60614, 60640, 60657; corporate outreach, not civil society. **INFERRED-FROM-SERPS.**
- **Conclusion:** no live independent Wrigleyville residents' association was CONFIRMED.
  Wrigleyville residents are represented in the civic layer by ELVN/Northalsted-adjacent
  organizations and by the ward office.

---

## 3. Issue organizations with Ward 44 presence

### 3.1 Lakeview Urbanists — CONFIRMED (alive) — **DISCLOSED ASSET**

- **URL:** https://lakeviewurbanists.com/ — **HTTP 200**; /about 200.
- **Coverage statement (verbatim, /about, "Where We Are"):** heading "Wards We Intersect With"
  followed by "Ward 44: Bennett Lawson / Ward 46: Angela Clay / Ward 47: Matt Martin /
  Ward 32: Scott Waguespack." No street-line boundary is published.
- **Function:** grassroots neighborhood group advocating walkable/bikeable/transit-oriented,
  housing-rich Lakeview; volunteer-run, no paid staff; campaigns and events; Action Network
  group at actionnetwork.org/groups/lakeview-urbanists (HTTP 200).
- **DISCLOSED ASSET:** the 2027 44th Ward candidate **co-founded Lakeview Urbanists**.
  Confirmed on the candidate's own site (`kalenfor44.com/about`: "I co-founded Lakeview
  Urbanists") and by Block Club Chicago (2026-11-05). Flag for the Layer C placement model:
  organizational capacity here is not neutral infrastructure.

### 3.2 Active Transportation Alliance — CONFIRMED (citywide; ward activity INFERRED)

- **URL:** https://activetransportation.org/ — **HTTP 200**. (Legacy `activetrans.org` →
  **403 to curl**; do not use.)
- **Coverage (verbatim, /about-us/our-organization/):**
  > "Based in Chicago, the Active Transportation Alliance is a non-profit advocacy organization
  > that works to improve conditions for bicycling, walking and transit and engage people in
  > healthy and active ways to get around."
- **Function:** citywide/regional advocacy for biking, walking, transit; member/volunteer base;
  supports local advocates and protected-bike-lane campaigns. No ward-specific boundary.
- **Ward 44 presence:** not documented on the probes; treat as **INFERRED** citywide ally that
  is active in Lakeview transportation fights, not a ward institution.

### 3.3 Chicago DSA — North Side Red Line Branch — INFERRED-FROM-SERPS (ward-active)

- **URL:** https://chicagodsa.org/ → **403 to curl**. Branch page
  `chicagodsa.org/north-side-red-line-branch/` (403; SERP readable).
- **Coverage:** Chicago DSA territorial branch structure; the **North Side Red Line Branch**
  covers north-side ZIPs including the Lakeview ZIPs (60657/60613/60614). Exact ZIP list was
  visible only in SERP snippet, so label INFERRED.
- **Ward 44 activity:** Action Network group "Chicago DSA North Side Red Line Branch"
  (HTTP 200) lists **"Canvassing for Kalen Luciano in the 44th Ward"** sign-in forms dated
  11/22 and 11/15 — direct ward presence, INFERRED-FROM-SERPS (the group page body is
  JS-rendered and not fully readable via curl).
- **Function:** democratic-socialist electoral/issue organizing; territorial branch plus
  citywide labor branch.

### 3.4 Chicago Union of Tenants (CUT) — CONFIRMED (citywide); ward branch INFERRED

- **URL:** https://chicagounionoftenants.org/ — **HTTP 200**; /branch-structure/ 200.
- **Coverage (verbatim, homepage):**
  > "Chicago Union of Tenants is a citywide union dedicated to building power among
  > working-class tenants—especially those of diverse backgrounds—to resist the self-interested
  > landlord class."
- **Function:** citywide tenant union with a branch structure; building-level organizing,
  tenant-rights resources, calendar. No Lakeview-specific branch was named on the pages read;
  ward presence is **INFERRED** (citywide + branch model).

### 3.5 Chicago Tenants Movement (CTM) — INFERRED-FROM-SERPS (coalition)

- **URL:** https://chicagotenants.org/ → **403 to curl**.
- **Coverage (SERP snippet):** "collaborative network of tenant organizations and housing
  organizers from across the city"; participating organizations include **Northside Tenant
  Network**, Chicago DSA, Chicago Teachers Union, Northside Action for Justice, ONE Northside,
  Autonomous Tenants Union, and others.
- **Function:** coalition/mutual-aid network helping renters build democratic tenant unions;
  eviction prevention. Ward presence via member orgs, INFERRED.

### 3.6 Northside Tenant Network (NTN) — INFERRED-FROM-SERPS (ward-adjacent)

- **URL:** https://northsidetenantnetwork.wordpress.com/ → **403 to curl**; active on
  Facebook (`facebook.com/NorthsideTenantNetwork`) and X (`@TenantNetwork`).
- **Coverage (SERP snippet):** "Mutual aid + solidarity network of tenants organizing for
  direct tenant control in Chicago's north side."
- **Function:** building-level tenant organizing, rent-freeze campaigns, direct aid on the
  north side. No street boundary; ward overlap **INFERRED**.

### 3.7 Autonomous Tenants Union (ATU) — CONFIRMED but not Ward 44

- **URL:** https://www.autonomoustenantsunion.org/ — **HTTP 200**.
- **Coverage (verbatim):** "an independent collective based in the **Albany Park** neighborhood
  of Chicago."
- **Disposition:** off-list for Ward 44; listed here only to close the tenant-union search.
  Do not count it as a ward institution.

---

## 4. Institutional anchors

### 4.1 Ward-serving CPS schools (LSCs exist; no member data)

The 44th Ward office publishes a school list (https://www.44thward.org/resources/kids/ — HTTP
200). Schools it names, with live school sites:

| School | Type per ward page | URL | HTTP |
|---|---|---|---|
| Harriet Tubman Elementary | CPS Level 1+ neighborhood elementary; IB MYP; Fine & Performing Arts magnet cluster | https://www.tubmanelementarycps.org/ | 200 |
| James G. Blaine Elementary | CPS Level 1+ Fine & Performing Arts cluster | https://blaine.cps.edu/ | 200 |
| Hawthorne Scholastic Academy | CPS Level 1+ Literacy & Writing magnet | https://www.hawthorneacad.org/ | 200 |
| Inter-American Magnet School | CPS Level 1; PK–8 dual-language (English/Spanish) | https://www.iamschicago.com/ | 200 |
| Nettelhorst Elementary | CPS Level 1 Fine & Performing Arts magnet cluster; community school | https://www.nettelhorst.org/ | 200 |
| Lake View High School | CPS neighborhood high school ("Chicago's Premier Neighborhood High School") | https://www.cps.edu/schools/profiles/school-overview/lake-view-hs | 200 |

- **LSCs:** every CPS school has a Local School Council; **no LSC member roster was retrieved**
  (out of scope; public directory only). Recorded as a known structural layer, not a gap to fill.
- **Caveat:** the ward page list is the alderman's own service list; exact attendance-boundary
  overlap with Ward 44 must be mapped, not assumed.

### 4.2 Public library branches (Chicago Public Library)

| Branch | Address / note | URL | HTTP |
|---|---|---|---|
| Merlo | 644 W Belmont Ave; **formerly the Lake View Branch**, opened 1942, renamed for John M. Merlo in 1993; "in the Lakeview neighborhood" | https://www.chipublib.org/locations/51/ | 200 |
| Lincoln Belmont | 1659 W Melrose; "in the Lakeview neighborhood"; opened 1999, replacing the Hamlin Park and North Lake View storefront branches | https://www.chipublib.org/locations/43/ | 200 |
| Lincoln Park (adjacent, not claimed for W44) | 1150 W Fullerton Ave | https://www.chipublib.org/locations/44/ | 200 |

- Both Lakeview branches are CONFIRMED live; ward-line membership to be mapped against M4.

### 4.3 Parks and park advisory councils (PACs)

**44th Ward's own parks/playlots list** (verbatim, 44thward.org/resources/parks-recreation/):
> "Boat Park / Burling Park / Evergreen Park / Kenmore Park / Kelly Park / Margaret Donahue
> Park / Martin Park / Sheil Park / Space Park / Telcser Park / Wendt Park / Weisman Park"

PAC probes:
- **Sheil Park Advisory Council (SPAC)** — CONFIRMED: Google Sites
  `sites.google.com/view/sheilparkadvisorycouncil` (HTTP 200) and Facebook `sheilpac`.
  Verbatim: "formed by neighbors with support from the Lakeview community, raises funds for
  park improvements and programs tailored to our neighborhood's needs." Meets quarterly at
  Sheil Park Center (2025 dates 1/14, 4/1, 7/1, 10/1 at 3:15 PM).
- **Hamlin Park Advisory Council (HPAC)** — CONFIRMED live
  (`hamlinparkadvisorycouncil.com`, HTTP 200), but HPAC says it works with the **Ward 32**
  alderman's office; Hamlin Park is outside the 44th Ward parks list. Off-list for placement.
- **Kelly Park Advisory Council** — INFERRED-FROM-SERPS: meets the second Thursday monthly at
  the **Gill Park** field house, 825 W Sheridan Rd (NeighborSpace listing).
- **Gill (Joseph) Park** — CONFIRMED Chicago Park District page
  (`chicagoparkdistrict.com/parks-facilities/gill-joseph-park`, HTTP 200): "Located in the
  Lakeview community (two blocks south of Irving Park Road, on Sheridan Road…), Gill Park sits
  on 2.41 acres." Not in the ward office's published list; ward membership to be mapped.
- **"Guenther Park" — GAP:** no Chicago Park District park by this name. Searches return
  Guenther Park in Port Washington, WI and Sheffield Lake, OH. Likely a brief-side
  conflation; do not create the entity.
- **"Lake View Park" — GAP:** no Chicago Park District park by this name found in Ward 44
  (search returned a Cleveland-history hit only).
- **Citywide PAC directory:** https://www.chicagoparkdistrict.com/advisory-councils — CONFIRMED
  live; 225+ PACs citywide.

### 4.4 Churches with community programs (confirmed Lakeview addresses)

| Institution | Address | URL | HTTP | One-line function |
|---|---|---|---|---|
| Lake View Presbyterian Church | 716 W Addison St | https://www.lakeviewpresbyterian.org/ | 200 | Inclusive/progressive congregation; worship, community service and neighbor support |
| St. Alphonsus Parish | 1429 W Wellington Ave | https://www.stalphonsuschicago.org/ | 200 | Catholic parish with school/arts academy and parish ministries |

- Excluded after address check: **St. Andrew Lutheran** (`standrewchicago.org`) is at
  3658 S Honore St, Bridgeport — not Ward 44. **Unity Lutheran** and **Anshe Emet** were not
  address-confirmed as Ward 44; treat as adjacent (INFERRED), not ward anchors.
- **Temple Sholom** (3480 N Lake Shore Dr) is plausibly ward-serving but returned **406** to
  curl; not confirmed, recorded as INFERRED-FROM-SERPS only if needed later.

### 4.5 Other institutional anchors (one line each)

- **Center on Halsted** — https://www.centeronhalsted.org/ (200); LGBT community center at
  3656 N Halsted; resident-partner incubator for community nonprofits. CONFIRMED.
- **Advocate Illinois Masonic Medical Center** — 836 W Wellington Ave; CLVN states the hospital
  "currently occupies approximately 30% of the real estate in the neighborhood." Site probe of
  `advocatehealth.com/illinois-masonic/` returned 404; institution CONFIRMED by CLVN text,
  URL GAP.
- **Athenaeum Center for Thought & Culture** — https://athenaeumcenter.org/ (200); 2936 N
  Southport; hosts SLN meetings and community/cultural programming. CONFIRMED.
- **Nourishing Hope (formerly Lakeview Pantry)** — https://nourishinghopechi.org/ (200);
  founded 1970 as the People's Pantry of Lakeview; food, mental-health and social services.
  CONFIRMED. (`nourishinghope.org` redirects to a .com variant.)
- **Lakeview Community Gardens** — Diversey Harbor garden, Belmont Harbor garden, and 935 W
  Fletcher garden, described on the ward's parks page. CONFIRMED (page), no separate domain.

---

## 5. Ward office / 44th Ward constituent structures (public-facing only)

### 5.1 Office of Ald. Bennett Lawson — CONFIRMED

- **URL:** https://www.44thward.org/ — **HTTP 200**.
- **Function:** aldermanic constituent-service office; elected 2023 after ~15 years as chief of
  staff; publishes development proposals, permits, CAPS, parking, streets/sanitation, housing,
  senior and voter resources. Staff directory at /contact/team-44/ (200).
- **Constituent-facing directory pages confirmed 200:** /resources/,
  /resources/community-organizations/, /resources/parks-recreation/,
  /resources/businesses/chambers-of-commerce/, /resources/kids/, /resources/lgbt/,
  /resources/seniors/, /resources/wrigley-field-neighborhood-information/.

### 5.2 Advisory councils — CONFIRMED (ward-page)

URL: https://www.44thward.org/services/advisory-councils/ (200).

- **Smart Streets Advisory Council ("SSAC")** — focus areas (verbatim):
  > "Pedestrian & Bike Safety, Accessibility & Infrastructure, Public Transit, and Public
  > Safety"
  Function: resident participation in street-safety policy.
- **Planning and Zoning Council ("P&Z")** — focus areas (verbatim):
  > "Updating the 44th Ward Community Plan, Development Proposal Review, and Citywide
  > Ordinances & Development Trends"
  Function: conduit between residents and the city's planning/development process.
- **Senior Advisory Council** — named by Block Club Chicago (2023-07-10) alongside SSAC and
  P&Z, but **not shown on the current advisory-councils page**. Treat as INFERRED-FROM-SERPS
  / possibly discontinued.

### 5.3 Planning and policing structures

- **44th Ward Community Plan (2025)** — https://www.44thward.org/news/44th-ward-2025-community-plan/
  (200); and **community survey results** at /news/44th-ward-community-survey-results/ (200).
  CONFIRMED public-facing planning process.
- **CAPS** — ward page links the 19th District community-engagement calendar
  (`home.chicagopolice.org/.../?district=19`). CONFIRMED structure.
- **19th Police District Council** — https://www.19thdistrictcouncil.com/ (200). Boundary
  (verbatim): "The 19th District is large—spanning from Fullerton to Lawrence, and from the
  Chicago River to Lake Michigan." Elected council; monthly newsletters and public meetings.
  CONFIRMED.
- **Block Parties & Community Groups** directory — ward page
  /resources/for-residents/ (200). CONFIRMED pointer to block-club layer.
- **Participatory budgeting:** no ward-run participatory-budgeting structure was found on the
  probes. **GAP** (aldermanic "menu" capital process not published as a PB program here).

---

## 6. Off-list finds (one line each, reported, never fetched in bulk)

- **Heart of Lakeview** — sub-brand absorbed into ELVN on 2025-05-20 (LVCC homepage).
- **Chicago Area Gay & Lesbian Chamber of Commerce** — citywide LGBT business chamber listed
  on the ward's LGBT resource page; no ward boundary.
- **PRIDEChicago** — 501(c)(3) producer of the Chicago Pride Parade; citywide.
- **Kelly Park Advisory Council** — meets at Gill Park field house; park-body, not neighborhood assoc.
- **Hamlin Park Baseball** — community-partner youth sports org at Hamlin Park (Ward 32).
- **SSA 27 (Lakeview)** — special service area funding placemaking/menorah lighting; programmed
  by Lakeview Roscoe Village Chamber.
- **SSA 8 / SSA 17** — special service areas managed by Lakeview East Chamber.
- **SSA 18** — Northalsted Business Alliance service area.
- **southportcorridorchicago.com** — Southport Corridor news site (403 to curl; SERP-verified).
- **Lakeview/Roscoe Village neighborhood guide** (chambervu.com/lakeview26/) — chamber marketing,
  not an organization.

---

## 7. Summary table

Status key: **C** = CONFIRMED (200 + content) · **I** = INFERRED (403/SERP or adjacency) ·
**G** = GAP (not found/defunct/absorbed).

| # | Category | Organization | URL | HTTP | Status | Boundary published? |
|---|---|---|---|---|---|---|
| 1 | Residential | Lake View Citizens' Council | lakeviewcitizens.org | 200 | C | Yes (umbrella) |
| 2 | Residential | Belmont Harbor Neighbors | — | 000 | G | No (dissolved) |
| 3 | Residential | Central Lake View Neighbors | clvn.org | 200 | C | Yes |
| 4 | Residential | East Lake View Neighbors | eastlakeview.org | 200 | C | Yes |
| 5 | Residential | Hawthorne Neighbors | — | — | G | Subsumed ELVN |
| 6 | Residential | Hamlin Park Neighbors | hamlinpark.org (HTTP only) | 200 | C | Yes |
| 7 | Residential | South East Lake View Neighbors | selvn.org | 200 | C | Yes |
| 8 | Residential | South Lakeview Neighbors | slneighbors.org | 200 | C | Yes |
| 9 | Residential | Southport Neighbors Association | southportneighbors.com | 200 | C | Yes |
| 10 | Residential | Sheil Park Neighbors | — | — | G | Subsumed WLVN (2006) |
| 11 | Residential | Triangle Neighbors | — | — | G | Subsumed ELVN (2025) |
| 12 | Residential | West Lakeview Neighbors | wlvn.org | 200 | C | Yes |
| 13 | Residential | West DePaul Neighbors | — | 000 | G | No |
| 14 | Business | Northalsted Business Alliance | northalsted.com | 200 | C | Yes |
| 15 | Business | Lakeview East Chamber | lakevieweast.com | 200 | C | Yes |
| 16 | Business | Lakeview Roscoe Village Chamber | lakeviewroscoevillage.org | 200 | C | Yes |
| 17 | Business | Central Lake View Chamber | — | 000 | G | n/a |
| 18 | Business | Southport business alliance | — | 200 (lander) | G | n/a |
| 19 | Business | Wrigleyville residents assoc. | wrigleyresidents.com | 200 (stale) | G/I | No |
| 20 | Issue | Lakeview Urbanists **(DISCLOSED ASSET)** | lakeviewurbanists.com | 200 | C | Wards only |
| 21 | Issue | Active Transportation Alliance | activetransportation.org | 200 | C | Citywide |
| 22 | Issue | Chicago DSA – North Side Red Line | chicagodsa.org (403) | 403 | I | Branch/ZIP |
| 23 | Issue | Chicago Union of Tenants | chicagounionoftenants.org | 200 | C | Citywide |
| 24 | Issue | Chicago Tenants Movement | chicagotenants.org (403) | 403 | I | Citywide |
| 25 | Issue | Northside Tenant Network | wordpress (403) | 403 | I | North side |
| 26 | Issue | Autonomous Tenants Union | autonomoustenantsunion.org | 200 | C | Albany Park — not W44 |
| 27 | Anchor | CPS: Tubman / Blaine / Hawthorne / Inter-American / Nettelhorst / Lake View HS | see §4.1 | 200 | C | Attendance areas (map) |
| 28 | Anchor | CPL Merlo Branch | chipublib.org/locations/51/ | 200 | C | n/a |
| 29 | Anchor | CPL Lincoln Belmont Branch | chipublib.org/locations/43/ | 200 | C | n/a |
| 30 | Anchor | Sheil Park Advisory Council | sites.google.com/view/sheilparkadvisorycouncil | 200 | C | Park |
| 31 | Anchor | Hamlin Park Advisory Council | hamlinparkadvisorycouncil.com | 200 | C | Ward 32 |
| 32 | Anchor | Gill (Joseph) Park / Kelly PAC | chicagoparkdistrict.com/.../gill-joseph-park | 200 | C/I | Park |
| 33 | Anchor | Guenther Park / Lake View Park | — | — | G | n/a |
| 34 | Anchor | Lake View Presbyterian Church | lakeviewpresbyterian.org | 200 | C | n/a |
| 35 | Anchor | St. Alphonsus Parish | stalphonsuschicago.org | 200 | C | n/a |
| 36 | Anchor | Center on Halsted | centeronhalsted.org | 200 | C | n/a |
| 37 | Anchor | Athenaeum Center | athenaeumcenter.org | 200 | C | n/a |
| 38 | Anchor | Nourishing Hope (Lakeview Pantry) | nourishinghopechi.org | 200 | C | n/a |
| 39 | Ward | 44th Ward Office (Ald. Bennett Lawson) | 44thward.org | 200 | C | Ward line (M4) |
| 40 | Ward | Smart Streets Advisory Council | 44thward.org/services/advisory-councils/ | 200 | C | Ward-wide |
| 41 | Ward | Planning & Zoning Council | 44thward.org/services/advisory-councils/ | 200 | C | Ward-wide |
| 42 | Ward | 19th Police District Council | 19thdistrictcouncil.com | 200 | C | Fullerton→Lawrence, River→Lake |

---

## 8. Gaps, discrepancies, and mapping notes

1. **Master Plan branch list is stale.** Five of the twelve named residential branches no
   longer exist independently: Belmont Harbor (dissolved 2014/absorbed 2020), Hawthorne and
   Triangle (merged into ELVN 2025-05-20 as Heart of Lakeview), Sheil Park (merged into WLVN
   2006), and West DePaul (no live organization found). The live branch set is six:
   CLVN, ELVN, SELVN, SLN, SNA, WLVN.
2. **"Eight member branches" vs six.** 44thward.org says eight but lists five; LVCC lists six.
   Quoted both; do not silently pick one at fold time.
3. **Three named entities do not exist as named:** "Central Lake View Chamber," "Southport
   Corridor" business association, and "Guenther Park"/"Lake View Park." The first two are
   served by the Lakeview Roscoe Village Chamber; the parks have no CPD namesake.
4. **Boundary units are street lines, not polygons.** Every quoted boundary is a street
   description; mapping to 2022 precincts requires geocoding the street segments (or using the
   LVCC Google My Maps / ward office interactive map as a visual cross-check).
5. **Publisher geography differs from Lakeview community area.** Hamlin Park Neighbors is
   described by Wikipedia as North Center and by its PAC as Ward 32; West DePaul as Lincoln
   Park. Ward 44 overlap must come from the M4 intersection, never from the name.
6. **403/406 sites:** Active Transportation (legacy domain), Chicago DSA, Chicago Tenants
   Movement, Northside Tenant Network, Southport Corridor Chicago news, Temple Sholom. Where
   used, evidence is explicitly marked INFERRED-FROM-SERPS.
7. **No member rosters, donor data, or private contact information** were collected; only
   publicly posted organizational email addresses are reproduced where the organization
   publishes them for membership inquiries.
8. **No bulk downloads.** Total retrieval was homepage/small-directory HTML only; no PDFs,
   membership databases, or maps were fetched.

S6-SCOUT-OK
