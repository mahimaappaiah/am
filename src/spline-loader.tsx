import React from 'react';
import ReactDOM from 'react-dom/client';
// Loaded dynamically with TSX source files
import { SplineSceneBasic } from '../components/ui/spline-scene-basic';
import '../index.css';

const container = document.getElementById('hero-spline-root');
if (container) {
  ReactDOM.createRoot(container).render(
    <React.StrictMode>
      <SplineSceneBasic />
    </React.StrictMode>
  );
}
