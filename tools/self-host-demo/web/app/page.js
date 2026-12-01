'use client'

import posthog from 'posthog-js'
import { distinctId } from './posthog'

const API = process.env.NEXT_PUBLIC_DEMO_API || 'http://localhost:8099'

export default function HomePage() {
    return (
        <section className="space-y-4">
            <h1 className="title">Analytics</h1>
            <p className="lede">Pageviews are captured on load. This button sends demo_cta_clicked for {distinctId()}.</p>
            <button
                type="button"
                className="btn"
                onClick={() => {
                    posthog.capture('demo_cta_clicked', { distinct_id: distinctId() })
                    fetch(`${API}/demo/event`, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json', 'x-distinct-id': distinctId() },
                        body: JSON.stringify({
                            distinct_id: distinctId(),
                            event: 'demo_cta_clicked',
                            properties: { source: 'api' },
                        }),
                    })
                }}
            >
                Click CTA
            </button>
        </section>
    )
}
