import React from 'react';
import { ArrowUpRight, BookOpen, Box } from 'lucide-react';

export default function OpenSourceFooter() {
  return (
    <>
      <section className="py-16 bg-white border-b border-slate-200/80">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="rounded-2xl border border-[#D9E0C9] bg-[#F4F6EE]/50 p-8 flex flex-col md:flex-row md:items-center justify-between gap-6">
            <div className="max-w-xl">
              <h2 className="font-heading text-2xl font-bold text-slate-950">
                Open Source &amp; Artifacts
              </h2>
              <p className="mt-2 text-sm text-slate-600 leading-relaxed">
                Explore the Python parsers, NetworkX IncidentGraph builder, and experimental
                PatchGNN codebase on GitHub or inspect the v1 checkpoint on Hugging Face Hub.
              </p>
            </div>
            <div className="flex flex-wrap gap-3">
              <a
                href="https://github.com/om-ghante/patch.ai"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg bg-[#3F4E26] text-white text-sm font-medium hover:bg-[#2F3B1C] transition-colors"
              >
                <BookOpen className="w-4 h-4" />
                GitHub Repository
                <ArrowUpRight className="w-3.5 h-3.5" />
              </a>
              <a
                href="https://huggingface.co/omghante/patch.ai"
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 px-4 py-2.5 rounded-lg border border-[#D9E0C9] bg-white text-slate-800 text-sm font-medium hover:border-[#3F4E26] hover:text-[#3F4E26] transition-colors"
              >
                <Box className="w-4 h-4 text-[#3F4E26]" />
                HuggingFace Model
                <ArrowUpRight className="w-3.5 h-3.5" />
              </a>
            </div>
          </div>
        </div>
      </section>

      <footer className="py-10 bg-white">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-sm text-slate-500">
          <div className="flex items-center gap-2">
            <span className="font-heading font-semibold text-slate-950">
              Patch<span className="text-[#3F4E26]">.ai</span>
            </span>
            <span>·</span>
            <span className="font-mono text-xs">patchai.omghante.me</span>
          </div>
          <div className="text-xs text-slate-500">
            MIT License (pyproject.toml) · Created by Om Ghante · Part of the @ai-models ecosystem
          </div>
        </div>
      </footer>
    </>
  );
}

