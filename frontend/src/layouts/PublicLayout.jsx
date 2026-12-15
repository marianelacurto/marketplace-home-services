import { Link, Outlet } from 'react-router-dom'

function PublicLayout() {
  return (
    <div className="d-flex flex-column min-vh-100">
      <nav className="navbar navbar-expand-lg navbar-dark bg-primary">
        <div className="container">
          <Link className="navbar-brand" to="/">
            Home Services
          </Link>
          <span className="navbar-text text-white-50">MVP frontend</span>
        </div>
      </nav>

      <main className="flex-grow-1">
        <Outlet />
      </main>

      <footer className="border-top py-3 mt-auto">
        <div className="container text-center text-muted small">
          Marketplace de servicios para el hogar
        </div>
      </footer>
    </div>
  )
}

export default PublicLayout
