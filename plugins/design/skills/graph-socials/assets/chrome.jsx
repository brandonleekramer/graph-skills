// Text chrome for the SEO / "main blog card" asset — matches template:
// top rule with end-diamonds + centered Graph glyph, THE GRAPH eyebrow,
// bold title, bottom rule with centered thegraph.com.

function Diamond({ color, size = 12 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 12 12" style={{ display: 'block', flex: '0 0 auto' }}>
      <path d="M6 1 L11 6 L6 11 L1 6 Z" fill="none" stroke={color} strokeWidth="1.4" />
    </svg>
  );
}

// The Graph logomark, traced from the official mark: ring + detached
// dot (top-right) + detached diagonal bar (bottom-right). Coords 0..500.
function GraphGlyph({ color = '#fff', size = 34 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 500 500" style={{ display: 'block' }}>
      <circle cx="226" cy="202.5" r="116.5" fill="none" stroke={color} strokeWidth="47" />
      <line x1="250" y1="460" x2="343" y2="367" stroke={color} strokeWidth="46" strokeLinecap="round" />
      <circle cx="390" cy="85.5" r="28" fill={color} />
    </svg>
  );
}

function Rule({ color, diamond, glyph }) {
  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: 22, width: '100%' }}>
      <Diamond color={diamond} />
      <div style={{ flex: 1, height: 1, background: color }} />
      {glyph}
      <div style={{ flex: 1, height: 1, background: color }} />
      <Diamond color={diamond} />
    </div>
  );
}

function TextChrome({
  eyebrow = 'SUBSTREAMS & AMP',
  title = "Stablecoin Compliance Infrastructure\nCan't Wait for Regulatory Clarity",
  footer = 'thegraph.com',
  font = "'Outfit', sans-serif",
  fontSize = 80,
  lineHeightMult = 1.05,
  ruleColor = 'rgba(225,220,255,0.4)',
  diamondColor = 'rgba(255,255,255,0.92)',
}) {
  return (
    <div style={{ position: 'absolute', inset: 0, color: '#fff', fontFamily: font }}>
      {/* top rule + centered glyph */}
      <div style={{ position: 'absolute', top: '8.5%', left: '6%', right: '6%' }}>
        <Rule color={ruleColor} diamond={diamondColor} glyph={<GraphGlyph color="#fff" size={34} />} />
      </div>

      {/* center block */}
      <div style={{ position: 'absolute', left: '50%', top: '50%', transform: 'translate(-50%,-52%)', width: '84%', textAlign: 'center' }}>
        {eyebrow && (
          <div style={{
            fontSize: 25, letterSpacing: '0.42em', fontWeight: 500, textTransform: 'uppercase',
            color: 'rgba(255,255,255,0.92)', marginBottom: 34, paddingLeft: '0.42em',
          }}>{eyebrow}</div>
        )}
        <h1 style={{
          margin: 0, fontWeight: 600, fontSize, lineHeight: lineHeightMult, letterSpacing: '-0.02em',
          whiteSpace: 'pre-line', textShadow: '0 6px 44px rgba(10,4,40,0.55)',
        }}>{title}</h1>
      </div>

      {/* bottom rule + footer */}
      <div style={{ position: 'absolute', bottom: '8.5%', left: '6%', right: '6%' }}>
        <Rule color={ruleColor} diamond={diamondColor}
          glyph={<div style={{ fontSize: 22, letterSpacing: '0.04em', fontWeight: 500, color: 'rgba(255,255,255,0.95)', whiteSpace: 'nowrap', padding: '0 6px' }}>{footer}</div>} />
      </div>
    </div>
  );
}

Object.assign(window, { TextChrome });
