import React, { useState } from 'react';
import { DIAGNOSTIC_STAGES } from '../data/patchData';
import { ChevronRight } from 'lucide-react';

const BADGE_CLASS: Record<string, string> = {
  Implemented: 'bg-[#F4F6EE] text-[#3F4E26] border-[#D9E0C9]',
  Partial: 'bg-amber-50 text-amber-800 border-amber-200',
  Broken: 'bg-red-50 text-red-700 border-red-200',
};

export default function HowItWorks() {
  const [activeId, setActiveId] = useState(DIAGNOSTIC_STAGES[0].id);
  const activeStage = DIAGNOSTIC_STAGES.find((s) => s.id === activeId) ?? DIAGNOSTIC_STAGES[0];

  return (
    <section id="architecture" className="py-20 bg-white border-b border-slate-200/80">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl mb-12">
          <span className="text-xs font-semibold uppercase tracking-wider text-[#3F4E26]">
            Diagnostic Pipeline
          </span>
          <h2 className="mt-2 font-heading text-2xl sm:text-3xl font-bold text-slate-950 tracking-tight">
            How Patch.ai Processes Code &amp; Traces
          </h2>
          <p className="mt-3 text-slate-600 leading-relaxed">
            Each stage below reflects its verified implementation status in the current repository.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          <div className="lg:col-span-5 space-y-2">
            {DIAGNOSTIC_STAGES.map((stage) => {
              const isActive = stage.id === activeId;
              return (
                <button
                  key={stage.id}
                  type="button"
                  onClick={() => setActiveId(stage.id)}
                  className={`w-full text-left px-4 py-3.5 rounded-xl border transition-all flex items-center justify-between ${
                    isActive
                      ? 'border-[#3F4E26] bg-[#F4F6EE] text-slate-950 shadow-xs'
                      : 'border-slate-200 bg-white text-slate-700 hover:border-[#D9E0C9]'
                  }`}
                >
                  <div className="flex items-center gap-3">
                    <span
                      className={`text-xs font-mono font-semibold px-2 py-0.5 rounded ${
                        isActive ? 'bg-[#3F4E26] text-white' : 'bg-slate-100 text-slate-500'
                      }`}
                    >
                      {stage.step}
                    </span>
                    <span className="font-medium text-sm">{stage.title}</span>
                  </div>
                  <ChevronRight className={`w-4 h-4 ${isActive ? 'text-[#3F4E26]' : 'text-slate-400'}`} />
                </button>
              );
            })}
          </div>

          <div className="lg:col-span-7 rounded-2xl border border-slate-200 bg-white p-7 shadow-xs">
            <div className="flex flex-wrap items-center justify-between gap-2 pb-4 border-b border-slate-100">
              <span className="text-xs font-mono text-[#3F4E26] bg-[#F4F6EE] px-2.5 py-1 rounded-md border border-[#D9E0C9]">
                {activeStage.module}
              </span>
              <span className={`text-xs font-medium px-2.5 py-0.5 rounded-full border ${BADGE_CLASS[activeStage.status]}`}>
                {activeStage.status}
              </span>
            </div>

            <h3 className="mt-5 font-heading text-xl font-semibold text-slate-950">
              {activeStage.title}
            </h3>
            <p className="mt-2 text-sm text-slate-600 leading-relaxed">
              {activeStage.summary}
            </p>

            <ul className="mt-5 space-y-3">
              {activeStage.details.map((detail, i) => (
                <li key={i} className="flex items-start gap-2.5 text-sm text-slate-700">
                  <span className="mt-1.5 w-1.5 h-1.5 rounded-full bg-[#3F4E26] shrink-0" />
                  <span>{detail}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>
    </section>
  );
}

