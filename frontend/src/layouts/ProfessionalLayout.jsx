import { Link, NavLink, Outlet } from 'react-router-dom'

function navClass({ isActive }) {
  return isActive ? 'nav-link active' : 'nav-link'
}

function ProfessionalLayout() {
  return (
    <div className="d-flex flex-column min-vh-100">
      <nav className="navbar navbar-expand navbar-dark bg-success">
        <div className="container">
          <Link className="navbar-brand" to="/professional/dashboard">
            Área profesional
          </Link>
          <div className="navbar-nav flex-row flex-wrap gap-1">
            <NavLink to="/professional/dashboard" className={navClass}>
              Panel
            </NavLink>
            <NavLink to="/professional/profile/create" className={navClass}>
              Crear perfil
            </NavLink>
            <NavLink to="/professional/profile/edit" className={navClass}>
              Editar perfil
            </NavLink>
            <NavLink to="/professional/portfolio" className={navClass}>
              Portfolio
            </NavLink>
            <NavLink to="/professional/requests" className={navClass}>
              Solicitudes
            </NavLink>
            <NavLink to="/professional/reviews" className={navClass}>
              Reseñas
            </NavLink>
            <NavLink to="/professional/location" className={navClass}>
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

export default ProfessionalLayout
