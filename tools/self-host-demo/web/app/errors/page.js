'use client'

import posthog from 'posthog-js'
import { distinctId } from '../posthog'

const API = process.env.NEXT_PUBLIC_DEMO_API || 'http://localhost:8099'

export default function ErrorsPage() {
    return (
        <section className="space-y-4">
            <h1 className="title">Errors</h1>
            <div className="flex flex-wrap gap-2">
                <button
                    type="button"
                    className="btn"
                    onClick={() => {
                        posthog.captureException(new Error('demo browser crash'))
                    }}
                >
                    Browser crash
                </button>
                <button
                    type="button"
                    className="btn"
                    onClick={() => {
                        fetch(`${API}/demo/crash`, { method: 'POST', headers: { 'x-distinct-id': distinctId() } })
                    }}
                >
                    API crash
                </button>
            </div>
        </section>
    )
}
