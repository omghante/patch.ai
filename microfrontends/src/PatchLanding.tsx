'use client';

import React, { useEffect } from 'react';
import { MicrofrontendProps } from './types';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import ProblemSolution from './components/ProblemSolution';
import HowItWorks from './components/HowItWorks';
import NeuralArchitecture from './components/NeuralArchitecture';
import Capabilities from './components/Capabilities';
import TechnicalSpecs from './components/TechnicalSpecs';
import LimitationsAndStatus from './components/LimitationsAndStatus';
import OpenSourceFooter from './components/OpenSourceFooter';

export function PatchLanding({ className = '', style }: MicrofrontendProps) {
  useEffect(() => {
    if (typeof document === 'undefined') return;
    const fontId = 'patch-google-fonts';
    if (!document.getElementById(fontId)) {
      const link = document.createElement('link');
      link.id = fontId;
      link.rel = 'stylesheet';
      link.href =
        'https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,100..1000;1,9..40,100..1000&family=JetBrains+Mono:wght@400;500;600&family=Sora:wght@400;500;600;700&display=swap';
      document.head.appendChild(link);
    }
  }, []);

  return (
    <div
      className={`min-h-screen w-full bg-white text-slate-900 font-sans selection:bg-[#3F4E26] selection:text-white ${className}`}
      style={{
        backgroundColor: '#FFFFFF',
        color: '#0F172A',
        fontFamily: "'DM Sans', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif",
        ...style,
      }}
    >
      <Navbar />
      <main>
        <Hero />
        <ProblemSolution />
        <HowItWorks />
        <NeuralArchitecture />
        <Capabilities />
        <TechnicalSpecs />
        <LimitationsAndStatus />
      </main>
      <OpenSourceFooter />
    </div>
  );
}

export default PatchLanding;

