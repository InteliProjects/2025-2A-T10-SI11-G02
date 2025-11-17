import React from "react";

export default function Spinner({ size = 32, className = "" }: { size?: number; className?: string }) {
  return (
    <span
      className={`inline-block animate-spin rounded-full border-4 border-solid border-via-400 border-t-transparent ${className}`}
      style={{ width: size, height: size }}
      role="status"
      aria-label="Carregando"
    />
  );
}
