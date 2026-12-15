import { Link, useParams } from 'react-router-dom'
import PlaceholderPage from '../../components/PlaceholderPage'

function ProfessionalDetailPage() {
  const { profileId } = useParams()

  return (
    <div className="container py-5">
      <PlaceholderPage
        title="Perfil profesional"
        description={`Vista pública provisional del perfil ${profileId}. Incluirá descripción, portfolio y reseñas.`}
      >
        <p className="mt-3 mb-0">
          <Link to="/professionals" className="btn btn-outline-secondary">
            Volver al buscador
          </Link>
        </p>
      </PlaceholderPage>
    </div>
  )
}

export default ProfessionalDetailPage
