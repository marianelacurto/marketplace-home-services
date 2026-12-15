import { useParams } from 'react-router-dom'
import PlaceholderPage from '../PlaceholderPage'

function RequestReviewPage() {
  const { id } = useParams()

  return (
    <PlaceholderPage
      title="Dejar reseña"
      description={`Formulario provisional de valoración para la solicitud ${id}. Solo está disponible en el área de cliente.`}
    />
  )
}

export default RequestReviewPage
