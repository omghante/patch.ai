import React from 'react';
import { ArrowRight, GitBranch, ShieldAlert, TerminalSquare } from 'lucide-react';

export default function Hero() {
  return (
    <section className="relative bg-white border-b border-slate-200/80 overflow-hidden">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-16 sm:py-24">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
          <div className="lg:col-span-7 space-y-6">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-[#F4F6EE] border border-[#D9E0C9] text-[#3F4E26] text-xs font-medium">
              <span className="w-1.5 h-1.5 rounded-full bg-[#3F4E26]" />
              v0.1.0 Alpha · Incident-Code Graph Prototype
            </div>

            <h1 className="font-heading text-4xl sm:text-5xl font-bold tracking-tight text-slate-950 leading-[1.12]">
              A lightweight neural intelligence project for{' '}
              <span className="text-[#3F4E26]">code reliability and root-cause analysis.</span>
            </h1>

            <p className="text-base sm:text-lg text-slate-600 leading-relaxed max-w-2xl">
              Patch.ai combines Python AST symbol extraction, stack trace parsing, and a
              heterogeneous NetworkX Incident-Code Graph with an experimental 10,369-parameter{' '}
              <code className="text-xs bg-slate-100 px-1.5 py-0.5 rounded">PatchGNN</code>{' '}
              architecture to investigate how runtime failures map back to source code.
            </p>

            <div className="flex flex-wrap items-center gap-3 pt-2">
              <a
                href="#architecture"
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-lg bg-[#3F4E26] text-white text-sm font-medium hover:bg-[#2F3B1C] transition-colors shadow-xs"
              >
                Inspect Architecture
                <ArrowRight className="w-4 h-4" />
              </a>
              <a
                href="https://github.com/om-ghante/patch.ai"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-lg border border-slate-300 bg-white text-slate-800 text-sm font-medium hover:border-[#3F4E26] hover:text-[#3F4E26] transition-colors"
              >
                <GitBranch className="w-4 h-4" />
                View Source on GitHub
              </a>
            </div>

            <div className="grid grid-cols-3 gap-4 pt-6 border-t border-slate-200/80 max-w-lg">
              <div>
                <div className="font-heading text-xl font-semibold text-slate-950">10,369</div>
                <div className="text-xs text-slate-500">PatchGNN Parameters</div>
              </div>
              <div>
                <div className="font-heading text-xl font-semibold text-slate-950">257 / 384</div>
                <div className="text-xs text-slate-500">Graph Nodes / Edges</div>
              </div>
              <div>
                <div className="font-heading text-xl font-semibold text-slate-950">3 / 3</div>
                <div className="text-xs text-slate-500">Passing Unit Tests</div>
              </div>
            </div>
          </div>

          <div className="lg:col-span-5">
            <div className="rounded-2xl border border-[#D9E0C9] bg-white p-6 shadow-sm">
              <div className="flex items-center justify-between mb-4">
                <span className="text-xs font-mono font-medium text-[#3F4E26] bg-[#F4F6EE] px-2.5 py-1 rounded-md border border-[#D9E0C9]">
                  graph/graph_builder.py · IncidentGraph
                </span>
                <span className="text-xs text-slate-500 font-mono">nx.DiGraph</span>
              </div>

              <svg viewBox="0 0 380 265" className="w-full h-auto" role="img" aria-label="Patch.ai Heterogeneous Incident-Code Graph">
                <defs>
                  <marker id="arrow-olive" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
                    <path d="M 0 1 L 10 5 L 0 9 z" fill="#3F4E26" />
                  </marker>
                </defs>

                {/* Edges */}
                <line x1="95" y1="70" x2="210" y2="118" stroke="#3F4E26" strokeWidth="1.75" markerEnd="url(#arrow-olive)" />
                <line x1="100" y1="205" x2="210" y2="140" stroke="#556B2F" strokeWidth="1.5" markerEnd="url(#arrow-olive)" />
                <line x1="255" y1="128" x2="310" y2="75" stroke="#94A3B8" strokeWidth="1.5" strokeDasharray="4 3" markerEnd="url(#arrow-olive)" />
                <line x1="255" y1="138" x2="310" y2="195" stroke="#94A3B8" strokeWidth="1.5" strokeDasharray="4 3" markerEnd="url(#arrow-olive)" />

                {/* Incident node */}
                <g>
                  <rect x="30" y="34" width="110" height="44" rx="10" fill="#FEF2F2" stroke="#DC2626" strokeWidth="1.5" />
                  <text x="85" y="53" textAnchor="middle" className="fill-red-900 text-[10px] font-mono font-semibold">inc:KeyError</text>
                  <text x="85" y="67" textAnchor="middle" className="fill-red-700 text-[8.5px] font-mono">TRIGGERED_BY</text>
                </g>

                {/* Symbol node */}
                <g>
                  <rect x="30" y="188" width="110" height="44" rx="10" fill="#F4F6EE" stroke="#556B2F" strokeWidth="1.5" />
                  <text x="85" y="207" textAnchor="middle" className="fill-slate-900 text-[10px] font-mono font-semibold">sym:get_user</text>
                  <text x="85" y="221" textAnchor="middle" className="fill-[#3F4E26] text-[8.5px] font-mono">DEFINED_IN</text>
                </g>

                {/* File node */}
                <g>
                  <circle cx="235" cy="130" r="30" fill="#F4F6EE" stroke="#3F4E26" strokeWidth="2" />
                  <text x="235" y="128" textAnchor="middle" className="fill-slate-950 text-[10.5px] font-mono font-semibold">api.py</text>
                  <text x="235" y="141" textAnchor="middle" className="fill-[#3F4E26] text-[8.5px] font-mono">file node</text>
                </g>

                {/* Dependency targets */}
                <g>
                  <rect x="296" y="42" width="70" height="36" rx="8" fill="#F8FAFC" stroke="#CBD5E1" strokeWidth="1.25" />
                  <text x="331" y="59" textAnchor="middle" className="fill-slate-700 text-[9px] font-mono">db.py</text>
                  <text x="331" y="70" textAnchor="middle" className="fill-slate-400 text-[7.5px] font-mono">DEPENDS_ON</text>
                </g>

                <g>
                  <rect x="296" y="182" width="70" height="36" rx="8" fill="#F8FAFC" stroke="#CBD5E1" strokeWidth="1.25" />
                  <text x="331" y="199" textAnchor="middle" className="fill-slate-700 text-[9px] font-mono">models</text>
                  <text x="331" y="210" textAnchor="middle" className="fill-slate-400 text-[7.5px] font-mono">DEPENDS_ON</text>
                </g>
              </svg>

              <div className="mt-4 pt-3 border-t border-slate-100 flex items-center justify-between text-xs text-slate-600">
                <span className="inline-flex items-center gap-1.5">
                  <ShieldAlert className="w-3.5 h-3.5 text-[#3F4E26]" />
                  Python AST + TracebackParser
                </span>
                <span className="inline-flex items-center gap-1.5 font-mono">
                  <TerminalSquare className="w-3.5 h-3.5 text-[#3F4E26]" />
                  patch-ai CLI
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

