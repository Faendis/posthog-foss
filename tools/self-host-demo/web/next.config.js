/** @type {import('next').NextConfig} */
module.exports = {
    reactStrictMode: true,
    // This app sits inside the PostHog repo, whose own AGENTS.md already applies here.
    agentRules: false,
    allowedDevOrigins: ['127.0.0.1'],
    experimental: {
        // The repo root postcss.config.js is the main frontend's. This app has its own.
        turbopackLocalPostcssConfig: true,
    },
}
