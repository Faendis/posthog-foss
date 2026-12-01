'use client'

import posthog from 'posthog-js'
import { useEffect, useState } from 'react'

const blocked = {
    disabled_in_project: 'Support is turned off in this project. Turn it on in PostHog, then reload this page.',
    missing_token: 'Add the project API key in web/.env.local, then reload this page.',
    remote_config_failed: 'PostHog did not return the support config. Reload this page.',
    load_failed: 'The support widget did not load. Reload this page.',
    consent_opted_out: 'Support is off because this browser opted out of tracking.',
}

const waiting = new Set(['remote_config_pending', 'initializing', 'not_loaded'])
const configured = Boolean(process.env.NEXT_PUBLIC_POSTHOG_KEY && process.env.NEXT_PUBLIC_POSTHOG_HOST)

export default function SupportPage() {
    const [reason, setReason] = useState(configured ? 'not_loaded' : 'missing_token')
    useEffect(() => {
        if (!configured) {
            return
        }
        let stopped = false
        const read = () => {
            const next = posthog.conversations?.getUnavailableReason?.() ?? 'not_loaded'
            if (!stopped) {
                setReason(next)
            }
            return next
        }
        read()
        const timer = setInterval(() => {
            const next = read()
            if (next == null || !waiting.has(next)) {
                clearInterval(timer)
            }
        }, 400)
        return () => {
            stopped = true
            clearInterval(timer)
        }
    }, [])
    const message = reason && !waiting.has(reason) ? blocked[reason] : null
    return (
        <section className="space-y-4">
            <h1 className="title">Support</h1>
            <p className="lede">Open the support widget. The conversation shows up in Conversations.</p>
            <button type="button" className="btn" onClick={() => posthog.conversations.open()}>
                Open support
            </button>
            {message ? <p className="lede">{message}</p> : null}
        </section>
    )
}
