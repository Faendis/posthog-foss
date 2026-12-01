'use client'

import Link from 'next/link'
import { usePathname } from 'next/navigation'

const links = [
    ['/', 'Analytics'],
    ['/flags', 'Flags'],
    ['/experiment', 'Experiment'],
    ['/heatmap', 'Heatmap'],
    ['/errors', 'Errors'],
    ['/metrics', 'Metrics'],
    ['/support', 'Support'],
]

export function Nav() {
    const pathname = usePathname()
    return (
        <nav className="flex flex-wrap gap-1">
            {links.map(([href, label]) => {
                const active = pathname === href
                return (
                    <Link
                        key={href}
                        href={href}
                        className={
                            active
                                ? 'rounded-full bg-stone-900 px-3 py-1.5 text-sm text-white'
                                : 'rounded-full px-3 py-1.5 text-sm text-stone-600 hover:bg-stone-100 hover:text-stone-900'
                        }
                    >
                        {label}
                    </Link>
                )
            })}
        </nav>
    )
}
