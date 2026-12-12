# Clan Battles Tactical Editor v1.9.24.15

Public application only. Deploy index.html to GitHub Pages. Never commit the private project JSON, player analyses, player PDFs, original clan map artwork, or older private HTML builds. Review repository history before publishing.

## Private data
The application starts at a blank privacy gate. Import your private project JSON explicitly or open a local project previously saved by this public edition. The public build contains generic ship slots, public rules and catalogue, and placeholder maps, not private clan deployments or personnel data. Export JSON before upgrading or clearing browser data. Local browser storage is not encrypted or authenticated and is accessible to scripts on the same origin. Public hosting is not a private shared database; each browser needs its own private import.

## Player analysis
Upload a WoWS Numbers ASIA PDF to ChatGPT for a concise Tier X analysis. Import the resulting UTF-8 .txt or .md file into the correct selected player's profile, or paste the assessment into the editable analysis boxes. Verify the selected player before importing. Use these headings on separate lines:

[OVERALL RECOMMENDATION]
[BB VERDICT]
[CRUISER VERDICT]
[DD VERDICT]
[CB36 FLEET FIT]
[BEST ESTABLISHED TIER X SHIPS]

Legacy summaries remain in Previous combined verdict until replaced. Existing statistics snapshots remain stored privately but are not displayed. Officer competency ratings remain separate. No individual statistics JSON is required.

## Backup compatibility
Named strategy variants and player analyses are included in full private project JSON version 7. Use v1.9.21.5 for the six-section display. Keep the private backup outside the repository.

All Battles and Clan Battles analyses are saved independently. Select the battle mode before importing text. Copy individual sections or all analysis; copy profile URLs.

Autosave: analysis edits and unposted comment drafts save locally, last project reopens automatically (opt out in Save Manager), optional local-file backup via supported browsers. Never publish private backups.

Player profiles open on Clan Battles first; All Battles remains available as a separate tab.

Player management opens Player profiles by default. Roster overview remains available.

Tier X verdicts now have independent BB, Cruiser and DD boxes. The downloadable text template contains six sections (overall recommendation, three class verdicts, fleet fit and best established ships). Older three-section files remain supported; combined verdicts are retained in an expandable section.

Overall recommendation: write three lines such as `1. Cruiser`, `2. DD`, `3. BB` (each class once). Existing five-section imports remain supported and show an unranked recommendation until explicitly edited or imported. No rankings are inferred from old assessments.

Overall recommendation and Tier X verdicts share one panel. Classes appear in recommendation order; each card displays its own rank and assessment. Unranked profiles retain BB / Cruiser / DD order. The six-section text format is unchanged.


### Suggested lineup
For a fixed legal Tier X fleet, choose available players and preview unique assignments based on imported Clan/Random evidence, officer ship ratings and class recommendations. Low-sample or weak competitive evidence is marked for trials. Apply explicitly to change assignments only; ship choices, positions and private records remain unchanged. Legacy All Battles text is not used as Random evidence. Standalone BB / Russian CA / DD ban notes are enforced; an ambiguous Large DD Ban excludes DD assignments until manually reviewed. No automatic ship replacement or AI service is used.

The suggestion preview opens with an expanded availability checklist, select/clear all, use current lineup, explicit re-suggest, per-slot player dropdowns, lock/unlock, and remove-from-tonight controls. Manual choices lock automatically; remaining slots are optimised without duplicate players. Removing a player releases their lock. Unknown evidence may be manually selected with a warning but is never auto-assigned; existing recognised bans still apply. Availability remains in the current browser session; locks are preview-only. Apply saves the assignments using the existing autosave.

### Compact suggestion workspace
Two-column ship cards on desktop, single column on narrow screens, with class accents, inline player controls, side-by-side Clan and Random evidence, full officer notes and PR differences. Availability stays at the top and Apply / Close sit above the cards. Duplicate manual assignment rows are hidden while previewing; closing or applying restores them. Long notes or small screens can still require vertical scrolling. No selection weights or private data changed.

### Side-by-side match-night workspace
Suggested fleet assignments appear in a single compact list on the left; availability controls and re-suggest/unlock actions occupy a separate right sidebar. Ship-class icons reuse the map editor SVG shapes with class colours. Smaller screens stack the selector above the fleet. Evidence and selection logic remain unchanged.

### Match-night GUI refinement
Each ship card keeps the ship icon, role, player picker and lock/remove controls together, with Clan Battles, Random Battles, officer rating, PR difference and notes in a single vertically aligned evidence list. The separate availability sidebar includes a name filter and assigned-ship labels. Filtering does not alter player availability. Apply remains the primary action; other controls have reduced emphasis and visible keyboard focus. No scoring or private-data changes.

Suggested and manual lineup displays now follow the map editor class order: BB, CA, DD. Original fleet slot order and assignments are preserved internally; same-class ships retain their existing relative order.

