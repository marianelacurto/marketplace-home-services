import { useParams } from 'react-router-dom'
import PlaceholderPage from '../PlaceholderPage'

function RequestDetailPage() {
  const { id } = useParams()

  return (
    <PlaceholderPage
      title="Detalle de la solicitud"
      description={`Vista provisional de la solicitud ${id}. Aquí se mostrará el estado, la descripción y las partes implicadas.`}
    />
  )
}

export default RequestDetailPage
