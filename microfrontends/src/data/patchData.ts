export interface DiagnosticStage {
  id: string;
  step: string;
  title: string;
  module: string;
  status: 'Implemented' | 'Partial' | 'Broken';
  summary: string;
  details: string[];
}

export const DIAGNOSTIC_STAGES: DiagnosticStage[] = [
  {
    id: 'scan',
    step: '01',
    title: 'Repository & Traceback Parsing',
    module: 'parser/scanner.py, import_parser.py, symbol_parser.py',
    status: 'Implemented',
    summary: 'Scans Python repositories and extracts AST symbols, imports, and structured stack frames.',
    details: [
      'RepositoryScanner walks non-ignored files using pathspec (.gitignore).',
      'ImportParser & SymbolParser use Python ast.parse() to extract classes, functions, async defs, and imports.',
      'TracebackParser parses standard Python tracebacks into ExceptionRecord and StackFrame objects.',
    ],
  },
  {
    id: 'graph',
    step: '02',
    title: 'Heterogeneous Incident-Code Graph',
    module: 'graph/graph_builder.py, graph/graph_store.py',
    status: 'Partial',
    summary: 'Constructs a NetworkX DiGraph linking files, symbols, and optional runtime incidents.',
    details: [
      'Node types: file, symbol, and incident; Edge types: DEFINED_IN, DEPENDS_ON, TRIGGERED_BY.',
      'Persisted to data/graphs/repo_incident_graph.json (257 nodes, 384 edges in current artifact; 0 incident nodes).',
    ],
  },
  {
    id: 'features',
    step: '03',
    title: 'Crash Clustering & Heuristics',
    module: 'features/cluster.py, heuristics.py, feature_mapper.py',
    status: 'Partial',
    summary: 'Provides SHA-256 stack trace fingerprinting and static exception severity weights.',
    details: [
      'CrashClusterer fingerprints exceptions by type + (file, function) frame tuples.',
      'FeatureMapper classifies paths into test, data_layer, interface, utility, or core; CrashClusterer & RCAHeuristics are not yet wired into CLI.',
    ],
  },
  {
    id: 'gnn',
    step: '04',
    title: 'PatchGNN Architecture',
    module: 'model/gnn.py, model/trainer.py',
    status: 'Broken',
    summary: 'Defines a 2-layer GCN (10,369 parameters) with an rca_head, but training loss is currently broken.',
    details: [
      'GCNLayer(128→64) + GCNLayer(64→32) + L2 norm + Linear(32, 1) rca_head.',
      'Current Trainer.train() contrasts consecutive/reversed node indices instead of graph edges or incidents; rca_head is untrained.',
    ],
  },
  {
    id: 'infer',
    step: '05',
    title: 'Diagnosis & Context Formatting',
    module: 'cli/commands.py, infer.py, memory/*',
    status: 'Partial',
    summary: 'CLI diagnose parses tracebacks directly; standalone infer.py uses degree-based re-ranking.',
    details: [
      'patch-ai diagnose prints stack frame tables and extracts triggering_file via TracebackParser.',
      'infer.py combines cosine search (with untrained QueryEncoder) and degree-based RelevanceScorer into JSON.',
    ],
  },
];

export interface PatchCapability {
  name: string;
  status: 'Implemented' | 'Partial' | 'Broken' | 'Placeholder' | 'Planned Only';
  module: string;
  description: string;
}

export const PATCH_CAPABILITIES: PatchCapability[] = [
  {
    name: 'Python AST & Traceback Parsing',
    status: 'Implemented',
    module: 'parser/',
    description: 'Extracts Python imports, classes/functions/methods, directory trees, and structured stack trace frames.',
  },
  {
    name: 'NetworkX Incident-Code Graph & Store',
    status: 'Implemented',
    module: 'graph/graph_builder.py, graph_store.py',
    description: 'Builds and persists directed graphs with file, symbol, and incident nodes using orjson.',
  },
  {
    name: 'CLI Scan & Traceback Diagnose',
    status: 'Implemented',
    module: 'cli/commands.py',
    description: 'patch-ai scan builds the code graph; patch-ai diagnose parses stack trace logs into Rich tables.',
  },
  {
    name: 'Synthetic Crash Dataset Generator',
    status: 'Implemented',
    module: 'train_dataset.py, dataset/generator.py',
    description: 'Generates synthetic Python exception tracebacks (50 records in data/dataset.json) for experimentation.',
  },
  {
    name: 'PatchGNN Training & RCA Scoring',
    status: 'Broken',
    module: 'model/trainer.py, model/gnn.py',
    description: 'Trainer uses index-order contrast rather than graph/incident supervision; rca_head and QueryEncoder are untrained.',
  },
  {
    name: 'RCA Recall Evaluation',
    status: 'Placeholder',
    module: 'eval_model.py',
    description: 'Currently outputs hardcoded demonstration numbers (0.78, 0.92, 0.97, 0.84) without running model evaluation.',
  },
  {
    name: 'Automated Patching & Watch CLI',
    status: 'Planned Only',
    module: 'README.md (roadmap)',
    description: 'Documented as patch-ai patch and patch-ai watch; watcher/ classes exist but are disconnected and no patch generator exists.',
  },
];

export const PATCH_LIMITATIONS = [
  {
    title: 'PatchGNN Training Objective Is Non-Functional',
    detail:
      'model/trainer.py computes contrastive loss between consecutive node indices (embeddings[:-1] - embeddings[1:]) and flipped indices, ignoring graph edges and ExceptionRecord nodes. PatchGNN.rca_head is never trained.',
  },
  {
    title: 'Evaluation Script Prints Mock Metrics',
    detail:
      'eval_model.py does not load model.pt or file_embeddings.npy; it prints hardcoded Recall@1/3/5 and MRR values for demonstration.',
  },
  {
    title: 'Untrained QueryEncoder & Unused Checkpoint Flag',
    detail:
      'infer.py accepts --checkpoint but never loads it, instantiates an untrained QueryEncoder, and falls back to np.random.randn embeddings when .npy is missing.',
  },
  {
    title: 'Disconnected Watcher & Unimplemented Patch Generation',
    detail:
      'TelemetryWatcher, DiffTracker, and GraphUpdater exist in watcher/ but are not wired into cli/main.py. No automated code-patching module or patch-ai patch command is implemented.',
  },
];