### v1.9.21.6
Compact manual lineup cards show imported Clan and Random ship PR directly; manual dropdowns and unique assignments remain. Suggestions retain their existing assignment algorithm, but no PR difference is displayed. Discord workflow adds scheduled catch-up for the current deployed version and fallback release notes.

### v1.9.21.7
Player availability is visible beside the default manual lineup before suggesting. Both views share the same session availability pool; closing preview refreshes the manual selector. Existing assignments and manual dropdowns remain independent of availability.

### v1.9.21.8
Restore original suggested-lineup evidence (battle counts, raw PR, win rates, officer ratings, class rank and full officer notes). Only the calculated PR difference remains removed. Default manual workspace and availability unchanged.

### v1.9.21.9
Availability starts empty on each page load, including new players. Import or paste a small JSON object with an availablePlayers array of saved names; preview exact case-insensitive matches and unmatched/ambiguous names before applying. Import replaces only the session availability pool, not assignments or private project data. Both lineup views support import. For private data version history, export full JSON to a separate private folder/repository; never publish it here.

### v1.9.22.0 — Private Data Version Manager
Open the save status / Save Manager to create named numbered snapshots, inspect history, export standard project JSON and restore prior versions. Snapshots are separate IndexedDB records in the current browser and contain full project data and loaded artwork. Restore first creates a safety snapshot; missing artwork in a historical snapshot does not remove current artwork. History is not included in a normal project export; export each important version to an external private folder. No automatic daily versioning or public GitHub data upload. Browser storage may be cleared or limited; external backups remain essential.

### v1.9.22.1
Data versions is a dedicated header button opening a standalone in-app modal. Save Manager also links to it. Existing version database, snapshots, export and restore logic are preserved.

### v1.9.22.2
Both availability panels accept pasted Discord display names or the existing availability JSON. Paste one name per line; automatic preview strips clan tags and Markdown, matches saved names case-insensitively, and checks unique embedded long usernames. Review unmatched and ambiguous names before Apply matches. JSON files retain exact-name matching. Availability changes only, no automatic lineup changes.

### v1.9.22.3
Two configured caller slots are prioritized by the suggestion solver when available, before filling other slots and optimizing evidence scores. Manual locks and explicit ship bans still apply. Caller assignments without exact evidence are flagged for ownership/readiness review. If a required available caller cannot be assigned, the preview warns and blocks Apply until resolved. Caller priority uses configured names, case-insensitive; availability remains session-based.

### v1.9.22.4
Lineup workspace now shows an always-visible Discord text box at the top of the left availability column, with manual and suggested fleet assignments on the right. Availability-only JSON upload/paste removed after Discord matching regression tests; full private project JSON import/export and version history unchanged. Paste previews names automatically, and Apply matches confirms the availability selection.

### v1.9.22.5
Caller priorities are now two tiers: primary callers first, secondary caller next, then remaining slots and evidence. Both tiers are visible in the lineup UI. Missing available primary callers block Apply; a missing available secondary caller warns and requires explicit confirmation. Existing ship bans, manual locks and availability checks remain enforced.

### v1.9.22.6
Player roster defaults to A–Z, with Z–A and original-order options. Pin/unpin any player using a separate button; pinned players remain first in the chosen order, with a pinned-only filter. Pins are saved on private player records and included in normal JSON exports and version snapshots; the sort preference is browser-local. No lineup priority changes.

### v1.9.22.7
One Data Manager header button opens a unified dialog with Version history and Saves & recovery sections. Save status is a non-interactive indicator. Close is in the top-right. Existing snapshot database, recovery copies, automatic file backup and project JSON controls remain intact.

### v1.9.22.8
Default availability panel replaces Use current lineup with Suggest lineup, enabled when at least one player is selected. Removed redundant full-width Suggest lineup button. Suggested preview retains its existing controls and evidence.

### v1.9.22.9
Map selector, Both/Red/Green view, strategy controls and season-rule status now sit above Fleet / Select Ship in the right sidebar. Undo, headings, reset and drawing tools remain beside the map. No changes to deployments or strategy data.

### v1.9.23.0
Map editor uses three desktop columns: flexible map canvas, map/strategy/rules and fleet selection, and selected ship/display/export. Responsive fallback to two columns below 1151px and stacked below 781px. Existing controls and private data preserved.

### v1.9.23.1
Fleet selection now appears above map/spawn, strategy and rule controls in the middle column. Three-column layout and all controls retained.

### v1.9.23.2
Combined Undo, Headings 180° and Reset map with the drawing toolbar. Compact controls share a row when space permits and wrap on narrower map columns. Formation controls and all existing functions retained.

### v1.9.23.3
Map and spawn controls move to the right end of the editing toolbar; strategy and season rules sit above fleet selection. Existing controls and data retained.

