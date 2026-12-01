'use client'

import { useEffect, useState } from 'react'

const API = process.env.NEXT_PUBLIC_DEMO_API || 'http://localhost:8099'

export default function MetricsPage() {
    const [body, setBody] = useState('waiting')
    useEffect(() => {
        fetch(`${API}/demo/health`)
            .then((response) => response.json())
            .then((payload) => setBody(JSON.stringify(payload, null, 2)))
            .catch((error) => setBody(String(error)))
    }, [])
    return (
        <section className="space-y-4">
            <h1 className="title">Metrics</h1>
            <p className="lede">Each API request exports the gauge demo_requests_total with service.name=self-host-demo.</p>
            <pre className="code">{body}</pre>
        </section>
    )
}
