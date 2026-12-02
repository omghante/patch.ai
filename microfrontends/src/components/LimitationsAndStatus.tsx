import React from 'react';
import { PATCH_LIMITATIONS } from '../data/patchData';
import { AlertTriangle, Compass } from 'lucide-react';

export default function LimitationsAndStatus() {
  return (
    <section id="limitations" className="py-20 bg-white border-b border-slate-200/80">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10">
          <div className="lg:col-span-8">
            <div className="mb-8">
              <span className="text-xs font-semibold uppercase tracking-wider text-[#3F4E26]">
                Engineering Transparency
              </span>
              <h2 className="mt-2 font-heading text-2xl sm:text-3xl font-bold text-slate-950 tracking-tight">
                Known Limitations &amp; Unfinished Work
              </h2>
              <p className="mt-3 text-slate-600 leading-relaxed">
                Patch.ai is an early prototype. The items below document exact gaps verified in the
                source code:
              </p>
            </div>

            <div className="space-y-4">
              {PATCH_LIMITATIONS.map((item) => (
                <div key={item.title} className="rounded-xl border border-slate-200 bg-white p-5">
                  <h3 className="font-heading font-semibold text-slate-950 text-base flex items-center gap-2 mb-2">
                    <AlertTriangle className="w-4 h-4 text-amber-600 shrink-0" />
                    {item.title}
                  </h3>
                  <p className="text-sm text-slate-600 leading-relaxed">{item.detail}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="lg:col-span-4">
            <div className="rounded-2xl border border-[#D9E0C9] bg-[#F4F6EE]/60 p-6 sticky top-24">
              <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-[#3F4E26] mb-3">
                <Compass className="w-4 h-4" />
                Development Status
              </div>
              <h3 className="font-heading text-xl font-bold text-slate-950">v0.1.0 · Alpha Prototype</h3>
              <p className="mt-2 text-sm text-slate-600 leading-relaxed">
                Static Python AST parsing, stack trace extraction, NetworkX graph persistence, and
                synthetic dataset generation are operational.
              </p>

              <div className="mt-5 pt-5 border-t border-[#D9E0C9] space-y-3 text-xs text-slate-700">
                <div className="flex justify-between">
                  <span>AST &amp; Traceback Parsers</span>
                  <span className="font-mono text-[#3F4E26] font-semibold">Working</span>
                </div>
                <div className="flex justify-between">
                  <span>PatchGNN Training Loop</span>
                  <span className="font-mono text-red-700 font-semibold">Broken</span>
                </div>
                <div className="flex justify-between">
                  <span>RCA Evaluation Suite</span>
                  <span className="font-mono text-amber-700 font-semibold">Placeholder</span>
                </div>
                <div className="flex justify-between">
                  <span>Auto-Patching (`patch`)</span>
                  <span className="font-mono text-slate-500 font-semibold">Planned</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

