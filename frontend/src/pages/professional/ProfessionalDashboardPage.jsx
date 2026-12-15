import { Link } from 'react-router-dom'
import PlaceholderPage from '../../components/PlaceholderPage'

function ProfessionalDashboardPage() {
  return (
    <PlaceholderPage
      title="Panel del profesional"
      description="Resumen provisional de perfil, solicitudes y reputación."
    >
      <div className="d-flex flex-wrap gap-2 mt-3">
        <Link to="/professional/requests" className="btn btn-success">
          Ver solicitudes
        </Link>
        <Link to="/professional/profile/edit" className="btn btn-outline-success">
          Editar perfil
        </Link>
      </div>
    </PlaceholderPage>
  )
}

export default ProfessionalDashboardPage
