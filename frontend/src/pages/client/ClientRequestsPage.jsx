import { Link } from 'react-router-dom'
import PlaceholderPage from '../../components/PlaceholderPage'

function ClientRequestsPage() {
  return (
    <PlaceholderPage
      title="Mis solicitudes"
      description="Listado provisional de solicitudes del cliente."
    >
      <p className="mt-3 mb-0">
        <Link to="/client/requests/1" className="btn btn-outline-primary">
          Abrir solicitud de ejemplo
        </Link>
      </p>
    </PlaceholderPage>
  )
}

export default ClientRequestsPage
