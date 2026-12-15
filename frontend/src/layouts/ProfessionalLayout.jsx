import { Outlet } from 'react-router-dom'

function ProfessionalLayout() {
  return (
    <div className="d-flex flex-column min-vh-100">
      <header className="navbar navbar-dark bg-success">
        <div className="container">
          <span className="navbar-brand mb-0 h1">Área profesional</span>
        </div>
      </header>
      <main className="container py-4 flex-grow-1">
        <Outlet />
      </main>
    </div>
  )
}

export default ProfessionalLayout
