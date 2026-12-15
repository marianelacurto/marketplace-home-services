import { Link } from 'react-router-dom'

function NotFoundPage() {
  return (
    <div className="container py-5">
      <div className="card shadow-sm">
        <div className="card-body p-4 text-center">
          <h1 className="h3 mb-3">Página no encontrada</h1>
          <p className="text-secondary mb-4">
            La ruta que has abierto no existe.
          </p>
          <Link to="/" className="btn btn-primary">
            Volver al inicio
          </Link>
        </div>
      </div>
    </div>
  )
}

export default NotFoundPage
