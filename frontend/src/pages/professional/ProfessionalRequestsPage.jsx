import { Link } from 'react-router-dom'
import PlaceholderPage from '../../components/PlaceholderPage'

function ProfessionalRequestsPage() {
  return (
    <PlaceholderPage
      title="Solicitudes recibidas"
      description="Listado provisional de solicitudes dirigidas al profesional."
    >
      <p className="mt-3 mb-0">
        <Link to="/professional/requests/1" className="btn btn-outline-success">
          Abrir solicitud de ejemplo
        </Link>
      </p>
    </PlaceholderPage>
  )
}

export default ProfessionalRequestsPage
