'use client'

export default function HeatmapPage() {
    const cells = Array.from({ length: 12 }, (_, index) => index + 1)
    return (
        <section className="space-y-4">
            <h1 className="title">Heatmap</h1>
            <div className="grid w-fit grid-cols-2 gap-2 sm:grid-cols-4">
                {cells.map((cell) => (
                    <button
                        key={cell}
                        type="button"
                        data-attr={`heatmap-cell-${cell}`}
                        className="cell"
                    >
                        Cell {cell}
                    </button>
                ))}
            </div>
        </section>
    )
}
