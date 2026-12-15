import { Link } from 'react-router-dom'
import PlaceholderPage from '../../components/PlaceholderPage'

function ProfessionalsPage() {
  return (
    <div className="container py-5">
      <PlaceholderPage
        title="Buscar profesionales"
        description="Listado provisional. Más adelante se filtrará por categoría y cercanía."
      >
        <p className="mt-3 mb-0">
          <Link to="/professionals/1" className="btn btn-outline-primary">
            Ver perfil de ejemplo
          </Link>
        </p>
      </PlaceholderPage>
    </div>
  )
}

export default ProfessionalsPage
