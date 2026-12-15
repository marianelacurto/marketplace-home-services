import { Link } from 'react-router-dom'

function HomePage() {
  return (
    <div className="container py-5">
      <div className="row justify-content-center">
        <div className="col-lg-8">
          <div className="card shadow-sm">
            <div className="card-body p-4 p-md-5">
              <h1 className="h2 mb-3">Marketplace de servicios para el hogar</h1>
              <p className="lead text-secondary mb-4">
                Encuentra profesionales cercanos o muestra tu trabajo. Esta
                Home es provisional: las pantallas de negocio se irán
                conectando a la API por bloques.
              </p>
              <div className="d-flex flex-wrap gap-2">
                <Link to="/professionals" className="btn btn-primary">
                  Buscar profesionales
                </Link>
                <Link to="/register" className="btn btn-outline-primary">
                  Crear cuenta
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default HomePage
