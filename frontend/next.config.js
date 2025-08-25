/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    appDir: true,
  },
  images: {
    domains: ['localhost', 'community.atrisi.org'],
  },
}

module.exports = nextConfig
