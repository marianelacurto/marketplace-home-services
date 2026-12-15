import { Link } from 'react-router-dom'
import PlaceholderPage from '../../components/PlaceholderPage'

function ClientDashboardPage() {
  return (
    <PlaceholderPage
      title="Panel del cliente"
      description="Resumen provisional de búsquedas y solicitudes."
    >
      <div className="d-flex flex-wrap gap-2 mt-3">
        <Link to="/client/requests" className="btn btn-primary">
          Ver solicitudes
        </Link>
        <Link to="/professionals" className="btn btn-outline-primary">
          Buscar profesionales
        </Link>
      </div>
    </PlaceholderPage>
  )
}

export default ClientDashboardPage
