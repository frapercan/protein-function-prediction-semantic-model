# Semantic model of protein function prediction

The single versioned description of the concepts of protein function prediction, of the
components that implement or document them, and of the relations between them.

It is named after the problem, not after a tool. PROTEA, the open science platform where the
work runs, is one of its components; so are the laboratory code, the evaluator and the
documentation. The glossary, the component map, the labels of user interfaces and the schemas
of data contracts are meant to be generated from it, so that one concept has one name
everywhere.

## Status

Version 0.2.34, under review.

- Version 0 imported the 35 concept candidates found while mapping the project for its closure
  (2026-11-20), as they were found and written in English. Their canonical names are not chosen
  yet: the author chooses them. A concept with several candidate names groups concepts that
  still have to be split.
- Version 0.1 adds the 34 concepts of the literature ladder, the protocol that reproduces the
  published ways of transferring GO terms inside PROTEA as ordered rungs. The author accepted
  their names on 2026-11-28, so each of these cards is accepted, with its one canonical name.
  The same acceptance amends three cards of version 0 (evidence channel, donor set, target
  population) and settles where a method that combines families belongs (method family).
- Version 0.2 places the rungs of the ladder. A rung is a concept card that carries a ladder
  order (an integer spaced by ten), a display position (such as 2b) and, when its writers
  register a method of their own, that method's family (the reading of an arm, rung 5,
  carries none); the ladder is the cards that carry an order, sorted by it. It adds the nine rung
  cards that had none (GO term frequency, own annotations, top-hit identity, homology vote,
  nearest neighbour, neighbourhood vote, recipe across language models, own-annotation ranker,
  segment encoder), accepts the count map's name, and gives the knowledge category and the
  aspect their descriptive values, the codes PROTEA uses today kept as current names. The
  author accepted these names and the families on 2026-11-28.
  The same evening he accepted in bulk the code names of the ladder's third implementation
  batch, recorded as current names on the cards they belong to: `search_space` (search-space
  transform), `delivered_reading` (coverage guarantee), `homology_self_scores` with its columns
  `scores_uri`, `scores_sha256` and `queries_without_self_score` (homology vote), `channel_mask`
  (evidence channel), and the count map's method code suffixes `-accession` and `-grid`.
- Version 0.2.1 records the rest of the third batch's code names, which the author accepted in
  bulk the same evening, as current names on the cards they belong to, each entry saying what
  kind of name it is: the method codes of term frequency, own annotations and homology, the
  recipe keys, the pin roles, the fields, the record vocabulary of the written counts, the
  evidence files and the manifests, the segment encoder's bank and training record keys, the
  stage vocabulary, the store layout, and the window page's and the web's names.
- Version 0.2.2 records the names of the own segment encoder's pretraining on a declared UniRef50
  sample, which the author accepted in bulk on 2026-11-28 and, after a round of fixes, on
  2026-11-29, as current names on the cards they belong to, each entry saying what kind of name
  it is. On the segment encoder: its corpus sources (`photo-members`, `uniref50`), the keys its
  training record, its state and its bank manifest gain, its arguments, flags, files and code,
  and the sample it is pretrained on (the extract of the release's lines and the sample drawn
  from them: their scripts, modes, arguments, flags, success lines, files, record keys, progress
  labels and their place on the cluster). On the bank: the lexicon bank's pilot, its manifest of
  the cut alone, their records and the writers every bank shares. The two spellings the fixes
  replaced, `--archive-md5` and `<dir>.stream-md5`, are the segment encoder's retired names. The
  file stage's metered copy has no card, so its names are not recorded yet.
- Version 0.2.3, accepted by the author on 2026-11-29, adds the file stage, a new accepted card:
  a step of the platform that runs away from the server on files only, which every cluster job
  runs (the cut photo, the homology table, the banks and the segment encoder), with the names of
  its module, its metered copy and its one-job-per-folder lock. It records the code's spellings
  of the segment encoder's train arguments (`PLAN_MINUTES`, `WALL_MINUTES`) and of the extract's
  optional ones (`UNIREF_INNER`, `UNIREF_XML`), and states in the segment encoder's definition
  that it is pretrained for each instance on a UniRef50 release before the cut and only
  optionally fine-tuned on the photos' members (ADR-D67, decision 3). The filtered UniRef50
  extract is its lines everywhere: `--lines-record`, `--lines-sha256` and `uniref50.lines` retire
  `--extract-record`, `--extract-sha256` and `uniref50.extract`. A last round of fixes adds the
  lines' counts, their uncompressed sha256 and their compressor, the sizes a sample was asked
  for, the extract mode's arguments and side files, and the measured sample's folder. The old
  spellings of the renames of version 0.2.1 that no current name still uses are retired on their
  cards (homology vote, segment encoder).
- Version 0.2.4 records the names of the calibration and the identity gate (rungs 7 and 8, the
  coverage guarantee and the pick on the fitting windows), which the author accepted in bulk on
  2026-11-29, as current names on the cards they belong to, each entry saying what kind of name
  it is: the names new in the code's review (among them the merge levels `forced_band`,
  `forced_route` and `forced_channel`, a choice's `choice_declaration` and `choice_digest`, the
  refusals and the modules) and the current spellings of its renames. The old spelling of a
  rename is retired on the same card unless a current name still uses it. The calibration
  stratum's definition states the order the author confirmed the same day: a stratum without a
  positive or a negative row in some outer fold's training folds is coarsened inside its
  sub-source's cell (its nearest band, then its channel with the routes pooled, then the whole
  cell) before any category step, and that step joins the same sub-source's whole cell in the
  category the author's rule allows. It also records the accepted names that code uses and the
  model did not hold yet: those of the ladder design's names table (the fit's inputs, the
  calibrator `isotonic`, the merge rule `adjacent_out_of_fold_brier`, the identity, the fold
  keys, the identity gate's four rules, the method gate, an applied set's inputs and the source
  kinds) and the eight choices the ladder declaration's confirmations name, among them
  `calibration_identity`. Last, it records names addendum 4, which the author accepted in bulk
  on 2026-11-29 ("Perfect. Yes to the list of names"). It holds the words the same code's
  surfaces carry that no accepted list held: its payload fields, result keys, record, artifact
  and store keys, job events, pin roles, method codes, values and error codes. It also holds
  one word of PROTEA #1329, `flat_grid`. Six of these words take the spellings he accepted
  with it: `fitting_windows`, `fold_assignment_digest`, `out_of_fold_artifact`, the out-of-fold
  artifact's column `accession`, the identity gate's payload field `sub_sources`, and the
  pick's `gains_by_cell`. `fit_windows`, `fold_digest` and `out_of_fold` are retired on the
  regime calibration card. `protein`, `sources` and `gains` are not retired, because other
  surfaces still use them.
- Version 0.2.5 records names addendum 5, which the author accepted in bulk on 2026-11-30, as
  current names on the cards they belong to, each entry saying what kind of name it is. From
  stage S9 of the literature ladder's toy driver (the count map's half of route step A7), the
  first driver names in the model: the weights names of the count map's transport threshold
  (transport diagnostic) and of the stage's three readings, the count map's and the two Ankh
  base neighbour arms' (reading of an arm), and the job descriptions of rungs 12a and 5, the
  stage record's keys and its recall record (literature ladder). The source label of a reading is `single-source`: every single-source reading
  compared against another arm carries it, and distinct sub-source labels appear only inside
  the multi-source fits of rung 7, as the reading of an arm's definition now says. From PROTEA
  #1330, the cluster status helper's file, `deploy/cluster/manifest_status.sh` (file stage).
  From PROTEA #1331, the homology diagnostics of the toy windows (top-hit identity): the job,
  its module, code names, layout, report keys and column, with the two settings at the
  spellings the author chose, `mmseqs2-defaults` and `blast-like-breadth`; `search-parity` is
  retired, `defaults` is not, because other surfaces still use it. The file stage counts the
  diagnostics among its jobs. The reader of recall beyond rank that PROTEA #1317 added is
  recorded as existing names (count map), and `lexico-final` stands beside `lexico-93k`
  (segmental lexicon). The same version renames the window role `test_spent` to
  `held_out_test`, as the author decided the same night for the code, the model and the
  documentation: the role's values and definition say held-out test, and `test_spent` is
  retired on the window role card. The candidate card that grouped the 227->230 test with its
  stamps and guard boundary is the held-out test window (`held_out_test_window`). Last, the
  source card no longer calls ADR-D65 unmerged: it merged into PROTEA's develop as c3107993,
  status Proposed.
