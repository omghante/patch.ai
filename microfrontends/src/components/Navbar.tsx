import React, { useState } from 'react';
import { Menu, X, ArrowUpRight } from 'lucide-react';

export default function Navbar() {
  const [open, setOpen] = useState(false);

  const navLinks = [
    { label: 'About', href: '#about' },
    { label: 'Architecture', href: '#architecture' },
    { label: 'Capabilities', href: '#capabilities' },
    { label: 'Specs', href: '#specs' },
    { label: 'Limitations', href: '#limitations' },
  ];

  return (
    <header className="sticky top-0 z-50 w-full bg-white/95 backdrop-blur border-b border-slate-200">
      <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        <a href="#" className="flex items-center gap-2.5 group">
          <div className="w-8 h-8 rounded-lg bg-[#3F4E26] flex items-center justify-center shadow-xs">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <rect x="4" y="4" width="6" height="6" rx="1.5" stroke="#FFFFFF" strokeWidth="1.75" />
              <rect x="14" y="14" width="6" height="6" rx="1.5" stroke="#D9E0C9" strokeWidth="1.75" />
              <path d="M10 7H17V14" stroke="#D9E0C9" strokeWidth="1.75" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
          </div>
          <span className="font-heading font-semibold text-slate-950 tracking-tight text-lg">
            Patch<span className="text-[#3F4E26]">.ai</span>
          </span>
        </a>

        <nav className="hidden md:flex items-center gap-7">
          {navLinks.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-sm font-medium text-slate-600 hover:text-[#3F4E26] transition-colors"
            >
              {link.label}
            </a>
          ))}
          <a
            href="https://github.com/om-ghante/patch.ai"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 text-sm font-medium px-3.5 py-1.5 rounded-lg border border-[#D9E0C9] bg-[#F4F6EE] text-[#3F4E26] hover:bg-[#E9EFE0] transition-colors"
          >
            GitHub
            <ArrowUpRight className="w-3.5 h-3.5" />
          </a>
        </nav>

        <button
          type="button"
          onClick={() => setOpen((v) => !v)}
          className="md:hidden p-2 rounded-lg text-slate-600 hover:bg-slate-100"
          aria-label="Toggle navigation"
        >
          {open ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
        </button>
      </div>

      {open && (
        <div className="md:hidden border-t border-slate-200 bg-white px-4 py-4 space-y-3">
          {navLinks.map((link) => (
            <a
              key={link.href}
              href={link.href}
              onClick={() => setOpen(false)}
              className="block text-sm font-medium text-slate-700 hover:text-[#3F4E26] py-1"
            >
              {link.label}
            </a>
          ))}
          <a
            href="https://github.com/om-ghante/patch.ai"
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center gap-1.5 text-sm font-medium text-[#3F4E26] pt-1"
          >
            GitHub Repository
            <ArrowUpRight className="w-3.5 h-3.5" />
          </a>
        </div>
      )}
    </header>
  );
}

