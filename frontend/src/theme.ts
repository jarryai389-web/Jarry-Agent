// src/theme.ts
// Global Theme Configuration for JARRY UI
// --------------------------------------------------

export const theme = {
  colors: {
    // Main background + surfaces
    background: "#0B0E13",
    surface: "rgba(255, 255, 255, 0.04)",
    surfaceLight: "rgba(255, 255, 255, 0.07)",

    // Text colors
    textPrimary: "#FFFFFF",
    textSecondary: "rgba(255, 255, 255, 0.7)",
    textFaded: "rgba(255, 255, 255, 0.4)",

    // JARRY Signature Neon Colors
    accent: "#FF4343",       // Neon red
    accent1: "#FF4343",      // Added missing accent1 (same as accent)
    accent2: "#9B5EFF",      // Purple neon
    highlight: "#2EE2FF",    // Cyan neon

    // Message bubbles
    userBubble: "linear-gradient(145deg, #2EE2FF50, #2EE2FF20)",
    jarryBubble: "linear-gradient(145deg, #9B5EFF50, #9B5EFF20)",
  },

  glass: {
    heavy: "rgba(255, 255, 255, 0.12)",
    medium: "rgba(255, 255, 255, 0.08)",
    light: "rgba(255, 255, 255, 0.05)",
    blur: "blur(22px)",
  },

  radii: {
    xs: "6px",
    sm: "10px",
    md: "14px",
    lg: "18px",
    xl: "24px",
    full: "999px",
  },

  shadows: {
    soft: "0px 4px 12px rgba(0,0,0,0.25)",
    medium: "0px 6px 24px rgba(0,0,0,0.35)",
    strong: "0px 12px 36px rgba(0,0,0,0.45)",
    neonRed: "0px 0px 18px rgba(255, 67, 67, 0.55)",
    neonCyan: "0px 0px 18px rgba(46, 226, 255, 0.55)",
    neonPurple: "0px 0px 18px rgba(155, 94, 255, 0.55)",
  },

  spacing: {
    xs: "4px",
    sm: "8px",
    md: "14px",
    lg: "20px",
    xl: "28px",
    xxl: "40px",
  },

  transitions: {
    fast: "120ms ease",
    medium: "220ms ease",
    slow: "420ms ease",
  },

  layout: {
    sidebarWidth: "240px",
    navHeight: "64px",
    messageMaxWidth: "720px",
  },
};

// Make theme globally available
export default theme;
