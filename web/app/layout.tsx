import './globals.css'

export const metadata = {
  title: 'Flowbit AI',
  description: 'Chat with your data using Flowbit AI',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body style={{ fontFamily: 'sans-serif', background: '#f3f6f9', padding: '20px' }}>
        <div style={{ display: 'flex', minHeight: '100vh' }}>
          <aside style={{ width: '240px', background: '#fff', padding: '20px', borderRight: '1px solid #eee' }}>
            <h2 style={{ fontWeight: 'bold' }}>Flowbit AI</h2>
            <nav style={{ marginTop: '20px' }}>
              <div>Dashboard</div>
              <div style={{ color: '#4f46e5', fontWeight: '600' }}>Chat with Data</div>
            </nav>
          </aside>
          <main style={{ flex: 1, padding: '20px' }}>{children}</main>
        </div>
      </body>
    </html>
  )
}

