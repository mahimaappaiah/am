'use client'

import { SplineScene } from "./splite";
 
export function SplineSceneBasic() {
  return (
    <section 
      className="hero-section"
      id="hero"
      style={{
        backgroundColor: '#ffffff',
        backgroundImage: 'radial-gradient(rgba(15, 23, 42, 0.08) 1.2px, transparent 1.2px)',
        backgroundSize: '24px 24px',
        color: '#0f172a',
        borderBottom: '1px solid #e2e8f0',
        boxSizing: 'border-box'
      }}
    >
      <div 
        className="hero-grid"
        style={{ boxSizing: 'border-box', width: '100%' }}
      >
        {/* Left content: Reveza Enterprise Hero Description */}
        <div className="hero-content">
          {/* Tag */}
          <div 
            className="inline-flex items-center gap-2 mb-6 px-4 py-2 rounded-full"
            style={{
              backgroundColor: '#ffffff',
              border: '1px solid #e2e8f0',
              boxShadow: '0 2px 8px rgba(0, 0, 0, 0.04)'
            }}
          >
            <span className="w-2 h-2 rounded-full bg-blue-600" />
            <span 
              className="text-xs font-semibold"
              style={{ fontFamily: 'var(--font-body)', color: '#0f172a' }}
            >
              Reveza Technologies
            </span>
            <span className="text-xs text-slate-300">|</span>
            <span 
              className="text-xs font-medium"
              style={{ fontFamily: 'var(--font-body)', color: '#2563eb' }}
            >
              Enterprise transformation
            </span>
          </div>

          {/* Heading */}
          <h1 
            style={{
              color: '#0f172a',
              fontFamily: 'var(--font-title)',
              fontSize: 'clamp(2.5rem, 5vw, 4.5rem)',
              lineHeight: '1.15',
              fontWeight: 'normal'
            }}
          >
            <span style={{ fontWeight: 600, color: '#0f172a' }}>
              Enterprise core.
            </span>{' '}
            <br />
            <span style={{ fontWeight: 300, color: '#0f172a' }}>
              Accelerated with
            </span>{' '}
            <br />
            <span style={{ fontStyle: 'italic', fontWeight: 400, color: '#0f172a' }}>
              intelligence.
            </span>
          </h1>

          {/* Sub-description */}
          <p 
            className="hero-sub"
            style={{
              color: '#475569',
              fontFamily: 'var(--font-body)',
            }}
          >
            We modernize the <strong>core ERP and operational engines</strong> that run your business—and weave in the <strong>applied AI, real-time data, and customer engagement layers</strong> that make them learn, adapt, and respond in real time.
          </p>

          {/* Call to Actions */}
          <div className="hero-actions">
            <a 
              href="capabilities.html" 
              className="btn btn-secondary"
              style={{ textDecoration: 'none' }}
            >
              See Capabilities
            </a>
          </div>
        </div>

        {/* Right content: 3D Spline Canvas */}
        <div 
          className="relative w-full h-[400px] lg:h-[600px] min-h-[350px] overflow-hidden"
          style={{ boxSizing: 'border-box' }}
        >
          <SplineScene 
            scene="https://prod.spline.design/kZDDjO5HuC9GJUM2/scene.splinecode"
            className="w-full h-full"
          />
        </div>
      </div>
    </section>
  )
}
