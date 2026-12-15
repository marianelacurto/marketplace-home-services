function HomePage() {
  return (
    <div className="container py-5">
      <div className="row justify-content-center">
        <div className="col-lg-8">
          <div className="card shadow-sm">
            <div className="card-body p-4 p-md-5">
              <h1 className="h2 mb-3">Marketplace de servicios para el hogar</h1>
              <p className="lead text-secondary mb-4">
                Frontend inicializado con React, Vite, React Router DOM y
                Bootstrap. Esta pantalla es provisional y sirve para comprobar
                que la aplicación arranca correctamente.
              </p>
              <button type="button" className="btn btn-primary">
                Bootstrap activo
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default HomePage
