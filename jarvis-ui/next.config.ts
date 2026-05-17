import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  experimental: {
    // The vault path is outside the project root — Next 15 needs this to allow
    // server components to read it.
    outputFileTracingIncludes: {},
  },
};

export default nextConfig;
