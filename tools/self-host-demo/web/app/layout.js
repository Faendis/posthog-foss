import { Geist } from 'next/font/google'

import './globals.css'
import { Nav } from './nav'
import { PostHogBoot } from './posthog'

const geist = Geist({ subsets: ['latin'] })

export const metadata = { title: 'Self-host demo' }

export default function RootLayout({ children }) {
    return (
        <html lang="en">
            <body className={`${geist.className} min-h-screen bg-stone-100 text-stone-900 antialiased`}>
                <PostHogBoot>
                    <header className="border-b border-stone-200 bg-white">
                        <div className="mx-auto flex max-w-3xl flex-col gap-4 px-6 py-5 sm:flex-row sm:items-center sm:justify-between">
                            <p className="text-sm font-semibold tracking-tight">Self-host demo</p>
                            <Nav />
                        </div>
                    </header>
                    <main className="mx-auto max-w-3xl px-6 py-8">
                        <div className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm">{children}</div>
                    </main>
                </PostHogBoot>
            </body>
        </html>
    )
}
