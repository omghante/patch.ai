import React from 'react';

const SPECS = [
  { label: 'Model Class', value: 'PatchGNN (2-layer GCNLayer + rca_head)' },
  { label: 'Trainable Parameters', value: '10,369 (verified from data/checkpoints/model.pt, 44,221 bytes)' },
  { label: 'Dimensions', value: 'input_dim = 128 · hidden_dim = 64 · embed_dim = 32 · max_neighbors = 10' },
  { label: 'Graph Artifact', value: 'repo_incident_graph.json (257 nodes, 384 edges: 242 DEPENDS_ON, 142 DEFINED_IN)' },
  { label: 'Dataset Artifact', value: 'data/dataset.json (50 synthetic records, 7 exception types, 6 mock files)' },
  { label: 'Core Stack', value: 'Python 3.10+, PyTorch 2.0+, NetworkX 3.1+, NumPy, Click, Rich, orjson, Watchdog, Pathspec' },
  { label: 'Unit Test Suite', value: '3 / 3 passing (tests/test_parser.py, tests/test_graph.py)' },
];

export default function TechnicalSpecs() {
  return (
    <section id="specs" className="py-20 bg-white border-b border-slate-200/80">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl mb-10">
          <span className="text-xs font-semibold uppercase tracking-wider text-[#3F4E26]">
            Technical Specifications
          </span>
          <h2 className="mt-2 font-heading text-2xl sm:text-3xl font-bold text-slate-950 tracking-tight">
            Verified Parameters, Artifacts &amp; Stack
          </h2>
        </div>

        <div className="overflow-hidden rounded-2xl border border-slate-200 bg-white">
          <dl className="divide-y divide-slate-200">
            {SPECS.map((spec) => (
              <div key={spec.label} className="px-6 py-4 grid grid-cols-1 sm:grid-cols-3 gap-2 sm:gap-6">
                <dt className="text-sm font-medium text-slate-500">{spec.label}</dt>
                <dd className="sm:col-span-2 text-sm font-mono text-slate-900">{spec.value}</dd>
              </div>
            ))}
          </dl>
        </div>
      </div>
    </section>
  );
}

