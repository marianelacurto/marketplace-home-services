import { Link, NavLink, Outlet } from 'react-router-dom'

function navClass({ isActive }) {
  return isActive ? 'nav-link active' : 'nav-link'
}

function PublicLayout() {
  return (
    <div className="d-flex flex-column min-vh-100">
      <nav className="navbar navbar-expand navbar-dark bg-primary">
        <div className="container">
          <Link className="navbar-brand" to="/">
            Home Services
          </Link>
          <div className="navbar-nav flex-row flex-wrap gap-1">
            <NavLink to="/" end className={navClass}>
              Inicio
            </NavLink>
            <NavLink to="/professionals" className={navClass}>
              Profesionales
            </NavLink>
            <NavLink to="/login" className={navClass}>
              Login
            </NavLink>
            <NavLink to="/register" className={navClass}>
              Registro
            </NavLink>
            {/* Temporal: quitar estos accesos cuando exista AuthContext */}
            <NavLink to="/client/dashboard" className={navClass}>
              Área cliente
            </NavLink>
            <NavLink to="/professional/dashboard" className={navClass}>
              Área profesional
            </NavLink>
          </div>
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
