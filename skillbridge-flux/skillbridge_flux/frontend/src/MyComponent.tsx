import { FrontendRendererArgs } from "@streamlit/component-v2-lib";
import { FC, ReactElement } from "react";

import FluxLines from "./FluxLines";

export type MyComponentStateShape = {
  num_clicks: number;
};

export type MyComponentDataShape = {
  name: string;
};

export type MyComponentProps = Pick<
  FrontendRendererArgs<MyComponentStateShape, MyComponentDataShape>,
  "setStateValue"
> &
  MyComponentDataShape;

const MyComponent: FC<MyComponentProps> = (): ReactElement => {
  return (
    <div
      style={{
        position: "relative",
        width: "100%",
        height: "320px",
        overflow: "hidden",
        borderRadius: "24px",
        background: "#100E18",
        border: "1px solid rgba(167, 139, 250, 0.18)",
      }}
    >
      {/* Flux Lines background */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          width: "100%",
          height: "100%",
          zIndex: 0,
        }}
      >
        <FluxLines
          colors={["#A78BFA", "#8B5CF6", "#D2FF72"]}
          speed={0.5}
          scale={1.6}
          turbulence={1}
          fluidity={0.1}
          glow={2}
          flowDirection="down"
          mouseInteraction={true}
          clickSwirl={true}
          transparent={true}
          backgroundColor={undefined}
          dpr={undefined}
          mixBlendMode={undefined}
          style={{
            width: "100%",
            height: "100%",
            position: "relative",
            overflow: "hidden",
          }}
        />
      </div>

      {/* Dark overlay for readable text */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          background:
            "linear-gradient(90deg, rgba(16,14,24,0.55), rgba(16,14,24,0.12), rgba(16,14,24,0.55))",
          zIndex: 1,
        }}
      />

      {/* Hero content */}
      <div
        style={{
          position: "absolute",
          inset: 0,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          flexDirection: "column",
          textAlign: "center",
          padding: "24px",
          color: "#FFFFFF",
          zIndex: 2,
          pointerEvents: "none",
        }}
      >
        <p
          style={{
            fontSize: "11px",
            fontWeight: 700,
            letterSpacing: "3px",
            textTransform: "uppercase",
            color: "#D2FF72",
            margin: "0 0 14px 0",
          }}
        >
          Your career companion
        </p>

        <h1
          style={{
            fontSize: "clamp(36px, 5vw, 54px)",
            fontWeight: 800,
            letterSpacing: "-2px",
            lineHeight: 1.1,
            margin: 0,
          }}
        >
          SkillBridge
          <span style={{ color: "#D2FF72" }}>.</span>
        </h1>

        <p
          style={{
            fontSize: "15px",
            lineHeight: 1.6,
            color: "rgba(255,255,255,0.82)",
            margin: "14px 0 0 0",
          }}
        >
          Your skills. Your next opportunity.
        </p>
      </div>
    </div>
  );
};

export default MyComponent;