### v1.9.23.4
Player management is accessible from Lineup Builder, with a return control. Map Library is the fourth tactical workspace tab. Removed the duplicate roster comparison beneath the lineup; the full roster overview remains available in Player Management. Existing profiles, ratings and project data retained.

### v1.9.23.5
Discord release automation optionally attaches the latest validated private project backup from the configured private repository. The read-only token is stored in Actions secrets. No private JSON is committed to the public repository or printed in logs. Missing/invalid backups are retried for the current release. Backup freshness reflects the uploaded revision, not unsynced browser edits. Maximum attachment size 10 MiB.

### v1.9.23.6
Discord automation discovers valid project JSON files in the root of the private repository, orders by latest file commit timestamp, skips invalid files, and attaches the original filename. No manual renaming required. Same timestamp ties use filename order. Only uploaded backups are available; browser sync remains separate.

### v1.9.23.7
Data Manager shows the current project inventory above both tabs and retains detailed last JSON operation feedback for the current session. Successful workspace notices are brief and dismiss automatically; warnings and errors remain visible. Full JSON export and import unchanged.

### v1.9.23.8
Renamed the main Lineup Builder tab to Player Management. Added persistent Lineup Builder and Player Manager subtabs with active state in both views. Existing player profiles, roster overview, catalogue and archive controls remain within Player Manager.

### v1.9.23.9
Integrated Player Management subtabs, title, controls, KPIs and lineup assignment area into one full-width workspace panel. Existing player manager views, availability controls and manual/suggested assignments retained.

### v1.9.24.0
Red and Green spawn controls are colour-coded, with stronger selected states. Fleet Pairings is accessed through the existing map formation toolbar button, no longer a standalone main tab. The existing formation editor and return-to-map action remain unchanged.

### v1.9.24.1
Compact lineup heading, statistics and actions into one row on desktop; removed duplicate assignment explanation. Ship Selection and Fleet Pairings switch the right-hand map panels while the tactical map stays visible. All existing formation controls retained.

### v1.9.24.2
Ship selection workspace uses a full-width strategy and rule panel above the two ship columns, with full-width display and export below. Fleet Pairings toggles the complete ship-selection workspace. Narrow layouts stack controls.

### v1.9.24.3
Discord availability input is integrated into the lineup header, with compact paste and Apply matches controls. Available players and fleet assignments start side by side immediately below season validation in manual and suggested views. Header wraps when space is limited. Existing matching and assignment logic retained.

### v1.9.24.4
Lineup Builder uses four distinct aligned boxes: Discord input, lineup summary with season rules, available players, and fleet assignments. Both manual and suggested views use matching left-column widths. Existing controls and data retained.

### v1.9.24.5
Corrected four-box lineup grid placement: Discord input top left, lineup summary top right, with mobile stacking retained.

### v1.9.24.6
Moved workspace navigation into the main header row, retaining separate branding, workspace tabs and season/data control groups. Responsive wrapping retained. No functionality or project data changed.

### v1.9.24.7
Added optional nation filter to Add Ship to Fleet. Nation choices reflect class and configured season tiers; All nations retains the previous ship list. Changing filters resets exact ship selection. Existing fleet validation unchanged.

### v1.9.24.8
Ultra-compact map toolbar with labelled icon controls, expandable formations, contextual arrow and eraser options, persistent map/spawn and workspace selectors. Existing actions and private data retained.

### v1.9.24.9
Condensed player profile header, inline rated-ship/review/assignment metadata, compact analysis toolbar and collapsible source explanation. Full class verdicts, evidence, review history and editing/import/export controls retained.

### v1.9.24.10
Player profile analysis and comments now appear side by side in a 70/30 desktop split, with compact comment fields and full-width profile details below. Narrow screens stack sections. No assessment or review data changes.

### v1.9.24.11
Profile details now sit immediately below comments in the right-hand 30% column. Profile editing and review functionality remain unchanged.

### v1.9.24.12
Ultra-compact Player Manager header combines personnel navigation and Player Database title with inline statistics. Season validation remains in Lineup Builder and map editor only. Duplicate database header and project actions hidden; global data controls and existing handlers retained.

### v1.9.24.13
Added decorative gold roster crowns for Ducky, Wolfcain and Higwaly1896, and a larger jewelled royal crown for Udon. No changes to caller priorities, pinning or selection logic.

### v1.9.24.14
Increased compact map toolbar text from 11px to 13px and minimum control height from 32px to 34px. Existing layout, icons and functionality retained.

### v1.9.24.15
Suggested lineup now includes an 80/20 detailed/quick summary split. The compact summary shows ship icons, ship names and assigned players, refreshing with every preview change. Narrow layouts stack the summary above details. Selection logic unchanged.