- Version 0.2.6 records names addendum 6, which the author accepted in bulk on 2026-11-30, as
  current names on the cards they belong to, each entry naming the pull request that carries
  them and saying what kind of name it is. On the segment encoder: its plan of steps (PROTEA
  #1340: the plan's argument, flags and runbook placeholders, the record keys, the measured
  job's profile and its files, the module `protea.core.own_encoder.steps` and its code names,
  and the port check's key) and its nested reading (#1351: the parent's cut, its argument, the
  record block `uniref50.parent_cut`, the runbook's names of the two 20 % encoders and the code
  names). On the evidence channel: the column each annotation row carries from its photo's
  load, its check and index, the load's result key and event, and the code names (#1343). On the
  bank: the lexicon bank's cut pilot by length and its replan (#1346). On the evaluation window:
  the inputs a window's results share, stored once under `eval_inputs/<sha256>`, the fields
  that record them, the script that deletes the old copies with its options, decisions and
  summary keys, and the `409` of a rebuilt file that differs (#1339); a window's visitor name,
  its description, the route of one result's record and the results table's words (#1344); and
  the evaluator's single read of a prediction file (cafaeval-protea #29, PROTEA #1348). On the
  ontology snapshot: the evaluator's single parse of the pivot ontology (cafaeval-protea #29,
  PROTEA #1348) and the rule that gives a window's pivot (#1339). The bootstrap script's new
  options go to the weighted F measures (#1339), and an operating point reading's single read
  of each grid file to its card (#1350). The window pages' words of the literature ladder
  (#1344) go to the cards they name: a window's use (window role) and population (target
  population), a comparison's rung (rung), its roles and their tooltips (adoption rule), its
  method axis (reading of an arm), its stack version (literature ladder), its intervals
  (simultaneous intervals) and its declared thresholds (declared threshold), a rung's family
  (method family), an arm's name (arm), a cell's sizes (cell), a method's receipt (method), the
  annotate tool's block and its configuration route (nearest neighbour), and the labels of six
  weight kinds (declared threshold, segmental lexicon, count map, regime calibration,
  calibrated maximum, and GO term for its text vectors). No card holds an API key's role
  (#1345), the response compression and the receipt's words for a step of September's
  campaign (#1344), or the model's own report script (model #9), so those names are not
  recorded. The spellings the plan of steps replaces, `PLAN_MINUTES`, `plan_minutes` and
  `--plan-minutes`, are retired on the segment encoder card, and the pilot's placement by shard
  number, `spread`, on the bank card: no code uses them once #1340 and #1346 merge.
- Version 0.2.7 accepts the names of the 32 version-0 cards as the naming round of 2026-11-30
  proposed them, which the author accepted the same day, so every card of the model is now
  accepted. 22 cards keep their candidate name, 2 are renamed and 8 are split, one card per
  concept, which gives 42 accepted cards in place of 32. The two weighted F-measures take
  descriptive names, the weighted micro F-measure and the weighted maximum F-measure, with their
  fields `f_micro_w` and `fmax_w` as current names. The identifiers, provisional in version 0,
  now follow the canonical names: `bank` becomes `embedding_bank`, `truth_evidence_codes`
  becomes `experimental_evidence_codes`, `knowledge_world_model` becomes `world_model` and
  `weighted_f_measures` becomes `weighted_micro_f_measure`. The splits add `pivot_snapshot` (from
  the ontology snapshot), `frame_digest` (from the frame), `lexicon_bank` (from the bank, with its
  lexicon names), `band` and `closest_identity` (from the stratum), `annotation_source` (from the
  source), `theme` (from the segmental lexicon), `weighted_maximum_f_measure` (from the weighted F
  measures), and `code_revision` and `mark_release` (from the held-out test window). Each split
  moves its current names with its concept, and the spellings the round replaces are retired on
  their cards: "pivot ontology", "truth evidence codes", "nearest experimental donor identity",
  "evidence source", "knowledge world model", `f_w`, "revision stamp", "frame digest stamp" and
  "guard boundary". The reserved-word check no longer allows "pivot ontology". As the round
  proposed, the knowledge cut records the code's short forms `cut` and `cut_date`, the universe of
  a cut the catalog's domain value `universe`, the frame a result's old harness label
  `evaluation_result.frame`, and the frame digest the seal's "the frame it was produced under". The
  same version records names addendum 7, accepted the same day, on the neighbourhood vote card:
  every neighbour a nearest neighbour search returned, stored for the similarity-weighted vote
  (PROTEA #1352: the table `prediction_neighbourhood`, its columns, constraints and foreign key,
  the key `neighbourhoods_recorded`, the event `predict_go_terms_batch.neighbourhoods` and the code
  names).
- Version 0.2.8 records names addendum 8, which the author accepted in bulk on 2026-11-30, as
  current names on the cards they belong to, each entry naming PROTEA #1356, the method interface
  of route step B1 (ADR-D70, drafted there). On the method card: the names of route question Q13,
  accepted the same day (the runtime image `method-runtime`, tagged
  `protea-method-runtime:<revision>`, the `method_bundle` compartment, the verbs `describe`,
  `build` and `predict`, `run_method` with its alias `run_lab_method`, and
  `check_method_parity`); the operation `build_method_bundle` with its payload, result, events
  and error code `BundleRefused`; the pin role `bundle` and the weights kind `method_bundle` it
  pins; the rule of an image-run method's code, the native code plus `-container`; a bundle's
  weights row, its compartment `methods/<family>/<code>/bundle/<bundle_sha256>/` (without a
  method id level, as the author confirmed), its files `MANIFEST.json`, `SHA256SUMS` and
  `inputs.json`, and the keys of the runtime's documents; the runtime's command line, exit
  statuses and refusal line; the modules and the accepted code names, among them the evaluator's
  guard `reached_corpus`; the script and the record that build the image; and, as existing
  names, the spellings the interface reuses. On GO term frequency: rung 0's three `-container`
  codes and its bundle input `term-frequency.parquet`. On the code revision: `revision_seal`,
  the revision seal of ADR-D60 decision 4. On the decision record: ADR-D70's file
  `adr/D70-one-method-interface`. No card is new: the interface's names fit the method card.
  The test helper `tests/helpers/import_closure.py` is left out, as test names are.
- Version 0.2.9 records the operations and the tables of PROTEA that no card held, which the
  author decided on 2026-11-30 to record on the concepts they implement. The names report against
  PROTEA's develop at 75d1752c found 67 of its 85 operations and 32 of its 56 tables in scope
  absent; 49 of those operations and 25 of those tables are recorded on 30 cards, each under a
  where label naming the file that defines it, such as `load_cut_photo` on the cut photo,
  `run_cafa_evaluation` on the two weighted F-measures and `place_window_targets` with its two
  tables on the closest identity. The 18 operations and 7 tables that no card fits are not
  recorded: their concepts are proposed to the author (the homology table, the embedding
  configuration, the prediction set, the current UniProt entry and the residue vocabulary), and
  so is keeping the job system's probe `ping` outside the model with the job tables. PROTEA
  declares in its code the concept each of its operations implements and reads this model from a
  copy pinned to a release tag. The same version records on the frame the truth rule set
  `t0-graph-frame` (PROTEA #1358, constant `T0_GRAPH_FRAME`), whose two ends and pivot are closed
  under the graph of t0, which the author accepted on 2026-11-30 for the set formerly called
  `october-headline-frame`, beside LAFA's `lafa-frame`; `october-headline-frame` is retired on the
  frame card, and PROTEA keeps it only as an alias for stored records. Last, it records on the
  evidence channel the names of PROTEA #1360, which the author accepted in bulk the same day: the
  channel column becomes schema only and a job fills it while the store runs, the operation
  `store_evidence_channels` with its payload keys `annotation_set_id`, `ids_per_batch` and
  `batches_per_job`, its eight job events and its result keys, and the cut photo's columns
  `evidence_channels_stored_through` and `evidence_channels_stored_at`.
- Version 0.2.10 adds six accepted cards, the concepts the author accepted on 2026-11-30 for the
  pieces of PROTEA that no card fitted (the allowance of PROTEA #1363), each with the operations
  and tables that implement or store it as current names, under where labels naming their files:
  the homology table (`load_homology_table` and its table), the embedding configuration
  (`compute_embeddings`, its batch and write, `measure_embedding_magnitude`,
  `count_backend_parameters`, `apply_learned_encoder` and the tables `embedding_config` and
  `sequence_embedding`), the prediction set (`summarize_prediction_sets` and the tables
  `prediction_set`, `go_prediction`, `prediction_score` and `prediction_set_protein`), the current
  UniProt entry (`fetch_uniprot_metadata`, `resolve_protein_metadata` and
  `protein_uniprot_metadata`), the residue vocabulary (the encoding operations of ADR-D51,
  `declare_exam_population` of ADR-D57 and `residue_code`) and the model weights (`model_weights`).
  Four table spellings that sat on cards of another meaning move to their own card, each entry
  saying where it was: `protein`, with the prediction column of the same spelling, to the universe
  of a cut; `prediction_set` to the prediction set; `model_weights` to the model weights; and
  `embedding_config` to the embedding configuration. The job system's probe `ping` stays outside
  the model, with the job tables, as the author decided.
- Version 0.2.11 gives the concepts public pages show labels in the other three locales of the
  user interface: the sixteen rung cards of the literature ladder carry a German, a Portuguese
  and a Chinese label (`label_de`, `label_pt`, `label_zh`, new optional slots of the schema)
  beside their English and Spanish ones, so that PROTEA's web reads every rung's label in its
  five locales from the model. Each translation states the English label's meaning plainly; the
  author read and accepted them. The SKOS export carries them as language-tagged labels, and the
  glossary prints them. A check requires the five labels on every rung card, and the three new
  ones together or none on any other card.
- Version 0.2.12 adds one accepted card, the component: a piece of a project, such as an
  operation or a table of PROTEA, that implements or stores concepts of this model and is found by
  the ids of the concepts it declares, the pieces kept outside the model being declared as such
  (the schema's component, as a concept). It records names the author accepted in bulk on
  2026-11-30, each entry under a where label naming the pull request or the stage it comes from.
  On the component: from PROTEA #1365, `OPERATIONS_OUTSIDE_THE_MODEL` and `Exemptions`; from
  PROTEA #1366, the concept id as the one component key, its component map, `components.json` with
  its keys and a component's, the read routes `GET /v1/components` and
  `GET /v1/components/{kind}/{name}` with their parameters, their response schemas, the script
  that writes the file with its CI step, the reader's names and the test constant naming the routes
  allowed to read the copy. From the same pull request, the read route `GET /v1/ladder` with its
  schemas and a rung's keys (on the literature ladder and the rung), and the key of
  `components.json` that maps the family registry's slugs to the method family, with its schema and
  a slug's keys (on the method family).
  From PROTEA #1368, the rungs' labels from the model: the web's namespace `model`, its files
  `apps/web/messages/model/<locale>.json` with their key `_about`, and the script that writes them
  (on the rung). From PROTEA #1367, run_method, the parity gate and the predict paths of rungs 0, 1,
  2a and 2b (ADR-D70): the operation `export_bundle_inputs`, the payload field `method_run`, result
  keys, job events, the parity gate's error code and values, store layouts, modules and code names
  (on the method), and each rung's method codes, bundle files and code names on its own card. The
  two method codes #1367 retires before merging, `homology-top-hit-container` and
  `homology-bits-identity-container`, are not recorded. From stage S9b of the literature ladder's
  toy driver, the weights names of the three segment encoders' readings and transport thresholds
  (on the reading of an arm and the transport diagnostic). Last, the segment encoder gets the two
  roles of a comparison its rung lacked, `lexicon_comparison` (between two lexicons) and
  `data_scale_comparison` (between two corpus sizes), recorded beside `against_reference` on its
  card, and their visitor's words beside the eleven roles' on the adoption rule, as the author
  decided the same day. Neither role adopts its arm.
- Version 0.2.13 records the final names of PROTEA #1367 (run_method, the parity gate and the
  predict paths, ADR-D70), which the author chose on 2026-11-30. On the cards of rungs 2a and 2b,
  the twelve image-run codes of the arms that share a native code, each named by its donors as
  `<rule>-<cut>-<who donates>-<evidence>-container` at cut 211, such as
  `top-hit-211-reviewed-experimental-truth-container`; on the method, that rule and its code names
  (`DeclaredDonors`, `image_declaration`, `native_code`, `donors`, `reproduces`, `donors_of`,
  `donor_set_rule`); on the knowledge cut, `cut_release`, which `DeclaredDonors` reuses with the
  card's meaning. On the cards of rungs 0 and 1, the three image-run codes named by their content:
  `term-frequency-direct-reviewed-experimental-container`,
  `own-annotations-nonexp-own-graph-container` and
  `own-annotations-recipe-channels-own-graph-container`. The codes they replace are retired on
  their cards: the one PROTEA #1356 gave the direct-rows arm and the two own-annotation codes
  version 0.2.12 recorded. So are the two donorless codes the pull request dropped before merging,
  `homology-top-hit-container` and `homology-bits-identity-container`, as the model retires a
  spelling replaced in review. The native codes keep their spellings. On the component, it records
  the names of PROTEA #1363, the semantic model in the platform, which version 0.2.12's pull
  request flagged: the declarations (`implements`, `implements_concepts`, what stays outside the
  model and what waits for a concept), the copy pinned to a release tag with its reader and the
  script that writes it, the names gate, and the generated pages.
- Version 0.2.14 records the names of PROTEA #1372, which renames by its content every name that
  carried a competition's name, and of PROTEA #1373, which widens ADR-D58's limit on a short name to
  the longest short name the platform derives, 77 characters. The author accepted them all on
  2026-11-30, `parity` as the result frame among them, and five more of #1372 the same evening, when
  he decided that a set stored under an earlier code resolves by alias. Each name sits on the card of
  its concept: `evaluate_prediction_set` on the two weighted F-measures, with its events, quota key,
  classes, modules and the evaluator's call on the weighted maximum F-measure; the three-column export
  on the prediction set; `own-graph-frame`, its modules and code names, its page and the result frame
  `parity` on the frame; the window mode `own_graph`, its stats keys, the cited keys `lafa_workflow`
  and `lafa_package`, and the web's evaluator button and external links on the evaluation window; the
  binding rule `binding_and_ancestors_t1` and migration `3c8f1a6d2b94` on the window truth; the
  evidence regimes `experimental_evidence_codes` and `strict_experimental` on the experimental
  evidence codes; `direct` and `term-frequency-direct-reviewed-experimental` on GO term frequency; the
  codes with the marker `-own-graph` on own annotations and the count map; the ladder's labels
  `experimental_truth`, `reviewed_experimental_truth` and
  `reviewed_experimental_against_experimental_donors` on rungs 2a, 3 and 6b; the three-letter codes on
  the aspect; the feature producers and candidate score features on the reranker over sources;
  `protea.core.earlier_names` and the guard test on the component; and on the method, a renamed code's
  successor, `spec_as_stored`, `current_recipe` and the parity report's `earlier_codes`. Each earlier
  spelling is retired on the card of its new name unless another surface still uses it, as
  `experimental` is not: PROTEA keeps the earlier spellings that stored records carry as aliases
  (`protea.core.earlier_names`), and drops the earlier code names. It adds one accepted card, the
  short descriptor (`short_descriptor`), which the author accepted the same night: the short, unique
  and stable identifier every entity carries (cut photos, banks, windows, methods and the rest), a
  lowercase slug of at most 77 characters, derived from what distinguishes the entity from its siblings
  and never rewritten once a row exists (ADR-D58, with its dated note in PROTEA #1373). It carries
  labels in the five locales, the column `short_name` that holds it in the nine tables whose rows carry
  one, and the names of #1373: the module `protea.core.contracts.short_name` and its constants, the
  method contract's two limits (which retire `_SLUG_MAX`), migration `6b1e4d8a2f57` with its constants,
  and its tests. The method records the four fields of ADR-D53's laboratory payload that `run_method`
  refuses, which the names gate of PROTEA #1367 flagged: `bundle_mount`, `bundle_path`, `image_id` and
  `method_name`. As the author decided the same night, the version also records the names #1372
  renamed in its code without listing them, each earlier spelling retired on its card: on own
  annotations, `own_graph_positives`; on the t0 category, `own_graph_window`; on the prediction set,
  `write_three_column_predictions`; on GO term frequency, the payload's validator
  `the_literal_counts_the_reviewed_experimental_population`; on the weighted maximum F-measure,
  `DROP_EVENTS` and the evaluation's four test modules; on the frame, the web's `EARLIER_FRAMES`, the
  test helper `tests/helpers/acceptance.py` and the frame's six test modules; on the window truth, the
  constants of migration `3c8f1a6d2b94` and two test modules; on the aspect, the private maps of the
  three-letter codes and the web's `ASPECT_THREE_LETTER_CODE`; and on the component,
  `tests/test_earlier_names_still_read.py`. The model's own text no longer uses a competition's name
  as a name: the definitions of GO term frequency, top-hit identity and nearest neighbour and the
  literal variant's examples name their variants and donors by content and cite LAFA and CAFA5 as
  sources; the cell's spelling names its aspect by its three-letter code; the t0 category records
  `own_graph_frame.ByAspect`; and the where labels that named an earlier spelling name the current one.
  Last, it records the names of PROTEA #1377 (a receipt says only what the run record supports, and a
  result's strip only what it records), which the author accepted in bulk the same night. On the
  prediction set, the fields of a receipt's `run` block (`run.job_id`, `run.prediction_set_id`,
  `run.child_jobs`, `run.child_jobs_succeeded`), the code that reads the runs behind a set (`_JOB`,
  which retires `_CAMPAIGN`, `_RunReader`, `_completion` and the rest) and the run receipt's banner; on
  the neighbourhood vote, the depth a scored set read, `search.scoring_depth`, with its code; on the
  frame digest, each result record's `frame_material`, the seal's `frame_materials` and the web's
  namespace `resultProvenance` with the provenance strip's code names; and on the evaluation window,
  the window a result was measured on. The names it removed, `generationBadge` and `EvalGeneration`,
  were never recorded, so none is retired.
- Version 0.2.15 records the names of PROTEA #1379 to #1388, which the author accepted with their
  merges on 2026-12-01 and 2026-12-03, on the cards they belong to. On the code revision, the stale job
  reaper's startup line, which names the revision it loaded (#1379). On the adoption rule and the
  exploration, the names of an exploration that reads the ladder (#1381): `ADOPTION_RULES`, the verdict
  `below_effect` with its migration `c92e6c7507f4` and the web's words for the six verdicts, and the
  receipt's and the report's keys and code. On the count map (#1380), the segment encoder (#1382) and the
  own-annotation ranker (#1385), their image-run method codes, bundle files, predict paths and exports
  through the method runtime image, among them `count-map-<units>-<lexicon>-own-graph-container`,
  `jepa-segments-6ef9e94010ae-211-every-member-recipe-container` and `own-annotation-ranker-container`.
  On the own-annotation ranker, rung 9's feature table with its 31 features and four new feature kinds
  (#1383), its nested fit on the fitting windows with the payload field `candidate_sets` (#1384), the
  pin role `own-annotation-ranker`, the laboratory parity script, and the two private modules
  `export_bundle_inputs` was split into when rung 9 joined route step B3. On the segment encoder, the
  declared variants behind `--variant` (#1387, #1388): `segments-with-residues`,
  `segments-with-residues-and-spread`, `segments-with-residues-learned-summary`,
  `segments-with-residues-learned-summary-and-homologous-pairs` and its `-full-weight` continuation,
  with the retrieval over a protein's several segment vectors and the homologous pairs' sources,
  flags, arguments, record keys and code. On the hierarchy restoration, its module, and on the method,
  the test of a rootless container (#1386). A name the model already records keeps its card and is not
  repeated.
- Version 0.2.16 adds two accepted cards for the two label-free producers of embedding banks of PROTEA
  #1391, which rung 12b's declared research arm (question Q08, reopened on 2026-12-03) reads through the
  platform. The residue word fingerprint (`residue_word_fingerprint`) counts a protein's words of three
  consecutive residues of the 20 standard amino acids, folds the 8,000 counts by signed feature hashing
  (width 1,024, picked label-free on the fitting windows, with the seed fixed at 0 before the pick) and
  scales them to unit length. The weighted cosine fusion (`weighted_cosine_fusion`) joins two or more
  configurations' unit vectors, each scaled by the square root of its declared share, so that the cosine
  of two fused vectors is the shares' weighted sum of the parts' cosines; the arm joins the segment
  encoder's declared variant `segments-with-residues-learned-summary-and-homologous-pairs` at share 0.25
  with the fingerprint at 0.75. Each card holds its concept's names: the backend values
  `residue-word-fingerprint` and `weighted-cosine-fusion`, the `model_name` conventions
  `residue-word-fingerprint/<sha256 of the folding table>` and
  `weighted-cosine-fusion/<sha256 of the declaration>`, the modules and command lines, the flags, the keys
  of the folding table, of the banks' blocks and of their shard and run records (among them
  `folded_to_zero`, the fingerprint's rows whose words cancel in the folding, and `part_shards` and
  `part_banks`, which tie a fused bank to its parts' banks), the display names, the banks' short names,
  the code, the loader's check of a fusion's parts and the test modules, with the laboratory's and the
  roadmap's names for them (`huella`, `K3`, `k-mer fingerprint`, `triple fingerprint`,
  `k-mer fingerprint fusion`, `fusion weight`, `alpha`). The fingerprint's card records a naming
  conflict: the laboratory's `huella` names every fingerprint it built, and the block's key `generator`
  also spells a kind of PROTEA's weights registry that no card records. On the embedding bank, it records
  the check of a population the two producers share, `checked_population`, the loader's table of
  producers, `_PRODUCER_DESCRIPTIONS`, and, as existing names, the spellings of the bank's writer the
  producers reuse. On the embedding configuration, a review note: its definition names a protein
  language model, which none of the seven producers that `VALID_BACKENDS` tags is, from
  `residue-sparse` to the segment encoder, the fingerprint and the fusion. From this version on, the
  author accepts new names in bulk (his rule of 2026-12-04), with the list left for his review; the
  names this version adds are that list.
- Version 0.2.17 gathers three lists of new names, accepted in bulk under the author's rule of 2026-12-04
  with the lists left for his review, as in version 0.2.16: 623 names new to the model, 156 of PROTEA
  #1392, 118 of the ladder's two learned combiners and the world model (ADR-D69) and 349 of PROTEA #1393.
  On the segment encoder, the names of PROTEA #1392, the segment encoder's hard negatives for the
  homologous pairs, in eleven where labels: the variant
  `segments-with-residues-learned-summary-and-homologous-pairs-and-hard-negatives`, which continues a
  summary-and-pairs encoder and adds to the pairs' contrastive loss sequences cut into the same themes as
  a side of a pair that are homologues of neither side; the modules
  `protea.core.own_encoder.hard_negatives` and `protea.core.own_encoder.hard_negative_mining` with the
  miner's flags; the job argument `HARD_NEGATIVES_FILE` and the flag `--hard-negatives`; the mined files'
  columns `md5_anchor` and `md5_negative`, their names, their record's keys (among them
  `checked_against`) and counts; a training's block `hard_negatives`, its identity key
  `hard_negatives_sha256`, the logged `hard_negatives` and `hard_negative_gap` and the batch key
  `negative_of`; the code; the runbook's names; and, as existing names, the spellings of the training,
  its loss and its pairs that they reuse. It adds twelve accepted cards for the ladder's two learned
  combiners and the world model of ADR-D69, with the ladder design's names for them, each on the card of
  its concept under a where label that names its source, and the names PROTEA #1394 adds for the feature
  coverage parity rule. Two of the cards are rungs of the world-model family, labelled in the five
  locales, at the orders 150 and 180 that version 0.2 left free for them, so the ladder now has eighteen
  rung cards: the copy-refine-generate reader (`copy_refine_generate_reader`, rung 11b), the second
  learned combiner, and the annotation world model (`annotation_world_model`, rung 12c). The ten others,
  labelled in English and Spanish, are evidence tokens, the same-information, extra-information and
  closing comparisons, the world source, the rebuilt past of a cut, GO term codes, the GO term-code
  signal subspace, the seed stopping rule and the feature coverage parity rule. Three names sit on
  existing cards: `input_artifacts` on the prediction set, `round_bound_hit` on the reranker over
  sources, now defined as rung 11a, the first learned combiner, and the record file of ADR-D69 on the
  decision record. The world model's recipe key for the weight of its latent prediction loss is
  `latent_loss_weight`: the ladder design's `latent_term_weight` used the word term, which the model
  keeps for GO terms, and is retired, as `term_code_channel` and `seed_stability` are. On the supervised
  head, the names of PROTEA #1393, rung 10's two supervised heads: 10a, a logistic regression per GO
  term, and 10b, the laboratory's multilayer perceptron, fitted nested in the shared folds on a cluster
  from a cut's exported training set, loaded once the platform reproduces the cluster's check, and
  applied by the cross-fitting rule, natively and through the method runtime image. Beside the three
  operations, the weights kind and the two head kinds it already records, the card records 342 names in
  28 where labels: the package `protea.core.heads` and its modules with the command line, the cluster job
  `deploy/cluster/supervised_head.sh` and its arguments, four payload fields, the method codes
  `per-term-logistic` and `multilayer-perceptron` with their short names and image-run codes, the ladder
  positions `10a` and `10b`, the pin roles `supervised-head` and `embedding-bank`, the files, the store
  keys, the model names, the arrays and parameter names of the weights file, the keys of the records and
  metas, the events, the code names, the pages and the test modules. On the nested selection, ten names
  of the grid selection's widening (each choice is widened past an edge by its own curve alone, so, for
  the training set's term list, the labels of a fold move neither its choice nor the candidates it ranged
  over): the parameter `widen`, the candidates each choice ranged over and the selection's state,
  `_GridSelection`, with its methods. A spelling one entry records is not repeated by a later one, which
  names it beside its own names as a spelling the model already records: `--bank`, `--seed` and
  `bank_manifest_sha256` of version 0.2.16 beside the names of PROTEA #1392; `kept`, a count of the hard
  negatives' mining, beside the world model's values; and, beside the names of PROTEA #1393, the seven
  spellings of version 0.2.16 it shares: `--bank`, `--revision` and `run` (the embedding bank),
  `CONFIG_ID` (the weighted cosine fusion) and `SEED`, `_SOFTWARE` and `_parser` (the residue word
  fingerprint). Five spellings the model already recorded are recorded again, with another meaning or on
  another card, and are not counted as new: `world_model`, the identifier of the world model family's
  card, on the world source as a calibration fit's source kind and the calibrated maximum's winner and on
  the annotation world model as its weights kind; the web's label `GO term text vectors`, moved from the
  GO term to GO term codes; and `TARGETS`, `candidates` and `grid`, which top-hit identity, the
  fitting-window image of the adoption rule and the own-annotation ranker held before.
- Version 0.2.18 records the names of PROTEA #1401 and #1399, which the author accepted on 2026-12-05
  (ADR-D67, decision 16) with one change, `theme_count` for the theme mass's count of themes: 45 names
  new to the model, 19 of #1401 and 26 of #1399. It adds one accepted card, the standardised residue
  words (`standardised_residue_words`), which #1401 proposed with its definition: a protein's
  frequencies of its words of five residues of the 20 standard amino acids, each word standardised by its
  mean and standard deviation over one photo's member sequences (the word statistics, stored once per
  photo under their sha256), and two proteins as near as the exact cosine of their standardised
  frequencies, counted from their sequences at the search, with no bank and no stored vector (ADR-D71).
  No public page shows it, so it is labelled in English and Spanish, as the residue word fingerprint
  is. The card holds the names
  of #1401: the operation `compute_residue_word_statistics`; the receipt key
  `standardised_residue_words`, a key of the method's identity in the revision seal; the statistics'
  columns `word`, `holders`, `mean` and `standard_deviation`; the backend value
  `standardised-residue-words` and the `model_name` convention
  `standardised-residue-words/<sha256 of the declaration>`, with the declaration's keys
  `standard_deviation_offset`, `statistics_sha256` and `photo_manifest_sha256`; the store folders
  `residue-word-statistics/` and `standardised-residue-words/`; and the batch events
  `predict_go_terms_batch.residue_words_pool` (`references`, `entries`, `megabytes`) and
  `predict_go_terms_batch.residue_words` (`queries_without_population_words`, `pool_counted`,
  `counting_seconds`). On the embedding configuration, the storage of #1399: the columns
  `sequence_embedding.sparse_embedding` and `embedding_config.vector_storage` (also a field of the
  configuration's body and listings and a key of a bank's manifest) with its values `dense` and
  `sparse`, the checks `ck_sequence_embedding_one_vector` and `ck_embedding_config_vector_storage`, and
  the batch events of a configuration stored sparse, `predict_go_terms_batch.stored_sparse_pool`
  (`dimensions`) and `predict_go_terms_batch.stored_sparse` (`queries_with_an_empty_vector`,
  `pool_read`, `reading_seconds`); its review note now counts nine producer tags and says that two of
  them store no dense vector. On the lexicon bank, whose mass pass the lexicon theme mass copies into an
  embedding bank stored sparse, the names of that bank: the backend value `lexicon-theme-mass`, the
  `model_name` convention `lexicon-theme-mass/<sha256 of the declaration>`, the declaration's keys
  `theme_count` and `mass`, the manifest block `lexicon_theme_mass` with its keys `themes_held`,
  `most_themes_held`, `without_mass` and `without_mass_examples`, the shards' columns `themes` and
  `shares`, and the shard record's `mass_shard_sha256`; a review note asks whether the theme mass takes
  a card of its own. Spellings the model already records with the same meaning are named beside the new
  names and not repeated, among them `alphabet`, `word_length`, `cut_release`, `seconds`, `queries`,
  `md5`, `name`, `lexicon`, `lexicon_sha256`, `lexicon_bank_manifest_sha256`, `declaration`,
  `declaration_sha256` and `lexicon_bank`, the run record's key, which is the lexicon bank's identifier.
  Two spellings the model already recorded with another meaning are recorded again and are not counted
  as new: `mean`, the segment encoder's retrieval method, now also a column of the word statistics, and
  `entries`, the count of a UniRef50 sample's entries, now also the entries of a pool's rows.
  `statistics_sha256`, new to the model, also names a field of the embedding transform's search space
  in PROTEA's code, the space statistics' sha256. Three spellings beyond #1401's names list, the
  declaration's keys `standard_deviation_offset` and `photo_manifest_sha256` and the statistics'
  column `mean`, were accepted by the author on 2026-12-05 after this release's review.
- Version 0.2.19 records the names of PROTEA #1406, the fused exact cosine (ADR-D73), which the author
  accepted on 2026-12-06 (ADR-D67, decision 16): 68 spellings in 15 where labels, 55 of them new to the
  model, among them the four its names gate flagged (`fused_exact_cosine`, `weights_pick`, `weight` and
  `last_release_read`). The fused exact cosine is one embedding configuration whose search adds its
  components' exact cosines by weight, the sum of `w_i * cosine_i`, in one pass of protea-method's
  `fused_cosine.fused_unified_knn`, with no vector of its own: components stored dense, stored sparse
  (the lexicon theme mass) and the standardised residue words, which no dense bank can hold. Its names
  are recorded on the weighted cosine fusion card, the same weighted sum of cosines written as one bank,
  whose new review note asks whether the fused exact cosine takes a card of its own. They are: the
  backend value `fused-exact-cosine` and its constant `FUSED_EXACT_COSINE_BACKEND`; the `model_name`
  convention `fused-exact-cosine/<sha256 of the declaration>`; the store folders `fused-exact-cosine/`
  and `fused-exact-cosine-weight-pick/`, the second proposed by the pull request's plan for the weight
  pick's records; the declaration's keys `components` and `weights_pick`, a component's key `weight`,
  the kind `stored-sparse` and the weight pick's keys `record_sha256` and `last_release_read`; the
  receipt key `fused_exact_cosine`, a key of the method's identity in the revision seal; the batch
  events `predict_go_terms_batch.fused_exact_cosine_pool` and
  `predict_go_terms_batch.fused_exact_cosine` with the field `queries_with_a_zero_vector`; the operation
  category's tuning fields `batch_worker_memory_gigabytes` and `exact_pool_memory_share`; and the code
  names of the module `protea.core.fused_exact_cosine` and its command line, of the fused search, of the
  exact cosine path's shared pieces (aspect-separated retrieval among them) and of the leakage guard's
  one reading of an encoding's training cut (`encoding_training_cut`). The three flags of the module's
  command line, `--component` (`KIND=WEIGHT[@CONFIG]`, repeated once per component),
  `--pick-record-sha256` and `--last-release-read`, were not in the names list; the author accepted them
  on 2026-12-06 after it, and they are recorded in a where label of their own on the same card.
  Spellings the model already records with the same meaning are named beside the new names and not
  repeated, among them `kind`, `dense`, `standardised-residue-words`, `embedding_config_id`, `alphabet`,
  `word_length`, `standard_deviation_offset`, `model_name`, `declaration_sha256`, `references`,
  `megabytes`, `seconds`, `pool_read` and `reading_seconds`. Two spellings the model already recorded
  with another meaning are recorded again and are not counted as new: `components`, the model's own
  components, now also a fused declaration's, and `record_sha256`, the UniRef50 extract's record in a
  sample's `prepare.json`, now also the weight pick's record. The lists of code names name every code
  name the author accepted, eleven of them spellings the model already records on other cards
  (`BACKEND`, `WORDS`, `Part`, `component`, `declaration`, `declaration_sha256`, `model_name`,
  `configuration`, `configuration_recipe`, `configuration_id` and `resolve`), as the residue word
  fingerprint's and the weighted cosine fusion's lists do; they are not counted as new.
- Version 0.2.20 records the names of PROTEA #1409 on the code revision card. A memoized writer now
  hands back a stored prediction set only when the running code wrote it, the same `code_revision` and
  `dependency_revisions` the method seal compares; otherwise it runs again and writes a set that records
  the running revision. The author accepted its three stored names on 2026-12-06 (ADR-D67, decision
  16): `same_revision`, the field of a job's result and of the writer's reuse event that says which
  revision fields the handed-back set shares with the running code; `sets_not_reused`, the field of a
  job's result and of the writer's `.done` event that names, on a rerun, the newest ten stored sets of
  the same request that other code wrote; and `differs_in`, the key of each of its entries naming the
  revision fields that differ. The entries reuse spellings the model already records
  (`prediction_set_id`, `code_revision`, `dependency_revisions`). The pull request's 18 code names, in
  `protea/core/method_write.py`, `protea/core/code_revision.py` and its test module, were accepted in
  bulk under the author's rule of 2026-12-04, the list left for his review; they are recorded in a where
  label of their own on the same card. 21 names in 4 where labels, all new to the model.
- Version 0.2.21 records the names of PROTEA #1411 on the code revision card. The stale job reaper
  now settles, at its next pass, a RUNNING job whose claiming process is gone: a kill at the unit's own
  memory limit fails the job at once, and any other death re-queues it within the lease path's budget.
  The author accepted its six stored names on 2026-12-06 (ADR-D67, decision 16), with #1408 before the
  worker-death check moved to #1411: the `job.started` keys `pid`, `process_start_ticks`, `boot_id` and
  `pid_namespace`, which name the process that claimed the job; the error code `worker_died`; and the
  job event `job.worker_died`. The pull request's 29 public code names, in
  `protea/workers/worker_process.py`, `protea/workers/worker_died.py`, `protea/workers/stale_job_reaper.py`,
  `protea/workers/base_worker.py` and its test module, were accepted in bulk under the author's rule of
  2026-12-04, the list left for his review; private helpers are not recorded. 35 names in 4 where
  labels, all new to the model.
- Version 0.2.22 adds the card of co-annotation from known GO terms and records the names of the
  platform's deploy 14. The card is the native source for partial knowledge of PROTEA #1414, after
  King, Foulger, Dwight, White and Roth (2003): per aspect, a target's known leaves at t0 read as
  evidence for its new GO terms over the population's closed states at t0, the target left out of its
  own counts. The author accepted the concept, its operation `run_co_annotation`, its payload fields
  `join` and `shrinkage`, the join's value `noisy_or` and the card's names in bulk on 2026-12-07
  (decision 3), and its calibration source kind `co_annotation` on 2026-12-08. Its labels spell the
  proposed name's "terms" as "GO terms", the one meaning the model gives the word; the id keeps the
  proposed spelling. On 2026-12-08 he accepted the stored names of #1415 (`restoration_before_the_map`,
  on the regime calibration card, where `rows_read` keeps its name and now counts the stored rows),
  #1417 (`keep_raw_order_within_blocks` and the map key `ends`, on the same card) and #1419 (the axis
  `gain_origin` and its bands `graph_only`, `new_annotation` and `not_partial_knowledge`, with an event
  key, on the stratum card; the column `window_placement_target.graph_only_aspects`, its check, two
  result keys and a job event on the closest identity card, beside the placement), and in bulk, under
  his rule of 2026-12-04, the code names of #1414 to #1417, #1419 and #1420, of #1421's stage boards in
  the web (routes, anchors, components, board keys, the front page's summary keys and message keys, on
  the literature ladder card) and of the ladder's toy driver, the lists left for his review. #1418 adds
  only a private helper; private helpers are not recorded. 351 names in 35 where labels; 308 of the
  distinct names are new to the model.
- Version 0.2.23 records two more choices of the regime calibration that PROTEA #1423 declares in
  the ladder declaration, each picked by `pick_on_fitting_windows` and confirmed on its rung:
  `co_annotation_reading`, the reading of co-annotation from known GO terms (its join and its
  shrinkage), and `order_within_blocks`, a calibration that keeps the raw order within its maps'
  blocks against the plain one. The author accepted both on 2026-12-08 for stage S8; they join
  the card's list of accepted choice labels. The pull request's code names, its test class and three
  tests, are recorded in bulk under his rule of 2026-12-04, the list left for his review. 6 names in
  2 where labels, all new to the model.
- Version 0.2.24 records the names of protea-contracts #58, release 2.0.0 (feature schema `v7`, 135
  columns): the nine source feature families of the trees over the sources, their 57 columns and the
  declared values of `maximum_winner`, on the card of the reranker over sources, with the module's two
  code names; and `whiten_above_storage_noise`, the sixth search-space transform, which the space
  statistics justify in 11 of the 17 bank configurations PROTEA recorded. The author accepted them on
  2026-12-09 in one addendum. 83 names in 6 where labels.
- Version 0.2.25 adds the card of the stratum mixture, the ladder's third learned combiner, at rung 13
  (order 190, after the world model and before the coverage guarantee), with the names of PROTEA #1424:
  its concept, method code, pin role and weights kind, accepted on 2026-12-08; its operations, payload
  fields, document and table keys, stratum spellings, parquet columns and store key, accepted on
  2026-12-09; and its code names in bulk under the author's rule of 2026-12-04, the list left for his
  review. The table's header names the fold assignment `fold_assignment_digest`, the digest the
  calibration's records already use, never the retired `fold_digest`. It also records four names of
  PROTEA #1427 on the card of the reranker over sources (`feature_sources`, `objective`, `group`,
  `best_bits`), with its weights kind and store prefix, accepted on 2026-12-09. 190 names in 20 where
  labels, 135 of them new to the model.
- Version 0.2.26 records the names of PROTEA #1427's native apply of the trees over the sources on a
  window, on the card of the reranker over sources: its operation and payload, the kinds it reads, its
  event, the keys of what it wrote (among them `column_coverage`, which the fit's document also keeps),
  and the code names of the apply and of the reading it shares with the export. The author accepted
  them in bulk on 2026-12-09, under his rule for the apply's names composed of names the model
  records; the list is left for his review.
- Version 0.2.27 records the names stage S8 of the literature ladder stores: the sub-source labels of
  its new members (13, on the card of the regime calibration), the candidate labels of its picks on
  the fitting windows (the co-annotation reading's six and the order within blocks' two), and the
  weights names of its readings (17), rung 7's groups (16), rung 8's maxima (21) and rung 9's ranker.
  They are accepted in bulk under the author's rule of 2026-12-09 for names composed of names the
  model records; the list is left for his review. One reading name, whose arm key carries the token
  k5 the model does not record, waits for his word.
- Version 0.2.28 records rung 11a's two comparators, which PROTEA #1428 fits as rules of the
  calibrated maximum (GOLabeler's ensembles over every calibrated sub-source of a stack): the rule
  values `weighted_vote_by_out_of_fold_average_precision` and `consensus`, which the author accepted as
  spelled on 2026-12-09, on the card of the calibrated maximum and, as the ladder declaration's labels
  of the comparators, on the card of the reranker over sources; the key of the fit's record that holds
  a weighted vote's average precisions (`average_precisions`); and the rules' code names, accepted in
  bulk under the author's rule of 2026-12-04, the list left for his review.
- Version 0.2.29 records the declared coverage of a prediction set, which PROTEA #1430 adds to the
  evaluator: the knowledge categories a set declares it writes rows for (`covered_knowledge_categories`,
  which co-annotation from known GO terms declares as limited and partial knowledge), the results key and
  the readers' label of a setting recorded outside that coverage
  (`knowledge_categories_outside_the_declared_coverage`, `outside_the_declared_coverage`), its job events and
  its code names, all accepted by the author on 2026-12-09.
- Version 0.2.30 records the trees over the sources fitted on a cluster and read back, which PROTEA #1446
  adds, on the card of the reranker over sources: the payload field that names a cluster fit's folder
  (`trees_dir`), accepted by the author on 2026-12-10; the stage's modules, command line, job and success
  line, the files of a fit's folder and the keys of its record, the weights document's key and the job
  event that name the run (`cluster_fit`), and the code names; and the job events of PROTEA #1445 that
  report a fit's progress (`fit_reranker_over_sources.curve` and `.fold`), with their code names, those
  accepted in bulk under the author's rule of 2026-12-04, the list left for his review.
- Version 0.2.31 records the names of the platform's deploy 18, under the same rule. On the same card,
  the pin role under which the trees' fitted method pins their weights (`reranker-over-sources`), which
  PROTEA #1447 adds to the roles by which a set is read at the thresholds its own fit declared, and the
  trees' fitted method code (`reranker-over-sources-<12 hex of the content digest>`). On the card of the
  supervised head, the label rule by evidence group of PROTEA #1432
  (`own_graph_cut_state_by_evidence_group`, its vocabulary rule, its group column, the keys of its label
  record and the names of its mask columns, `<evidence group>:<aspect>`); the event of PROTEA #1437 that
  reports each part of the labels an export reads (`export_head_training_set.part`) and the record of how
  the members of a training set by evidence group were drawn (`drawn`); the field of PROTEA #1438 that
  names the group whose block an apply scores (`evidence_group`), the method codes of the blocks
  (`multilayer-perceptron-truth` and five more, with their short names) and each label rule's canonical
  population (`every-annotated-member`, `every-experimental-member`); the names of PROTEA #1439 for any
  other training population (`sample-<size>-<8 hex of the declaration digest>`,
  `members-<8 hex of the declaration digest>`); and the six labels of PROTEA #1448 that name a reading of
  each block (`multilayer_perceptron_truth` and five more). On the card of the donor pool breadth, the
  flag rule fields of a declared set of photo members (`any_of`, `all_of`, `none_of`), payload fields
  since PROTEA #1314, whose digest names a head's training population since PROTEA #1439. On the card of
  the stratum mixture, its one choice of PROTEA #1440 (`mixture_members`, also an accepted choice label
  of the ladder declaration) with its code names, and the kinds of PROTEA #1450 it takes a member from
  (`MEMBER_KINDS`), the trees over the sources among them. On the card of the own-annotation ranker, its
  image-run method named by its fit, of PROTEA #1449
  (`own-annotation-ranker-<12 hex of the content digest>-container`, its short name, the fit's code, the
  store key of a bundle input and `refuse_another_fit`); the fixed code that PROTEA #1385 recorded, its
  short name and its store key become deprecated names.
- Version 0.2.32 records the names of the platform's deploy 19, under the same rule. On the card of the
  annotation world model, PROTEA #1455's seven losses (`centroid`, `decoding`, `latent`, `reconstruction`,
  `term_codec`, `readback`, `slot_gaussianity`), the labels of a reading of rung 12c
  (`text_and_ontology`, `latent_loss_weight_0_25`, `latent_loss_weight_0`), the training set's files,
  columns, record keys and store key (`world-model-training/<cut>/<manifest sha256>/<file>`), its job
  event, the bundle's document (`world-model.json`) and keys, the fit's criteria, setting and record
  (`world_fit.json`), and the export's code names; its two choices, `term_code_sources` and
  `latent_loss_weight`, join the accepted choice labels of the ladder declaration. On the cards of the GO
  term codes and of their signal subspace, PROTEA #1456's identity keys (`archived_obo_sha256`,
  `construction`), document key, arrays, whitening record keys and rule values, and the web's label of
  `term_ontology_vectors`; and PROTEA #1457's manifest entry keys, payload field (`term_codes_dir`),
  meta key, weights name (`term-codes-<source, hyphenated>-<cut>`), job events, build files, command line
  and cluster arguments. On the card of the supervised head, PROTEA #1458's base part of a method code
  (`ankh-base-1022-tokens`) and the two heads' codes on that base. On the card of the evidence tokens,
  PROTEA #1459's payload fields, photo columns, token families, the class `extra:other_neighbour_donors`,
  files, store key, columns, manifest keys and job event. On the cards of the regime calibration, the
  calibrated maximum and the stratum mixture, PROTEA #1460's payload fields (`export_inputs`, `fit_dir`,
  `reproduces_weights_id`), job events, files, store key (`fit-inputs/...`), record keys, modules,
  command line, job and success line (`CALIBRATION_FITTED`). On the cards of the count map, the stratum
  mixture, the prediction explanation and the model weights, the explanations computed on request of
  PROTEA #1462, #1463 and #1464: the reading-inputs file's columns, the code digests in the evidence
  files' metadata, the fields, parameter and statuses the explanation route serves, the keys of
  `explained_by`, and the route of a weights row's document.
- Version 0.2.33 records the rest of the names of the platform's deploy 19, under the same rule. On the
  card of the regime calibration, what PROTEA #1460 added to the three fits through a cluster file stage
  after its review: the stage record's `code_closure` (every `protea/` file the stage loaded, with its
  sha256, and one sha256 over them, which the platform's read holds to its own checkout), the run
  environment's `numpy_blas`, the keys of `cluster_fit` `code_closure_sha256` and
  `served_model_largest_gap`, and the module `protea.core.calibration_files.served`, which holds the
  model a fit serves to the rows it was fitted on; on the card of the stratum mixture, the table
  header's `cluster_fit`, which names the cluster run of a table read back instead of `code_revision`.
  On the card of the prediction set, PROTEA #1466's `stored_form`, the form a set's rows are stored in,
  which its detail serves (`wide`, `compact` or `both`, null while the set holds no rows), and the wide
  export's refusal (409) of a set stored in the compact form, of a set holding both forms and of a set
  still being written (`wide_export_refusal`, `still_being_written`), with the code names, web names and
  test files its body lists. On the card of the annotation world model, `binding_only_function` is
  described by the platform truth's binding rule (`binding_and_ancestors_t1`: protein binding and its
  ancestors, a descendant being real function), which PROTEA #1455 now applies in place of the
  laboratory's. On the same card, the world model's second half. PROTEA #1469 fits it on a cluster
  from an export: the stage's command line (`python -m protea.core.world_model.build`), its argument
  `TERM_CODES_DIR`, the part values `inner:<f>` and `inner:<a>-<b>` and its success line
  `WORLD_MODEL_DONE`; its modules; its files (`parity-scores.parquet`, `sample.json`,
  `inner/<part>.json`) and the keys of `world-model.json` (`bounds`, `inner_criteria`, `pooled_choice`,
  `parity_scores`, `twins.targets_with_a_twin_by_category`); and the export's payload fields
  (`donor_set_id`, `term_codes_weights_ids`), files (`donors.parquet`, `earlier_states.parquet`,
  `neighbours.parquet`), columns and manifest keys (`neighbours.silent_donors`,
  `targets.declared_population`). PROTEA #1470 loads, applies and runs it in an image: the load's
  payload field `world_model_dir`, the image-run method `annotation-world-model-container`, the store
  folder `world-model/<cut>/<sha256>/`, the bundle's files (`export-manifest.json`, `term-codes.npz`,
  `vectors.parquet`, `embedding.json`), a weights meta key, the modules, the job events and a recipe
  key. The code names both bodies list are recorded; names no report listed are marked in their
  where labels. On the cards of the rungs, the ladder labels the full run may need, which PROTEA #1467
  declares before the final revision. On the neighbourhood vote (rung 4), the labels at depth 60, one
  per scoring (`depth_60_embedding_only` and four more), the depth criterion's contingency, and the
  fifth scoring `kernel_fraction_fitted_bandwidth`: the kernel fraction under a bandwidth fitted on the
  fitting windows, which a scoring configuration names in its params block `kernel_fraction`
  (`bandwidth`; `fitted_on`, windows spelt `<start cut>-<end cut>` that close at or before cut 211; and
  `max_k_position` or `max_sequence_rank`, the depth it was fitted at), with the module
  `protea.core.operations._kernel_bandwidth` and the code names its body lists. On the homology vote
  (rung 2b), `top_hit_identity` as the homology variant's first candidate; on the nearest neighbour
  (rung 3), the literal `experimental_truth_depth_3`, the experimental donors' literal at three
  neighbours. And the labels of the comparisons reported and never adopted: `literal_against_recipe`
  on GO term frequency and on own annotations (rungs 0 and 1), `fantasia_literal_against_ours` on the
  nearest neighbour, and `<model label>_whiten_against_raw`, a model's whitened reading against its
  raw one, on the recipe across language models (rung 6b).
- Version 0.2.34 adds the concepts of the knowledge-state data model, which the author accepted on
  2026-12-14, with the names PROTEA's first train for it stores, accepted in bulk under the same rule.
  Nine cards: the knowledge presence store (`knowledge_presence_store`: every annotation key ever seen
  in the snapshots of an instance up to its mark, with one presence bit per snapshot, built on a
  cluster as a file stage named by its manifest's sha256 and declared on the platform as a set,
  ADR-D74), the knowledge snapshot (`knowledge_snapshot`), the lookback lattice (`lookback_lattice`),
  the release series (`release_series`), the observation mask (`observation_mask`), the knowledge event
  (`knowledge_event`), the removal cause (`removal_cause`), the evidence action (`evidence_action`) and
  the transition horizon (`transition_horizon`). PROTEA #1473, the series wrapper: the release lists
  under `deploy/cluster/release_lists/`, their columns and roles (`lattice`, `series`,
  `back_extension`, `loaded_photo`), the jobs `cut_photo_truth_series.sh` and
  `fetch_release_series.sh` with their arguments, environment and success lines, the snapshot manifest
  `snapshot.json`, and a snapshot's secondary-accession pass (`secondaries.tsv`,
  `protein_existence.tsv`, `secondaries.json`, the merge identity and its fallback
  `accession_chains_only`). PROTEA #1474, the store: the package `protea.core.knowledge_presence` and
  its modules; the cluster stage `knowledge_presence.sh` and its success line
  `KNOWLEDGE_PRESENCE_BUILT`; the folder `knowledge-presence/<mark>/<manifest sha256>/` and its files
  (`keys.parquet` with its presence words `presence_low` and `presence_high`, `members.parquet`,
  `snapshots.parquet`, `support.parquet`, `reference_fanout.parquet`) and their columns; the
  manifest's keys and the reasons it refuses a store; and the vocabulary of the events: `gain`,
  `censored`, `flicker`, `recoded`, `evidence_upgrade` and `evidence_downgrade`, the origins of a gain
  (`merged_in`, `new_assertion`, `group_upgrade`, `negation_lifted`, `group_downgrade`, `unexplained`,
  and `graph_only` in the window frame) and its kinds (`first_appearance`, `reassertion`), the causes
  of a loss (`protein_left`, `protein_merged`, `sequence_changed`, `negation`, `group_change`,
  `retraction`, with the flag `left_membership`), the action's fields and the horizon's, with its
  bands (`hole`, `within_half_a_year`, `within_two_years`, `beyond_two_years`). PROTEA #1475, the
  store as a declared set: the tables `knowledge_presence_set` and `knowledge_presence_snapshot`, their
  columns and checks, the key rule, and the loader `load_knowledge_presence` with its payload field,
  job events and result keys. PROTEA #1476, its consumers: the world model export's form `presence`
  (payload fields `form`, `presence`, `knowledge_presence_set_id` and `transition_panel_share`; files
  `direct_rows.parquet`, `states_by_group.parquet`, `history.parquet` and `transitions.parquet`; the
  column `held_at_cut`; manifest and calibration keys; the cluster argument `PAST`), and the two
  readings before any fit, `check_presence_against_window_truth` and `measure_knowledge_transitions`,
  with their files, causes, buckets, populations and blocks. The knowledge transition is re-pointed to
  ADR-D74, which adopts ADR-D56's principles and supersedes its tables for the world model; the file
  stage names the two new stages; and the rebuilt past of a cut, the export's default form `dates`, is
  marked for retirement at the cleanup, with the names PROTEA #1472 gave it: the rule
  `earliest_annotation_dates`, its module and the calibration record's block `dating`.
- Components and relations are defined in the schema and not filled yet.

## What is here

| Path | What it is |
|---|---|
| `schema/protein_function_prediction_semantic_model.yaml` | The LinkML schema, the only source of the structure. |
| `data/concepts.yaml` | The concepts, the only source of the content. |
| `generated/` | JSON Schema, OWL in Turtle, Pydantic classes and the SKOS concept scheme, built from the two sources. |
| `docs/glossary.md` | The glossary, built from the concepts. |
| `scripts/build.py` | Builds everything under `generated/` and the glossary. |
| `scripts/names_absent_from_the_model.py` | Reports the names PROTEA's code uses that the model does not record; a report, not a gate. |
| `tests/` | The checks run locally and in CI. |

Nothing under `generated/` or `docs/glossary.md` is edited by hand: change the schema or the
concepts and rebuild.

## The model in brief

- **First ring.** Concept (`skos:Concept`), component and relation. The model itself is a
  `skos:ConceptScheme`.
- **Reserved words.** *Ontology* names only the Gene Ontology and *term* names only a GO term.
  A test refuses any other use in labels, names and definitions.
- **One card per concept.** Identifier, status, English label, candidate names and, once
  accepted, the canonical name; top category; definition; values and examples when it has
  them; the names it has today and where; its equivalent outside the project; and the names
  it retires.
- **English only.** Everything is in English except the labels of the user interface's other
  locales: the Spanish label of every concept and, for the concepts public pages show, a German,
  a Portuguese and a Chinese label. The names a concept has today are quoted verbatim, whatever
  their language, because they are the record of what has to be renamed.

## Build and check

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv sync --frozen                  # the pinned tools: LinkML 1.12.1 and pytest
uv run python scripts/build.py    # rebuild generated/ and docs/glossary.md
uv run pytest                     # lint, validation, reserved words, generated files up to date
```

The names report reads one revision of PROTEA, parsing its code without importing it, and prints
by kind (operations, payload fields, weights kinds, tables, columns, declared keys and declared
values) the names the code uses that the model does not record, with counts. It leaves out the
platform's account and job tables and the columns only they use, which the author decided on
2026-11-30 stay out of the model, and says how many names that is. It exits 0 whatever it finds:

```sh
uv run python scripts/names_absent_from_the_model.py --protea ../PROTEA --ref origin/develop
```

CI runs the same checks on every pull request and on `main`, and refuses commit messages or
pull request bodies that carry AI attribution lines.

## Identifiers

Concept URIs live under `https://w3id.org/protein-function-prediction-semantic-model/`. The
redirect is not registered yet, so they identify concepts but do not resolve.

## License

Released into the public domain under the [Unlicense](LICENSE), like the rest of the stack.
