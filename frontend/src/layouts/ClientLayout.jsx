import { Link, NavLink, Outlet } from 'react-router-dom'

function navClass({ isActive }) {
  return isActive ? 'nav-link active' : 'nav-link'
}

function ClientLayout() {
  return (
    <div className="d-flex flex-column min-vh-100">
      <nav className="navbar navbar-expand navbar-dark bg-dark">
        <div className="container">
          <Link className="navbar-brand" to="/client/dashboard">
            Área de cliente
          </Link>
          <div className="navbar-nav flex-row flex-wrap gap-1">
            <NavLink to="/client/dashboard" className={navClass}>
              Panel
            </NavLink>
            <NavLink to="/client/requests" className={navClass}>
              Solicitudes
            </NavLink>
            <NavLink to="/client/location" className={navClass}>
              Ubicación
            </NavLink>
            <NavLink to="/" className={navClass}>
              Inicio
            </NavLink>
          </div>
        </div>
      </nav>
      <main className="container py-4 flex-grow-1">
        <Outlet />
      </main>
    </div>
  )
}

export default ClientLayout
