'use client'

import posthog from 'posthog-js'
import { useEffect, useState } from 'react'

export default function FlagsPage() {
    const [show, setShow] = useState(false)
    useEffect(() => {
        const read = () => setShow(posthog.getFeatureFlag('demo-banner') === true || posthog.getFeatureFlag('demo-banner') === 'true')
        read()
        return posthog.onFeatureFlags(read)
    }, [])
    return (
        <section className="space-y-4">
            <h1 className="title">Feature flags</h1>
            <p
                data-attr={show ? 'demo-banner' : 'demo-banner-off'}
                className={
                    show
                        ? 'rounded-xl bg-emerald-50 px-4 py-3 text-sm font-medium text-emerald-900'
                        : 'rounded-xl bg-stone-100 px-4 py-3 text-sm text-stone-600'
                }
            >
                {show ? 'Banner on' : 'Banner off'}
            </p>
        </section>
    )
}
