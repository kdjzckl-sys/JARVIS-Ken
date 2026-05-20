import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  // The vault path is outside the project root — Next 15 needs this to allow
  // server components to read it. (Moved out of `experimental` in 15.x.)
  outputFileTracingIncludes: {},
};

export default nextConfig;
