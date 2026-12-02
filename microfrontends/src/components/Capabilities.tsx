import React from 'react';
import { PATCH_CAPABILITIES } from '../data/patchData';
import { Terminal } from 'lucide-react';

const STATUS_STYLES: Record<string, string> = {
  Implemented: 'bg-[#F4F6EE] text-[#3F4E26] border-[#D9E0C9]',
  Partial: 'bg-amber-50 text-amber-800 border-amber-200',
  Broken: 'bg-red-50 text-red-700 border-red-200',
  Placeholder: 'bg-orange-50 text-orange-800 border-orange-200',
  'Planned Only': 'bg-slate-100 text-slate-600 border-slate-200',
};

export default function Capabilities() {
  return (
    <section id="capabilities" className="py-20 bg-white border-b border-slate-200/80">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl mb-12">
          <span className="text-xs font-semibold uppercase tracking-wider text-[#3F4E26]">
            Implementation Matrix
          </span>
          <h2 className="mt-2 font-heading text-2xl sm:text-3xl font-bold text-slate-950 tracking-tight">
            Capabilities &amp; Verified Status
          </h2>
          <p className="mt-3 text-slate-600 leading-relaxed">
            Clear distinction between working parsers/graphs, broken neural components, placeholders, and roadmap items.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5 mb-12">
          {PATCH_CAPABILITIES.map((cap) => (
            <div key={cap.name} className="rounded-xl border border-slate-200 bg-white p-5 flex flex-col justify-between">
              <div>
                <div className="flex items-center justify-between gap-2 mb-3">
                  <span className={`text-xs font-medium px-2.5 py-0.5 rounded-full border ${STATUS_STYLES[cap.status]}`}>
                    {cap.status}
                  </span>
                  <span className="text-[11px] font-mono text-slate-400">{cap.module}</span>
                </div>
                <h3 className="font-heading font-semibold text-slate-950 text-base">{cap.name}</h3>
                <p className="mt-2 text-sm text-slate-600 leading-relaxed">{cap.description}</p>
              </div>
            </div>
          ))}
        </div>

        <div className="rounded-2xl border border-slate-200 bg-slate-50/70 p-6">
          <div className="flex items-center gap-2 text-sm font-heading font-semibold text-slate-950 mb-4">
            <Terminal className="w-4 h-4 text-[#3F4E26]" />
            Implemented CLI Commands (<code className="font-mono text-xs text-[#3F4E26]">cli/main.py</code>)
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs font-mono">
            <div className="bg-white rounded-lg border border-slate-200 p-3.5">
              <div className="text-slate-400 mb-1"># Scan repo &amp; save IncidentGraph</div>
              <div className="text-slate-900">patch-ai scan /path/to/python-repo</div>
            </div>
            <div className="bg-white rounded-lg border border-slate-200 p-3.5">
              <div className="text-slate-400 mb-1"># Parse stack trace log &amp; extract frames</div>
              <div className="text-slate-900">patch-ai diagnose /path/to/repo /path/to/trace.log</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

