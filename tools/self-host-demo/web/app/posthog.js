'use client'

import posthog from 'posthog-js'
import { useEffect } from 'react'

const DISTINCT_ID = process.env.NEXT_PUBLIC_DEMO_DISTINCT_ID || 'demo-user'

export function distinctId() {
    return DISTINCT_ID
}

export function PostHogBoot({ children }) {
    useEffect(() => {
        const key = process.env.NEXT_PUBLIC_POSTHOG_KEY
        const host = process.env.NEXT_PUBLIC_POSTHOG_HOST
        if (!key || !host || posthog.__loaded) {
            return
        }
        posthog.init(key, {
            api_host: host,
            ui_host: host,
            capture_pageview: true,
            autocapture: true,
            capture_exceptions: true,
            capture_heatmaps: true,
            persistence: 'localStorage',
        })
        posthog.identify(DISTINCT_ID)
    }, [])
    return children
}
