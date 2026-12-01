'use client'

import posthog from 'posthog-js'
import { useEffect, useState } from 'react'
import { distinctId } from '../posthog'

export default function ExperimentPage() {
    const [variant, setVariant] = useState('control')
    useEffect(() => {
        const read = () => setVariant(String(posthog.getFeatureFlag('demo-checkout') || 'control'))
        read()
        return posthog.onFeatureFlags(read)
    }, [])
    return (
        <section className="space-y-4">
            <h1 className="title">Experiment</h1>
            <p className="lede">
                Variant: <span className="rounded-md bg-stone-100 px-2 py-0.5 font-mono text-stone-900">{variant}</span>
            </p>
            <button
                type="button"
                className="btn"
                data-attr="demo-checkout"
                onClick={() => posthog.capture('demo_checkout_completed', { distinct_id: distinctId(), variant })}
            >
                Complete checkout
            </button>
        </section>
    )
}
