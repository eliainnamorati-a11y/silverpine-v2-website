/**
 * fluid-cursor.js
 * High-performance quiet luxury fluid simulation with logo mask illumination
 * and interactive link hover animations.
 * 
 * Replicates the exact Lenval Properties footer interactions:
 * 1. SVG letterform fluid mask illumination with mouse tracking & smoke dynamics.
 * 2. Signature horizontal sliding-underline navigation link hover.
 */

(function () {
  'use strict';

  // Complete SVG Paths for Silverpine Brand Logo (4 Pine Trees Emblem + Wordmark)
  const SILVERPINE_PATHS = [
    // 4 Pine Trees Emblem
    "M34.14,16.78h3.92v-.33s-3.02-1.16-4.14-2.62h2.21v-.33l-.34-.36c-1.5-1.62-2.68-3.45-3.64-5.43l-.08-.16c-.99,2.09-2.37,4.02-3.96,5.7l-.24.26v.33h2.21c-1.13,1.46-4.14,2.62-4.14,2.62v.33h4.01c-1.21,1.56-4.84,2.62-4.84,2.62v.33h6.26c-.43,1.47-1.52,2.79-1.52,2.79h4.58s-1.13-1.34-1.58-2.79h6.32v-.33s-3.74-1.08-5.02-2.62Z",
    "M34.14,46.72h3.92v-.33s-3.02-1.16-4.14-2.62h2.21v-.33l-.34-.36c-1.5-1.62-2.68-3.45-3.64-5.43l-.08-.16c-.99,2.09-2.37,4.02-3.96,5.7l-.24.26v.33h2.21c-1.13,1.46-4.14,2.62-4.14,2.62v.33h4.01c-1.21,1.56-4.84,2.62-4.84,2.62v.33h6.26c-.43,1.47-1.52,2.79-1.52,2.79h4.58s-1.13-1.34-1.58-2.79h6.32v-.33s-3.74-1.08-5.02-2.62Z",
    "M21.02,31.75h3.92v-.33s-3.02-1.16-4.14-2.62h2.21v-.33l-.34-.36c-1.5-1.62-2.68-3.45-3.64-5.43l-.08-.16c-.99,2.09-2.37,4.02-3.96,5.7l-.24.26v.33h2.21c-1.13,1.46-4.14,2.62-4.14,2.62v.33h4.01c-1.21,1.56-4.84,2.62-4.84,2.62v.33h6.26c-.43,1.47-1.52,2.79-1.52,2.79h4.58s-1.13-1.34-1.58-2.79h6.32v-.33s-3.74-1.08-5.02-2.62Z",
    "M47.26,31.75h3.92v-.33s-3.02-1.16-4.14-2.62h2.21v-.33l-.34-.36c-1.5-1.62-2.68-3.45-3.64-5.43l-.08-.16c-.99,2.09-2.37,4.02-3.96,5.7l-.24.26v.33h2.21c-1.13,1.46-4.14,2.62-4.14,2.62v.33h4.01c-1.21,1.56-4.84,2.62-4.84,2.62v.33h6.26c-.43,1.47-1.52,2.79-1.52,2.79h4.58s-1.13-1.34-1.58-2.79h6.32v-.33s-3.74-1.08-5.02-2.62Z",
    // Wordmark Letters S-I-L-V-E-R-P-I-N-E
    "M70.3,44.52v-7.54h.18c2,5.57,4.88,8.36,8.63,8.36,1.66,0,3.12-.54,4.38-1.63,1.27-1.09,1.9-2.45,1.9-4.09s-.52-3.02-1.55-4.24c-1.05-1.23-2.3-2.27-3.75-3.13l-4.39-2.66c-1.55-.95-2.83-2.08-3.82-3.42s-1.49-2.8-1.49-4.41c0-2.4.92-4.34,2.77-5.83,1.86-1.51,3.95-2.26,6.26-2.26s4.95.61,7.83,1.82v6.23h-.18c-1.97-4.64-4.65-6.98-8.06-7.01-1.54,0-2.85.48-3.93,1.44-1.08.96-1.62,2.2-1.62,3.73,0,2.56,1.79,4.87,5.37,6.94,1.12.64,2.6,1.52,4.44,2.64,1.57.96,2.85,2.15,3.85,3.57,1,1.42,1.49,2.95,1.48,4.59,0,1.8-.48,3.38-1.45,4.74-.97,1.35-2.21,2.36-3.73,3.02-1.52.66-3.16.98-4.94.96-2.89,0-5.61-.61-8.19-1.82Z",
    "M105.99,45.47v.18h-11.54v-.18c.86-.24,1.55-.5,2.06-.8.52-.3.91-.69,1.16-1.18.26-.49.43-1.01.51-1.55.08-.55.12-1.29.12-2.24v-19.45c0-.95-.04-1.69-.12-2.24-.08-.55-.25-1.06-.51-1.55-.26-.49-.65-.88-1.16-1.18-.52-.3-1.21-.56-2.06-.8v-.18h11.54v.18c-.86.24-1.55.5-2.06.8-.52.3-.91.69-1.17,1.18-.26.49-.43,1.01-.51,1.55-.08.55-.12,1.29-.12,2.24v19.45c0,.95.04,1.69.12,2.24.08.55.25,1.06.51,1.55.26.49.65.88,1.17,1.18.52.3,1.21.56,2.06.8Z",
    "M119.7,20.25v24.18h7.86c1.04-.03,1.95-.42,2.75-1.18.87-.83,2.12-2.41,3.75-4.75h.18l-.91,7.14h-21.31v-.18c.84-.22,1.52-.49,2.03-.8.51-.31.9-.71,1.17-1.2.27-.49.44-1.01.53-1.57.09-.56.13-1.29.13-2.2v-19.45c0-.9-.04-1.63-.13-2.2-.09-.56-.27-1.09-.53-1.58-.27-.49-.65-.89-1.17-1.2-.51-.31-1.19-.58-2.03-.8v-.18h11.54v.18c-.84.22-1.52.49-2.03.8-.51.31-.9.71-1.17,1.2-.27.49-.44,1.01-.53,1.58-.09.56-.13,1.29-.13,2.2Z",
    "M155.45,14.49v-.18h9.32v.18c-1.1.43-1.92.99-2.49,1.69-.56.7-1.17,1.72-1.82,3.08-.64,1.32-1.63,3.74-2.97,7.27l-7.3,19.43h-2.82l-7.01-19.38c-1.76-4.84-3.03-7.93-3.8-9.29-.78-1.38-1.83-2.31-3.15-2.79v-.18h10.85v.18c-.96.19-1.66.47-2.11.84-.41.35-.61.91-.6,1.66-.01,1.24.89,4.39,2.71,9.45l5.75,15.99,5.77-16.08c1.73-4.84,2.59-7.88,2.57-9.14,0-.83-.24-1.43-.73-1.81-.49-.38-1.21-.68-2.17-.92Z",
    "M172.69,39.46v-18.99c0-1.98-.26-3.38-.78-4.19-.5-.8-1.53-1.4-3.08-1.8v-.18h20.44v6.41h-.18c-1.27-2.28-2.23-3.7-2.89-4.28-.7-.61-1.79-.91-3.28-.91h-6.41v13.4h6.13c1.11,0,1.95-.21,2.53-.63s1.21-1.18,1.89-2.27h.18v7.01h-.18c-.7-1.09-1.32-1.84-1.88-2.25-.55-.41-1.4-.61-2.54-.61h-6.13v14.26h7.07c1.41,0,2.46-.3,3.15-.89.71-.61,1.12-2.07,2.76-4.39.21-.3.36-.51.47-.64h.18l-.14,7.14h-21.17v-.18c1.57-.41,2.6-1.01,3.11-1.77.5-.77.75-2.18.75-4.24Z",
    "M209.22,31.43h-4.22v8.03c0,2.06.25,3.47.75,4.24s1.54,1.36,3.11,1.77v.18h-11.54v-.18c1.55-.41,2.59-1.01,3.11-1.77.5-.74.75-2.15.75-4.24v-18.99c0-.96-.04-1.72-.11-2.27-.07-.55-.24-1.09-.5-1.62-.26-.52-.65-.95-1.17-1.26-.52-.32-1.21-.59-2.09-.83v-.18h13.49c1.07,0,2.07.07,3.02.22.95.15,1.88.4,2.79.77.91.36,1.69.82,2.34,1.39.65.56,1.18,1.29,1.58,2.18.4.89.6,1.92.6,3.07-.01,2.47-.79,4.38-2.33,5.72-1.55,1.38-3.49,2.36-5.81,2.95l7.06,9.76c1.41,1.95,2.49,3.22,3.26,3.81.74.56,1.82.99,3.24,1.29v.18h-2.73c-2.44,0-4.02-.19-4.75-.58-.68-.37-1.71-1.55-3.08-3.55l-6.77-10.09ZM205,15.53v14.73h4.35c2.09,0,3.9-.66,5.44-1.97,1.52-1.3,2.29-3.11,2.29-5.43s-.6-4.03-1.81-5.35c-1.21-1.32-2.92-1.97-5.14-1.97h-5.13Z",
    "M242.73,31.52h-5.42v7.94c0,2,.3,3.39.89,4.18.59.79,1.84,1.4,3.75,1.83v.18h-12.32v-.18c1.55-.41,2.59-1.01,3.11-1.77.5-.74.75-2.15.75-4.24v-18.99c0-.96-.04-1.72-.11-2.27-.07-.55-.24-1.09-.5-1.62-.26-.52-.65-.95-1.17-1.26-.52-.32-1.21-.59-2.09-.83v-.18h13.63c6.88,0,10.32,2.71,10.32,8.12,0,2.16-.54,3.94-1.62,5.35-1.07,1.39-2.37,2.36-3.91,2.92-1.54.55-3.31.83-5.33.83ZM237.31,15.53v14.82h4.64c2.54,0,4.46-.71,5.75-2.13,1.29-1.42,1.93-3.25,1.93-5.5s-.61-4.08-1.82-5.32c-1.21-1.24-2.97-1.86-5.28-1.86h-5.22Z",
    "M271.16,45.47v.18h-11.54v-.18c.86-.24,1.55-.5,2.06-.8.52-.3.91-.69,1.16-1.18.26-.49.43-1.01.51-1.55.08-.55.12-1.29.12-2.24v-19.45c0-.95-.04-1.69-.12-2.24-.08-.55-.25-1.06-.51-1.55-.26-.49-.65-.88-1.16-1.18-.52-.3-1.21-.56-2.06-.8v-.18h11.54v.18c-.86.24-1.55.5-2.06.8-.52.3-.91.69-1.17,1.18-.26.49-.43,1.01-.51,1.55-.08.55-.12,1.29-.12,2.24v19.45c0,.95.04,1.69.12,2.24.08.55.25,1.06.51,1.55.26.49.65.88,1.17,1.18.52.3,1.21.56,2.06.8Z",
    "M305.31,39.84v-16.08c0-2.44-.1-4.23-.29-5.37-.19-1.14-.52-1.98-.98-2.54-.46-.55-1.23-1.01-2.31-1.36v-.18h8.9v.18c-1.51.49-2.49,1.28-2.93,2.37-.44,1.09-.67,3.39-.67,6.9v22.33h-1.78l-22.73-27.48v17.59c-.01,2.32.08,4.11.29,5.37.19,1.12.52,1.96,1,2.52.47.55,1.24,1.02,2.31,1.39v.18h-8.9v-.18c1.51-.49,2.49-1.28,2.93-2.37.44-1.09.67-3.39.67-6.9v-17.3c0-.89-.38-1.76-1.15-2.62-.78-.87-1.9-1.47-3.35-1.8v-.18h7.68l21.31,25.53Z",
    "M320.57,39.46v-18.99c0-1.98-.26-3.38-.78-4.19-.5-.8-1.53-1.4-3.08-1.8v-.18h20.44v6.41h-.18c-1.27-2.28-2.23-3.7-2.89-4.28-.7-.61-1.79-.91-3.28-.91h-6.41v13.4h6.13c1.11,0,1.95-.21,2.53-.63s1.21-1.18,1.89-2.27h.18v7.01h-.18c-.7-1.09-1.32-1.84-1.88-2.25-.55-.41-1.4-.61-2.54-.61h-6.13v14.26h7.07c1.41,0,2.46-.3,3.15-.89.71-.61,1.12-2.07,2.76-4.39.21-.3.36-.51.47-.64h.18l-.14,7.14h-21.17v-.18c1.57-.41,2.6-1.01,3.11-1.77.5-.77.75-2.18.75-4.24Z"
  ];

  /**
   * 1. Initialize Lenval Signature Link Hover Animations
   */
  function initLinkHover() {
    const links = document.querySelectorAll("[hover-link]");
    if (!links.length) return;

    links.forEach(function (link) {
      const line = link.querySelector("[hover='line'], .sp-footer-link-line-fill");
      if (!line) return;

      // Ensure line is prepared
      if (window.gsap) {
        gsap.set(line, { xPercent: -101 });

        link.addEventListener("mouseenter", function () {
          gsap.fromTo(
            line,
            { xPercent: -101 },
            { xPercent: 0, duration: 0.55, ease: "power2.out", overwrite: true }
          );
        });

        link.addEventListener("mouseleave", function () {
          gsap.to(line, {
            xPercent: 101,
            duration: 0.55,
            ease: "power2.out",
            overwrite: true,
            onComplete: function () {
              gsap.set(line, { xPercent: -101 });
            }
          });
        });
      }
    });
  }

  /**
   * 2. Initialize WebGL Fluid Simulation & Logo Mask Illumination
   */
  function initFluidCursor() {
    const canvas = document.querySelector("[data-fluid-cursor]");
    if (!canvas) return;

    const THREE = window.THREE;
    if (!THREE) {
      console.warn("Three.js not found for fluid cursor.");
      return;
    }

    // Quiet luxury parameters matching Lenval Properties
    const fluidColor = [249 / 255, 244 / 255, 238 / 255];
    const cursorIntensity = 0.035;
    const maskIntensity = 3.6;
    const simRes = 128;
    const densityRes = 512;
    const pressureIterations = 3;
    const densityDissipation = 0.98;
    const velocityDissipation = 1.0;
    const pressureClearVal = 0.5;
    const splatRadius = 0.006;
    const cursorVelocityMult = 5.0;
    const dt = 0.016;

    // WebGL Renderer
    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({
        canvas: canvas,
        alpha: true,
        premultipliedAlpha: true,
        powerPreference: "high-performance",
        antialias: false
      });
    } catch (e) {
      console.warn("WebGL not supported for fluid cursor:", e);
      return;
    }

    renderer.setClearColor(0, 0);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(window.innerWidth, window.innerHeight, false);

    const camera = new THREE.Camera();
    const quadGeometry = new THREE.BufferGeometry();
    quadGeometry.setAttribute(
      "position",
      new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3)
    );
    const quadMesh = new THREE.Mesh(quadGeometry);
    quadMesh.frustumCulled = false;

    // Render Targets
    const targetType = renderer.capabilities.isWebGL2 ? THREE.HalfFloatType : THREE.UnsignedByteType;

    const createFBO = (size, format, filter) =>
      new THREE.WebGLRenderTarget(size, size, {
        type: targetType,
        format: format,
        minFilter: filter,
        magFilter: filter,
        depthBuffer: false
      });

    const createDoubleFBO = (size, format, filter) => ({
      read: createFBO(size, format, filter),
      write: createFBO(size, format, filter),
      swap() {
        const temp = this.read;
        this.read = this.write;
        this.write = temp;
      }
    });

    const density = createDoubleFBO(densityRes, THREE.RGBAFormat, THREE.LinearFilter);
    const velocity = createDoubleFBO(simRes, THREE.RGBAFormat, THREE.LinearFilter);
    const pressure = createDoubleFBO(simRes, THREE.RGBAFormat, THREE.NearestFilter);
    const divergence = createFBO(simRes, THREE.RGBAFormat, THREE.NearestFilter);

    const vertexShader = `
      precision highp float;
      in vec3 position;
      uniform vec2 texelSize;
      out vec2 vUv;
      out vec2 vL;
      out vec2 vR;
      out vec2 vT;
      out vec2 vB;
      void main() {
        vUv = position.xy * 0.5 + 0.5;
        vL = vUv - vec2(texelSize.x, 0.0);
        vR = vUv + vec2(texelSize.x, 0.0);
        vT = vUv + vec2(0.0, texelSize.y);
        vB = vUv - vec2(0.0, texelSize.y);
        gl_Position = vec4(position.xy, 0.0, 1.0);
      }
    `;

    const texelSizeUniform = { value: new THREE.Vector2(1 / simRes, 1 / simRes) };

    const createMaterial = (fragmentShaderBody, uniforms) =>
      new THREE.RawShaderMaterial({
        glslVersion: THREE.GLSL3,
        vertexShader: vertexShader,
        fragmentShader: `
          precision highp float;
          precision highp sampler2D;
          uniform vec2 texelSize;
          in vec2 vUv;
          in vec2 vL;
          in vec2 vR;
          in vec2 vT;
          in vec2 vB;
          out vec4 fragColor;
          ${fragmentShaderBody}
        `,
        uniforms: {
          texelSize: texelSizeUniform,
          ...uniforms
        },
        blending: THREE.NoBlending,
        depthTest: false,
        depthWrite: false
      });

    // 1. Splat Shader
    const splatMat = createMaterial(
      `
      uniform sampler2D uTarget;
      uniform float uAspect;
      uniform vec3 uColor;
      uniform vec2 uPoint;
      uniform float uRadius;
      void main() {
        vec2 p = vUv - uPoint;
        p.x *= uAspect;
        fragColor = vec4(texture(uTarget, vUv).xyz + exp(-dot(p, p) / uRadius) * uColor, 1.0);
      }
      `,
      {
        uTarget: { value: null },
        uAspect: { value: window.innerWidth / window.innerHeight },
        uColor: { value: new THREE.Vector3() },
        uPoint: { value: new THREE.Vector2() },
        uRadius: { value: splatRadius }
      }
    );

    // 2. Advection Shader
    const advectionMat = createMaterial(
      `
      uniform sampler2D uVelocity;
      uniform sampler2D uSource;
      uniform float uDt;
      uniform float uDissipation;
      void main() {
        vec2 coord = vUv - uDt * texture(uVelocity, vUv).xy * texelSize;
        fragColor = vec4(uDissipation * texture(uSource, coord).xyz, 1.0);
      }
      `,
      {
        uVelocity: { value: null },
        uSource: { value: null },
        uDt: { value: dt },
        uDissipation: { value: 1.0 }
      }
    );

    // 3. Divergence Shader
    const divergenceMat = createMaterial(
      `
      uniform sampler2D uVelocity;
      void main() {
        float L = texture(uVelocity, vL).x;
        float R = texture(uVelocity, vR).x;
        float T = texture(uVelocity, vT).y;
        float B = texture(uVelocity, vB).y;
        vec2 C = texture(uVelocity, vUv).xy;
        if (vL.x < 0.0) L = -C.x;
        if (vR.x > 1.0) R = -C.x;
        if (vT.y > 1.0) T = -C.y;
        if (vB.y < 0.0) B = -C.y;
        fragColor = vec4(0.5 * (R - L + T - B), 0.0, 0.0, 1.0);
      }
      `,
      {
        uVelocity: { value: null }
      }
    );

    // 4. Clear Pressure Shader
    const clearMat = createMaterial(
      `
      uniform sampler2D uTexture;
      uniform float uValue;
      void main() {
        fragColor = uValue * texture(uTexture, vUv);
      }
      `,
      {
        uTexture: { value: null },
        uValue: { value: pressureClearVal }
      }
    );

    // 5. Pressure Solver Shader
    const pressureMat = createMaterial(
      `
      uniform sampler2D uPressure;
      uniform sampler2D uDivergence;
      void main() {
        float L = texture(uPressure, vL).x;
        float R = texture(uPressure, vR).x;
        float T = texture(uPressure, vT).x;
        float B = texture(uPressure, vB).x;
        float div = texture(uDivergence, vUv).x;
        fragColor = vec4((L + R + B + T - div) * 0.25, 0.0, 0.0, 1.0);
      }
      `,
      {
        uPressure: { value: null },
        uDivergence: { value: divergence.texture }
      }
    );

    // 6. Gradient Subtraction Shader
    const gradSubMat = createMaterial(
      `
      uniform sampler2D uPressure;
      uniform sampler2D uVelocity;
      void main() {
        float L = texture(uPressure, vL).x;
        float R = texture(uPressure, vR).x;
        float T = texture(uPressure, vT).x;
        float B = texture(uPressure, vB).x;
        fragColor = vec4(texture(uVelocity, vUv).xy - vec2(R - L, T - B), 0.0, 1.0);
      }
      `,
      {
        uPressure: { value: null },
        uVelocity: { value: null }
      }
    );

    // 7. Output Display Shader with Instant Mask Illumination on Hover
    const displayMat = createMaterial(
      `
      uniform sampler2D uDensity;
      uniform vec3 uColor;
      uniform float uIntensity;
      uniform sampler2D uMask;
      uniform vec4 uMaskRect;
      uniform float uMaskIntensity;
      uniform float uMaskOpacity;
      uniform vec2 uCursor;
      uniform float uHover;
      uniform float uAspect;
      void main() {
        float density = texture(uDensity, vUv).b;
        vec2 m = (vUv - uMaskRect.xy) / uMaskRect.zw;
        float inside = step(0.0, m.x) * step(m.x, 1.0) * step(0.0, m.y) * step(m.y, 1.0);

        // Sample logo alpha mask (aligned directly with WebGL screen coordinates)
        float maskAlpha = texture(uMask, clamp(m, 0.0, 1.0)).a;

        // Proximity glow on hover: lights up letters directly as cursor moves or hovers
        vec2 diff = (vUv - uCursor);
        diff.x *= uAspect;
        float cursorGlow = exp(-dot(diff, diff) / 0.012) * uHover;

        float totalDensity = clamp((density + cursorGlow * 1.6) * uMaskIntensity, 0.0, 1.0);
        float logo = maskAlpha * inside * uMaskOpacity * totalDensity;
        float a = max(clamp(density * uIntensity, 0.0, 1.0), logo);

        fragColor = vec4(uColor * a, a);
      }
      `,
      {
        uDensity: { value: null },
        uColor: { value: new THREE.Vector3(...fluidColor) },
        uIntensity: { value: cursorIntensity },
        uMask: { value: null },
        uMaskRect: { value: new THREE.Vector4(-2, -2, 1, 1) },
        uMaskIntensity: { value: maskIntensity },
        uMaskOpacity: { value: 1.0 },
        uCursor: { value: new THREE.Vector2(-1, -1) },
        uHover: { value: 0.0 },
        uAspect: { value: window.innerWidth / window.innerHeight }
      }
    );

    // Synchronously create mask texture via offscreen 2D canvas (Zero CORS/Async lag)
    function createVectorMaskTexture() {
      const maskCanvas = document.createElement("canvas");
      maskCanvas.width = 2100;
      maskCanvas.height = 360;
      const ctx = maskCanvas.getContext("2d");
      ctx.clearRect(0, 0, 2100, 360);
      ctx.fillStyle = "#ffffff";

      // ViewBox: 0 0 350 60 -> exactly 6.0 scale on X and Y
      ctx.scale(6.0, 6.0);

      for (let i = 0; i < SILVERPINE_PATHS.length; i++) {
        const p = new Path2D(SILVERPINE_PATHS[i]);
        ctx.fill(p);
      }

      const tex = new THREE.CanvasTexture(maskCanvas);
      tex.anisotropy = renderer.capabilities.getMaxAnisotropy();
      tex.generateMipmaps = true;
      tex.minFilter = THREE.LinearFilter;
      tex.magFilter = THREE.LinearFilter;
      tex.flipY = true;
      tex.needsUpdate = true;
      return tex;
    }

    const maskTexture = createVectorMaskTexture();
    displayMat.uniforms.uMask.value = maskTexture;

    function renderPass(mat, target) {
      quadMesh.material = mat;
      renderer.setRenderTarget(target);
      renderer.render(quadMesh, camera);
    }

    // Pointer Tracking
    const pointerSplats = [];
    let idleFrames = 0;
    let lastX = null;
    let lastY = null;
    let currentHover = 0.0;
    let targetHover = 0.0;

    function updateMaskPosition() {
      const svgEl = document.querySelector("[data-fluid-mask] svg");
      if (!svgEl) {
        displayMat.uniforms.uMaskRect.value.set(-2, -2, 1, 1);
        return;
      }
      const rect = svgEl.getBoundingClientRect();
      displayMat.uniforms.uMaskRect.value.set(
        rect.left / window.innerWidth,
        1.0 - rect.bottom / window.innerHeight,
        rect.width / window.innerWidth,
        rect.height / window.innerHeight
      );
    }

    function onPointerMove(e) {
      const x = e.clientX;
      const y = e.clientY;

      // Update cursor UV coordinates
      displayMat.uniforms.uCursor.value.set(x / window.innerWidth, 1.0 - y / window.innerHeight);

      // Check proximity / hover over footer logo
      const svgEl = document.querySelector("[data-fluid-mask] svg");
      if (svgEl) {
        updateMaskPosition();
        const r = svgEl.getBoundingClientRect();
        const pad = 80;
        if (x >= r.left - pad && x <= r.right + pad && y >= r.top - pad && y <= r.bottom + pad) {
          targetHover = 1.0;
        } else {
          targetHover = 0.0;
        }
      }

      if (lastX !== null && (x !== lastX || y !== lastY)) {
        pointerSplats.push({
          x: x / window.innerWidth,
          y: 1.0 - y / window.innerHeight,
          dx: (x - lastX) * cursorVelocityMult,
          dy: (lastY - y) * cursorVelocityMult
        });
        idleFrames = 0;
      }
      lastX = x;
      lastY = y;
    }

    window.addEventListener("pointermove", onPointerMove, { passive: true });
    window.addEventListener("scroll", function () {
      idleFrames = 0;
      updateMaskPosition();
    }, { passive: true });
    window.addEventListener(
      "resize",
      function () {
        renderer.setSize(window.innerWidth, window.innerHeight, false);
        const aspect = window.innerWidth / window.innerHeight;
        splatMat.uniforms.uAspect.value = aspect;
        displayMat.uniforms.uAspect.value = aspect;
        updateMaskPosition();
      },
      { passive: true }
    );

    // Initial position
    updateMaskPosition();

    function step() {
      // Smooth hover lerp
      currentHover += (targetHover - currentHover) * 0.14;
      displayMat.uniforms.uHover.value = currentHover;

      // Always synchronize mask position when footer is near or in viewport
      const svgEl = document.querySelector("[data-fluid-mask] svg");
      if (svgEl) {
        const r = svgEl.getBoundingClientRect();
        if (r.bottom >= -150 && r.top <= window.innerHeight + 150) {
          displayMat.uniforms.uMaskRect.value.set(
            r.left / window.innerWidth,
            1.0 - r.bottom / window.innerHeight,
            r.width / window.innerWidth,
            r.height / window.innerHeight
          );
        }
      }

      // If active or hover is fading, keep updating
      if (idleFrames > 300 && currentHover < 0.005) {
        return;
      }
      idleFrames++;

      // 1. Cursor Splats
      const splats = pointerSplats.splice(0);
      for (let i = 0; i < splats.length; i++) {
        const s = splats[i];
        splatMat.uniforms.uPoint.value.set(s.x, s.y);
        splatMat.uniforms.uColor.value.set(s.dx, s.dy, 1.0);
        splatMat.uniforms.uTarget.value = velocity.read.texture;
        renderPass(splatMat, velocity.write);
        velocity.swap();

        splatMat.uniforms.uTarget.value = density.read.texture;
        renderPass(splatMat, density.write);
        density.swap();
      }

      // 2. Divergence
      divergenceMat.uniforms.uVelocity.value = velocity.read.texture;
      renderPass(divergenceMat, divergence);

      // 3. Clear Pressure
      clearMat.uniforms.uTexture.value = pressure.read.texture;
      renderPass(clearMat, pressure.write);
      pressure.swap();

      // 4. Jacobi Pressure Iterations
      for (let i = 0; i < pressureIterations; i++) {
        pressureMat.uniforms.uPressure.value = pressure.read.texture;
        renderPass(pressureMat, pressure.write);
        pressure.swap();
      }

      // 5. Subtract Gradient
      gradSubMat.uniforms.uPressure.value = pressure.read.texture;
      gradSubMat.uniforms.uVelocity.value = velocity.read.texture;
      renderPass(gradSubMat, velocity.write);
      velocity.swap();

      // 6. Advect Velocity
      advectionMat.uniforms.uVelocity.value = velocity.read.texture;
      advectionMat.uniforms.uSource.value = velocity.read.texture;
      advectionMat.uniforms.uDissipation.value = velocityDissipation;
      renderPass(advectionMat, velocity.write);
      velocity.swap();

      // 7. Advect Density
      advectionMat.uniforms.uVelocity.value = velocity.read.texture;
      advectionMat.uniforms.uSource.value = density.read.texture;
      advectionMat.uniforms.uDissipation.value = densityDissipation;
      renderPass(advectionMat, density.write);
      density.swap();

      // 8. Mask Positioning & Screen Render
      updateMaskPosition();
      displayMat.uniforms.uDensity.value = density.read.texture;
      renderPass(displayMat, null);
    }

    if (window.gsap && gsap.ticker) {
      gsap.ticker.add(step);
    } else {
      function loop() {
        step();
        requestAnimationFrame(loop);
      }
      requestAnimationFrame(loop);
    }
  }

  // Self-initializing on DOM ready
  function init() {
    initLinkHover();
    initFluidCursor();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  window.initSilverpineFooter = init;
})();
