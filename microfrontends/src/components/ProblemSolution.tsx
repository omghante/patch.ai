import React from 'react';
import { AlertCircle, Wrench } from 'lucide-react';

export default function ProblemSolution() {
  return (
    <section id="about" className="py-20 bg-white border-b border-slate-200/80">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl mb-12">
          <h2 className="font-heading text-2xl sm:text-3xl font-bold text-slate-950 tracking-tight">
            Why Patch.ai Exists
          </h2>
          <p className="mt-3 text-slate-600 leading-relaxed">
            Designed as the runtime reliability counterpart to ReeCall.ai, Patch.ai explores how
            exception stack traces can be linked directly to static code topology.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <div className="rounded-2xl border border-slate-200 bg-slate-50/50 p-7 space-y-4">
            <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-600">
              <AlertCircle className="w-4 h-4 text-slate-500" />
              The Problem
            </div>
            <h3 className="font-heading text-xl font-semibold text-slate-950">
              Stack Traces Lack Architectural Context
            </h3>
            <p className="text-sm text-slate-600 leading-relaxed">
              Raw exception logs show where a crash surfaced, not how symbols, imports, and upstream
              modules interact around the failing frame. Correlating runtime failures with code
              structure manually slows down root-cause analysis.
            </p>
          </div>

          <div className="rounded-2xl border border-[#D9E0C9] bg-[#F4F6EE]/50 p-7 space-y-4">
            <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-[#3F4E26]">
              <Wrench className="w-4 h-4 text-[#3F4E26]" />
              Current Implementation Scope
            </div>
            <h3 className="font-heading text-xl font-semibold text-slate-950">
              AST + Traceback Parsing + IncidentGraph
            </h3>
            <p className="text-sm text-slate-600 leading-relaxed">
              Today, Patch.ai implements Python AST parsing (<code className="text-xs bg-white px-1.5 py-0.5 rounded border border-[#D9E0C9]">ImportParser</code>,{' '}
              <code className="text-xs bg-white px-1.5 py-0.5 rounded border border-[#D9E0C9]">SymbolParser</code>), traceback extraction (<code className="text-xs bg-white px-1.5 py-0.5 rounded border border-[#D9E0C9]">TracebackParser</code>),
              and NetworkX graph storage. Neural RCA training and automated patching remain early-stage.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}

